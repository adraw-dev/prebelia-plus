-- Borra del proyecto de Supabase lo que dejó reto-prebel (Portal GH), para reutilizar el proyecto en PrebelIA.
-- Se corre UNA vez, ANTES de esquema.sql. Pegar completo en el SQL Editor y ejecutar.
--
-- ¡NO SE PUEDE DESHACER! Borra:
--   - las tablas empleados, gestores, saldos y solicitudes de reto-prebel, con todos sus datos;
--   - sus funciones (mi_cedula, es_gestor, atiende, marcar_pasos_solicitud);
--   - las cuentas de prueba de reto-prebel (correos que terminan en @portalgh.demo).
-- Las demás cuentas de Auth no se tocan.
-- Después de esto, el Portal GH de reto-prebel (app y motor) deja de funcionar con este proyecto.
--
-- Para ver antes qué se va a borrar, ejecuta solo esta consulta:
--   select 'empleados' tabla, count(*) from public.empleados union all
--   select 'gestores', count(*) from public.gestores union all
--   select 'saldos', count(*) from public.saldos union all
--   select 'solicitudes', count(*) from public.solicitudes union all
--   select 'cuentas @portalgh.demo', count(*) from auth.users where email like '%@portalgh.demo' union all
--   select 'otras cuentas (no se borran)', count(*) from auth.users where email not like '%@portalgh.demo';

begin;

drop table if exists public.solicitudes cascade;
drop table if exists public.saldos cascade;
drop table if exists public.gestores cascade;
drop table if exists public.empleados cascade;

drop function if exists public.marcar_pasos_solicitud() cascade;
drop function if exists public.atiende(text) cascade;
drop function if exists public.es_gestor() cascade;
drop function if exists public.mi_cedula() cascade;

delete from auth.users where email like '%@portalgh.demo';

commit;

-- Lo que queda de reto-prebel (debe salir vacío):
select table_name as queda from information_schema.tables
where table_schema = 'public' and table_name in ('empleados', 'gestores', 'saldos', 'solicitudes');
