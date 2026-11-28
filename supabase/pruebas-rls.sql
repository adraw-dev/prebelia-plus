-- Pruebas de permisos (etapa 2 de docs/plan-hibrido.md).
--
-- Requisitos: haber ejecutado esquema.sql y cargado los datos con sembrar.mjs.
-- Uso: pegar completo en el SQL Editor y ejecutar.
--   - Si todo pasa, en Results aparece "OK: las 10 pruebas de permisos pasaron".
--   - La primera prueba que falla detiene el script con un error "FALLA ...".
-- El SQL Editor de Supabase no muestra los "OK n" de cada prueba (son avisos); psql sí.
-- Todo corre en una transacción que se deshace al final (rollback): no deja datos.
--
-- Cada bloque cambia de identidad igual que lo hace la app: rol "authenticated" y el token (JWT) del usuario.

begin;

-- Pone el token del usuario con esa cédula (empleado o gestor). Se llama ANTES de cambiar de rol.
create function pg_temp.como(p_cedula text) returns void language plpgsql as $$
declare uid uuid;
begin
  select user_id into uid from public.empleados where cedula = p_cedula;
  if uid is null then select user_id into uid from public.gestores where cedula = p_cedula; end if;
  if uid is null then raise exception 'Falta la cuenta % : corre sembrar.mjs primero.', p_cedula; end if;
  perform set_config('request.jwt.claims', json_build_object('sub', uid, 'role', 'authenticated')::text, true);
end $$;

-- ---------------------------------------------------------------- 0. Datos de prueba cargados
do $$ begin
  if (select count(*) from public.tramites where id in ('TR-DEMO0001', 'TR-DEMO0002')) <> 2 then
    raise exception 'FALLA 0: faltan los trámites de ejemplo. Corre sembrar.mjs.';
  end if;
  raise notice 'OK 0: datos de prueba cargados';
end $$;

-- ---------------------------------------------------------------- 1. Sin sesión no se lee nada
select set_config('request.jwt.claims', '{"role":"anon"}', true);
set local role anon;
do $$
declare t text;
begin
  foreach t in array array['empleados', 'gestores', 'tipos_tramite', 'tramites', 'tramite_eventos'] loop
    begin
      execute format('select count(*) from public.%I', t);
      raise exception 'FALLA 1: sin sesión se puede leer %', t;
    exception when insufficient_privilege then null;
    end;
  end loop;
  begin
    insert into public.tramites (cedula, tipo_id) values ('1000000001', 'certificado-laboral');
    raise exception 'FALLA 1: sin sesión se puede radicar';
  exception when insufficient_privilege then null;
  end;
  raise notice 'OK 1: sin sesión no se lee ni se radica nada';
end $$;
reset role;

-- ---------------------------------------------------------------- 2. Un empleado solo ve lo suyo
select pg_temp.como('1000000001');
set local role authenticated;
do $$ begin
  if (select count(*) from public.empleados) <> 1 then raise exception 'FALLA 2: el empleado ve filas de otros empleados'; end if;
  if (select count(*) from public.gestores) <> 0 then raise exception 'FALLA 2: el empleado ve las cuentas de Gestión Humana'; end if;
  if exists (select 1 from public.tramites where cedula <> '1000000001') then raise exception 'FALLA 2: el empleado ve trámites de otro'; end if;
  if not exists (select 1 from public.tramites where id = 'TR-DEMO0001') then raise exception 'FALLA 2: el empleado no ve su propio trámite'; end if;
  if exists (select 1 from public.tramite_eventos where tramite_id = 'TR-DEMO0002') then raise exception 'FALLA 2: el empleado ve el historial de otro'; end if;
  if (select count(*) from public.tipos_tramite) < 3 then raise exception 'FALLA 2: el empleado no ve el catálogo'; end if;
  raise notice 'OK 2: el empleado solo ve lo suyo y el catálogo';
end $$;

-- ---------------------------------------------------------------- 3. Radicar: a su nombre y con los datos que pone el servidor
do $$
declare t public.tramites;
begin
  insert into public.tramites (cedula, tipo_id, comentario) values ('1000000001', 'certificado-laboral', 'Dirigido al banco')
    returning * into t;
  if t.estado <> 'enviada' or t.responsable is distinct from 'angela-quintero' or t.titulo <> 'Certificado laboral' then
    raise exception 'FALLA 3: el trigger no puso estado, responsable o título (estado %, responsable %)', t.estado, t.responsable;
  end if;
  if (select count(*) from public.tramite_eventos where tramite_id = t.id) <> 1 then
    raise exception 'FALLA 3: no se registró el evento de radicación';
  end if;
  perform set_config('pruebas.tramite', t.id, true);
  raise notice 'OK 3: el empleado radica a su nombre (%), en estado enviada y con responsable asignado', t.id;
end $$;

do $$ begin
  -- 4. No puede radicar a nombre de otro.
  begin
    insert into public.tramites (cedula, tipo_id) values ('1000000002', 'certificado-laboral');
    raise exception 'FALLA 4: el empleado radicó a nombre de otro';
  exception when insufficient_privilege then null;
  end;
  -- Tampoco puede elegir responsable ni estado (no tiene permiso sobre esas columnas).
  begin
    insert into public.tramites (cedula, tipo_id, responsable) values ('1000000001', 'certificado-laboral', 'lucia-mejia');
    raise exception 'FALLA 4: el empleado eligió el responsable';
  exception when insufficient_privilege then null;
  end;
  begin
    insert into public.tramites (cedula, tipo_id, estado) values ('1000000001', 'certificado-laboral', 'aprobada');
    raise exception 'FALLA 4: el empleado radicó un trámite ya aprobado';
  exception when insufficient_privilege then null;
  end;
  raise notice 'OK 4: el empleado no radica a nombre de otro ni elige responsable o estado';
end $$;

-- ---------------------------------------------------------------- 5. Un empleado no cambia el estado
do $$
declare n int;
begin
  update public.tramites set estado = 'revision' where id = current_setting('pruebas.tramite');
  get diagnostics n = row_count;
  if n <> 0 then raise exception 'FALLA 5: el empleado cambió el estado de su trámite'; end if;
  delete from public.tramites where id = current_setting('pruebas.tramite');
  raise exception 'FALLA 5: el empleado pudo intentar borrar';
exception when insufficient_privilege then
  raise notice 'OK 5: el empleado no cambia el estado ni borra';
end $$;
reset role;

-- ---------------------------------------------------------------- 6. Un gestor no ve trámites de otro responsable
select pg_temp.como('2000000002');  -- Nómina operativa (angela-quintero)
set local role authenticated;
do $$
declare n int;
begin
  if exists (select 1 from public.tramites where id = 'TR-DEMO0002') then
    raise exception 'FALLA 6: el gestor ve un trámite de otro responsable';
  end if;
  update public.tramites set estado = 'aprobada' where id = 'TR-DEMO0002';
  get diagnostics n = row_count;
  if n <> 0 then raise exception 'FALLA 6: el gestor cambió un trámite de otro responsable'; end if;
  if not exists (select 1 from public.tramites where id = current_setting('pruebas.tramite')) then
    raise exception 'FALLA 6: el gestor no ve el trámite de su responsable';
  end if;
  if (select count(*) from public.empleados) <> 4 then raise exception 'FALLA 6: el gestor no ve los datos básicos de los empleados'; end if;
  raise notice 'OK 6: el gestor solo ve y atiende los trámites de su responsable';
end $$;

-- ---------------------------------------------------------------- 7. El gestor atiende: pasos válidos, nota obligatoria al rechazar
do $$
declare v_id text := current_setting('pruebas.tramite');
begin
  begin
    update public.tramites set comentario = 'cambiado' where id = v_id;
    raise exception 'FALLA 7: el gestor cambió el comentario del empleado';
  exception when insufficient_privilege then null;
  end;
  begin
    update public.tramites set estado = 'aprobada' where id = v_id;
    raise exception 'FALLA 7: se aprobó sin pasar por revisión';
  exception when check_violation then null;
  end;
  update public.tramites set estado = 'revision', nota_gh = 'Lo estamos revisando.' where id = v_id;
  begin
    update public.tramites set estado = 'rechazada', nota_gh = null where id = v_id;
    raise exception 'FALLA 7: se rechazó sin motivo';
  exception when check_violation then null;
  end;
  update public.tramites set estado = 'aprobada', nota_gh = 'Listo, te lo enviamos al correo.' where id = v_id;
  begin
    update public.tramites set estado = 'revision' where id = v_id;
    raise exception 'FALLA 7: un trámite cerrado volvió a revisión';
  exception when check_violation then null;
  end;
  raise notice 'OK 7: el gestor sigue los pasos permitidos y rechazar exige motivo';
end $$;
reset role;

-- ---------------------------------------------------------------- 8. El empleado ve el cambio y el historial
select pg_temp.como('1000000001');
set local role authenticated;
do $$
declare t public.tramites;
begin
  select * into t from public.tramites where id = current_setting('pruebas.tramite');
  if t.estado <> 'aprobada' or t.en_revision is null or t.lista is null or t.nota_gh is null then
    raise exception 'FALLA 8: el empleado no ve el estado, las fechas o la nota (estado %)', t.estado;
  end if;
  if (select count(*) from public.tramite_eventos where tramite_id = t.id) <> 3 then
    raise exception 'FALLA 8: el historial no tiene los 3 pasos (enviada, revision, aprobada)';
  end if;
  raise notice 'OK 8: el empleado ve el estado, la nota de GH y el historial';
end $$;
reset role;

-- ---------------------------------------------------------------- 9. El administrador ve todos
select pg_temp.como('2000000001');
set local role authenticated;
do $$ begin
  if (select count(*) from public.tramites where id in ('TR-DEMO0001', 'TR-DEMO0002', current_setting('pruebas.tramite'))) <> 3 then
    raise exception 'FALLA 9: el administrador no ve todos los trámites';
  end if;
  raise notice 'OK 9: el administrador ve todos los trámites';
end $$;
reset role;

-- Solo se llega aquí si ninguna prueba falló.
select 'OK: las 10 pruebas de permisos pasaron' as resultado;

rollback;
