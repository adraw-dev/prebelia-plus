-- PrebelIA · Supabase: personas y trámites (ver docs/plan-hibrido.md, sección 3).
-- Adaptado de reto-prebel (supabase/esquema.sql + bandeja-gh.sql), sin saldos de nómina.
--
-- Pegar completo en el SQL Editor del proyecto de Supabase y ejecutar. Se puede correr varias veces.
-- Qdrant no se toca: el único vínculo con la base de conocimiento es tipos_tramite.codigo_gh (GH-###).
-- Los datos que se cargan con sembrar.mjs son FICTICIOS (decisión D7).

-- ================================================================ Tablas

-- Empleados que pueden radicar trámites. user_id es su cuenta de Supabase Auth.
create table if not exists public.empleados (
  cedula   text primary key,
  user_id  uuid unique references auth.users (id) on delete set null,
  nombre   text not null,
  cargo    text not null,
  area     text not null,
  nomina   text not null check (nomina in ('administrativo', 'operativo', 'impulso', 'practicante')),
  sede     text not null check (sede in ('productora', 'comercial', 'rionegro', 'fuera_sede')),
  lider    boolean not null default false,
  ingreso  date not null,
  celular  text unique
);

-- Personas de Gestión Humana que atienden trámites.
-- contacto_id: el responsable cuyos trámites atiende (el mismo valor de tipos_tramite.contacto_id).
-- admin: ve y atiende todos, también los que no tienen responsable.
create table if not exists public.gestores (
  cedula       text primary key,
  user_id      uuid unique references auth.users (id) on delete set null,
  nombre       text not null,
  cargo        text not null,
  contacto_id  text,
  admin        boolean not null default false
);

-- Catálogo de trámites que se pueden radicar (decisión D5).
create table if not exists public.tipos_tramite (
  id           text primary key check (id ~ '^[a-z0-9]+(-[a-z0-9]+)*$'),
  nombre       text not null,
  descripcion  text,
  codigo_gh    text unique check (codigo_gh ~ '^GH-[0-9]{3,}$'),  -- pregunta de Qdrant que explica el trámite
  contacto_id  text,                                              -- responsable por defecto
  activo       boolean not null default true,
  orden        int not null default 100
);

-- Trámites radicados. Basada en "solicitudes" de reto-prebel.
create table if not exists public.tramites (
  id           text primary key default ('TR-' || upper(substr(md5(random()::text || clock_timestamp()::text), 1, 8))),
  cedula       text not null references public.empleados (cedula) on delete cascade,
  tipo_id      text not null references public.tipos_tramite (id),
  titulo       text not null,
  comentario   text check (char_length(comentario) <= 2000),
  estado       text not null default 'enviada' check (estado in ('enviada', 'revision', 'aprobada', 'rechazada')),
  responsable  text,
  nota_gh      text check (char_length(nota_gh) <= 2000),
  creada       timestamptz not null default now(),
  en_revision  timestamptz,
  lista        timestamptz,   -- fecha de cierre: aprobada o rechazada
  actualizada  timestamptz
);

create index if not exists tramites_cedula_creada on public.tramites (cedula, creada desc);
create index if not exists tramites_responsable_creada on public.tramites (responsable, creada desc);

-- Historial de cada trámite. Solo lo escriben los triggers.
create table if not exists public.tramite_eventos (
  id          bigint generated always as identity primary key,
  tramite_id  text not null references public.tramites (id) on delete cascade,
  estado      text not null,
  nota        text,
  quien       uuid,          -- auth.uid() de quien hizo el cambio; null si fue un script con service_role
  creado      timestamptz not null default now()
);

create index if not exists tramite_eventos_tramite on public.tramite_eventos (tramite_id, creado);

-- ================================================================ Funciones de permisos

-- Cédula del empleado que tiene la sesión. security definer para leer empleados sin recursión de políticas.
create or replace function public.mi_cedula() returns text
language sql stable security definer set search_path = public as $$
  select cedula from public.empleados where user_id = auth.uid()
$$;

-- true si quien tiene la sesión es de Gestión Humana.
create or replace function public.es_gestor() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.gestores where user_id = auth.uid())
$$;

-- true si quien tiene la sesión atiende los trámites de ese responsable (o es administrador).
create or replace function public.atiende(responsable text) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (
    select 1 from public.gestores g
    where g.user_id = auth.uid() and (g.admin or g.contacto_id = responsable)
  )
$$;

revoke all on function public.mi_cedula() from public;
revoke all on function public.es_gestor() from public;
revoke all on function public.atiende(text) from public;
grant execute on function public.mi_cedula() to authenticated;
grant execute on function public.es_gestor() to authenticated;
grant execute on function public.atiende(text) to authenticated;

-- true si el cambio viene de la app (token de un usuario con o sin sesión), no de un script con service_role
-- ni del SQL Editor. Se lee del token y no de current_user, que en funciones security definer es el dueño.
create or replace function public.desde_la_app() returns boolean
language sql stable as $$
  select coalesce(nullif(current_setting('request.jwt.claims', true), '')::jsonb ->> 'role', '') in ('authenticated', 'anon')
$$;

-- ================================================================ Triggers

-- Al radicar desde la app, el servidor decide el título, el responsable y el estado inicial.
-- Así un empleado no puede asignarse un responsable ni crear un trámite ya aprobado.
-- Los scripts con service_role (sembrar.mjs) pueden cargar trámites en cualquier estado.
create or replace function public.preparar_tramite() returns trigger
language plpgsql security definer set search_path = public as $$
declare
  t public.tipos_tramite;
begin
  select * into t from public.tipos_tramite where id = new.tipo_id;
  if t.id is null then
    raise exception 'El tipo de trámite % no existe.', new.tipo_id using errcode = 'foreign_key_violation';
  end if;
  if public.desde_la_app() then
    if not t.activo then
      raise exception 'El trámite "%" no está disponible.', t.nombre using errcode = 'check_violation';
    end if;
    new.titulo      := t.nombre;
    new.responsable := t.contacto_id;
    new.estado      := 'enviada';
    new.nota_gh     := null;
    new.creada      := now();
    new.en_revision := null;
    new.lista       := null;
    new.actualizada := null;
  else
    new.titulo := coalesce(new.titulo, t.nombre);
    new.responsable := coalesce(new.responsable, t.contacto_id);
  end if;
  return new;
end $$;

drop trigger if exists tramites_preparar on public.tramites;
create trigger tramites_preparar before insert on public.tramites
  for each row execute function public.preparar_tramite();

-- Al cambiar el estado: valida el paso, guarda la fecha de cada paso y "actualizada".
-- Pasos permitidos a Gestión Humana: enviada → revision → aprobada | rechazada. Los cerrados no cambian.
create or replace function public.marcar_pasos_tramite() returns trigger
language plpgsql set search_path = public as $$
begin
  if new.estado is distinct from old.estado then
    if public.desde_la_app() and not (
         (old.estado = 'enviada'  and new.estado = 'revision')
      or (old.estado = 'revision' and new.estado in ('aprobada', 'rechazada'))
    ) then
      raise exception 'No se puede pasar un trámite de "%" a "%".', old.estado, new.estado using errcode = 'check_violation';
    end if;
    if new.estado in ('revision', 'aprobada', 'rechazada') and new.en_revision is null then new.en_revision := now(); end if;
    if new.estado in ('aprobada', 'rechazada') and new.lista is null then new.lista := now(); end if;
  end if;
  if new.estado = 'rechazada' and coalesce(btrim(new.nota_gh), '') = '' then
    raise exception 'Para rechazar un trámite escribe el motivo en la nota.' using errcode = 'check_violation';
  end if;
  new.actualizada := now();
  return new;
end $$;

drop trigger if exists tramites_pasos on public.tramites;
create trigger tramites_pasos before update on public.tramites
  for each row execute function public.marcar_pasos_tramite();

-- Historial: un evento al radicar y uno por cada cambio de estado o de nota.
-- security definer porque nadie (salvo service_role) puede escribir en tramite_eventos directamente.
create or replace function public.registrar_evento_tramite() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if tg_op = 'INSERT' then
    insert into public.tramite_eventos (tramite_id, estado, nota, quien) values (new.id, new.estado, new.nota_gh, auth.uid());
  elsif new.estado is distinct from old.estado or new.nota_gh is distinct from old.nota_gh then
    insert into public.tramite_eventos (tramite_id, estado, nota, quien) values (new.id, new.estado, new.nota_gh, auth.uid());
  end if;
  return null;
end $$;

drop trigger if exists tramites_eventos on public.tramites;
create trigger tramites_eventos after insert or update on public.tramites
  for each row execute function public.registrar_evento_tramite();

revoke all on function public.preparar_tramite() from public;
revoke all on function public.marcar_pasos_tramite() from public;
revoke all on function public.registrar_evento_tramite() from public;

-- ================================================================ Permisos por fila

alter table public.empleados       enable row level security;
alter table public.gestores        enable row level security;
alter table public.tipos_tramite   enable row level security;
alter table public.tramites        enable row level security;
alter table public.tramite_eventos enable row level security;

-- Empleados: cada uno lee su fila. GH lee los datos básicos de todos, para saber quién radicó.
drop policy if exists "empleado lee su fila" on public.empleados;
create policy "empleado lee su fila" on public.empleados
  for select to authenticated using (user_id = auth.uid());

drop policy if exists "gestor lee empleados" on public.empleados;
create policy "gestor lee empleados" on public.empleados
  for select to authenticated using (public.es_gestor());

-- Gestores: cada uno lee su fila.
drop policy if exists "gestor lee su fila" on public.gestores;
create policy "gestor lee su fila" on public.gestores
  for select to authenticated using (user_id = auth.uid());

-- Catálogo: todos los usuarios con sesión ven los activos; GH ve también los inactivos.
drop policy if exists "con sesion lee el catalogo" on public.tipos_tramite;
create policy "con sesion lee el catalogo" on public.tipos_tramite
  for select to authenticated using (activo or public.es_gestor());

-- Trámites: el empleado lee los suyos y radica a su nombre. GH lee y atiende los de su responsable.
drop policy if exists "empleado lee sus tramites" on public.tramites;
create policy "empleado lee sus tramites" on public.tramites
  for select to authenticated using (cedula = public.mi_cedula());

drop policy if exists "empleado radica a su nombre" on public.tramites;
create policy "empleado radica a su nombre" on public.tramites
  for insert to authenticated with check (cedula = public.mi_cedula());

drop policy if exists "gestor lee sus tramites" on public.tramites;
create policy "gestor lee sus tramites" on public.tramites
  for select to authenticated using (public.atiende(responsable));

drop policy if exists "gestor atiende sus tramites" on public.tramites;
create policy "gestor atiende sus tramites" on public.tramites
  for update to authenticated using (public.atiende(responsable)) with check (public.atiende(responsable));

-- Historial: lo ve quien puede ver el trámite (la subconsulta respeta los permisos de tramites).
drop policy if exists "lee el historial de tramites visibles" on public.tramite_eventos;
create policy "lee el historial de tramites visibles" on public.tramite_eventos
  for select to authenticated using (exists (select 1 from public.tramites t where t.id = tramite_id));

-- ================================================================ Privilegios
-- Supabase da todos los privilegios a anon y authenticated sobre las tablas nuevas de public.
-- Se quitan y se dan solo los necesarios: sin sesión no hay nada; con sesión, lo justo.

revoke all on public.empleados, public.gestores, public.tipos_tramite, public.tramites, public.tramite_eventos
  from anon, authenticated;

grant select on public.empleados, public.gestores, public.tipos_tramite, public.tramites, public.tramite_eventos
  to authenticated;
grant insert (cedula, tipo_id, comentario) on public.tramites to authenticated;  -- el resto lo pone el trigger
grant update (estado, nota_gh) on public.tramites to authenticated;              -- solo GH tiene política de update

-- service_role: solo en scripts y Functions del servidor, nunca en el navegador.
grant all on public.empleados, public.gestores, public.tipos_tramite, public.tramites, public.tramite_eventos
  to service_role;
