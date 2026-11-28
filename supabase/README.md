# Supabase: personas y trámites

Base de datos de usuarios y trámites de PrebelIA (etapa 2 de [`docs/plan-hibrido.md`](../docs/plan-hibrido.md)). El conocimiento del bot **no** está aquí: sigue en Qdrant (colección `gestion_humana`). El único vínculo es `tipos_tramite.codigo_gh`, el `GH-###` de la pregunta que explica cada trámite.

> **Todos los datos de prueba son ficticios** (decisión D7). No cargar datos reales de empleados hasta la revisión legal.

## Tablas

| Tabla | Qué tiene | Quién la ve |
|---|---|---|
| `empleados` | Cédula, cuenta de Auth, nombre, cargo, área, nómina, sede, líder, ingreso, celular | Cada empleado, su fila. GH, todas |
| `gestores` | Cuentas de Gestión Humana: a qué responsable atienden (`contacto_id`) y si son administradoras | Cada gestor, su fila |
| `tipos_tramite` | Catálogo de trámites que se pueden radicar, con su `codigo_gh` y responsable por defecto | Todos con sesión (los activos). GH también los inactivos |
| `tramites` | Trámites radicados (`TR-…`): estado, responsable, nota de GH y fecha de cada paso | El empleado, los suyos. GH, los de su responsable. El administrador, todos |
| `tramite_eventos` | Historial: un evento al radicar y uno por cada cambio de estado o de nota | Quien puede ver el trámite |

## Reglas

- **Sin sesión no se lee nada.**
- **Radicar:** el empleado solo envía `tipo_id` y `comentario`, a su nombre. El servidor pone el título, el responsable (el del tipo de trámite) y el estado `enviada`. El empleado no puede elegir responsable ni estado, ni cambiar o borrar trámites.
- **Atender:** GH solo cambia `estado` y `nota_gh` de los trámites de su responsable. Pasos permitidos: `enviada` → `revision` → `aprobada` o `rechazada`. Los cerrados no cambian y **para rechazar hay que escribir el motivo** en la nota.
- Las fechas de cada paso y el historial los llenan los triggers.
- `service_role` (scripts y Functions del servidor) no tiene estas restricciones. **Nunca va al navegador.**

## Configurar desde cero

1. Se usa el proyecto que era de `reto-prebel` (decisión D6, plan gratis). **Una sola vez**, en **SQL Editor**, pega y ejecuta [`limpiar-reto-prebel.sql`](limpiar-reto-prebel.sql). Borra las tablas y las cuentas de prueba de `reto-prebel`, **y no se puede deshacer**. Al inicio del archivo hay una consulta para ver antes qué se va a borrar.
2. En **SQL Editor**, pega y ejecuta [`esquema.sql`](esquema.sql). Se puede correr varias veces.
3. Copia `.env.example` como `.env` y llénalo con los datos de **Project Settings → API**. El `.env` no se sube (está en `.gitignore`) y la clave `service_role` no se pega en ningún chat.
4. Carga los datos de prueba, desde esta carpeta:
   ```bash
   node --use-system-ca sembrar.mjs
   ```
   Crea las cuentas `<cédula>@prebelia.demo` (contraseña: la misma cédula, solo para la demo), el catálogo y dos trámites de ejemplo, a partir de [`datos-prueba.json`](datos-prueba.json). Se puede correr varias veces sin duplicar.
5. En **SQL Editor**, pega y ejecuta [`pruebas-rls.sql`](pruebas-rls.sql). Si todo pasa, en **Results** aparece `OK: las 10 pruebas de permisos pasaron`; si alguna falla, se detiene con un error `FALLA …`. Corre en una transacción que se deshace: no deja datos.
6. Copia en `tipos_tramite.codigo_gh` el `GH-###` real de cada trámite, desde la administración de la base de conocimiento.

## Cuentas de prueba

| Cédula | Quién | Para mostrar |
|---|---|---|
| 1000000001 | Laura Gómez · Operativo · Productora | Un certificado laboral aprobado |
| 1000000002 | Andrés Restrepo · Administrativo · Comercial · líder | Sin trámites |
| 1000000003 | Valentina Ríos · Impulso · Fuera de sede | Un retiro de cesantías en revisión |
| 1000000004 | Santiago Mejía · Practicante · Rionegro | Sin trámites |
| 2000000001 | **Gestión Humana** (administradora) | Ve y atiende todos |
| 2000000002 | **Nómina operativa** (`angela-quintero`) | Solo los certificados laborales |

Los retiros de cesantías (`lucia-mejia`) y los auxilios (`stefanny-pulgarin`) no tienen cuenta de gestor en los datos de prueba: los atiende la administradora.
