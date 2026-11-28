# Plan híbrido: Qdrant + Supabase (PrebelIA)

Fecha: 27 de noviembre de 2026
Rama: `feat/nueva-BD`
Estado: **plan para aprobar.** No hay cambios de código ni migraciones todavía.

## 1. Objetivo

- **Qdrant sigue siendo la base de conocimiento** (las preguntas de Gestión Humana y la búsqueda del bot). No se migra y no se toca el camino de búsqueda.
- **Supabase guarda personas y trámites:** usuarios, gestores, tipos de trámite y solicitudes, con login y permisos por fila.
- Entregables:
  - login de Gestión Humana en la administración;
  - login de empleados y módulo de trámites en el chat web;
  - bandeja de Gestión Humana para atender y dar seguimiento.

## 2. Arquitectura objetivo

```
Empleado (navegador) ──login──▶ Supabase Auth ──token──▶ chat-web (Functions) ──▶ Supabase: tramites (RLS)
Gestión Humana ──login──▶ admin-web ──token──▶ Supabase: bandeja (RLS)
admin-web (preguntas) ──▶ Functions (valida token) ──▶ Qdrant   (sin cambios de datos)
Colaborador ──chat──▶ n8n (Flujo 3) ──▶ Qdrant                 (sin cambios)
```

Principios:

1. **Cada sistema guarda lo suyo.** Qdrant, las preguntas. Supabase, personas y trámites.
2. **Ninguna clave de servicio llega al navegador.** La clave pública solo puede usarse porque las tablas tienen RLS.
3. **Si Supabase falla, el chat de preguntas sigue funcionando.** Solo se degradan el login y los trámites.
4. **Vínculo entre sistemas por código estable.** `tipos_tramite.codigo_gh` guarda el `GH-###` de la pregunta en Qdrant. No hay claves foráneas entre ambos sistemas.

## 3. Modelo de datos (Supabase)

Base: `esquema.sql` y `bandeja-gh.sql` de `reto-prebel` (repositorio separado, `D:\Alejo Proyects\reto-prebel\supabase\`), adaptados.

| Tabla | Contenido | Notas |
|---|---|---|
| `empleados` | `cedula` (pk), `user_id` (único, de `auth.users`), nombre, cargo, área, nómina, sede, líder, ingreso, celular | Igual que `reto-prebel`, sin saldos |
| `gestores` | `cedula` (pk), `user_id` (único), nombre, cargo, `contacto_id`, `admin` | Igual que `reto-prebel` |
| `tipos_tramite` | `id` (pk), nombre, descripción, `codigo_gh` (pregunta en Qdrant), `contacto_id` (responsable por defecto), activo | **Nueva.** Es el catálogo de trámites |
| `tramites` | `id` (radicado `TR-…`), `cedula`, `tipo_id`, título, comentario (≤2000), `estado`, `responsable`, `nota_gh`, `creada`, `en_revision`, `lista`, `actualizada` | Basada en `solicitudes` de `reto-prebel` |
| `tramite_eventos` | `id`, `tramite_id`, `estado`, `nota`, `quien` (uuid), `creado` | **Nueva.** Historial. Lo llena un trigger |

Estados de `tramites`: `enviada` → `revision` → `aprobada` o `rechazada` (decisión D4). Los estados cerrados no cambian, y para rechazar hay que escribir el motivo en `nota_gh`.

Funciones y reglas:

- `mi_cedula()`, `es_gestor()` y `atiende(responsable)`, todas `security definer`, igual que en `reto-prebel`.
- Triggers: guardar la fecha de cada paso y escribir en `tramite_eventos` cada cambio de estado.
- Permisos por fila:
  - `anon`: sin acceso a ninguna tabla.
  - `authenticated`, empleado: lee sus filas (`empleados`, `tramites`); crea trámites a su nombre en estado `enviada`; no puede cambiar ni borrar.
  - `authenticated`, gestor: lee `tipos_tramite`, `empleados` (datos básicos, sin saldos) y los trámites de su responsable; cambia solo `estado` y `nota_gh`.
  - `service_role`: solo en las Functions del servidor, nunca en el navegador.

## 4. Etapas

Cada etapa tiene un criterio de salida. No se pasa a la siguiente sin cumplirlo.

### Etapa 0. Seguridad base (bloquea todo lo demás)

- Rotar las llaves reales: `QDRANT_API_KEY`, `GEMINI_API_KEY`, `GROQ_API_KEY` y los tokens de WhatsApp (`WHATSAPP_TOKEN`, `WHATSAPP_PERMANENT_TOKEN`, `WHATSAPP_APP_SECRET`). **Responsable: dueño del proyecto.**
- Sacar `admin-web/.dev.vars` y `chat-web/.dev.vars` del control de versiones (`git rm --cached` y `.gitignore`). Esto requiere un commit aprobado.
- Quitar del historial las llaves ya subidas (commit `a14587b`) o darlas por comprometidas: quitarlas del árbol actual no las borra del historial.
- Confirmar el modelo de agente en producción y corregir el README (dice `gpt-5-mini`, que se retira el 11-dic-2026; los flujos usan Groq `openai/gpt-oss-120b`).
- Mientras no esté la etapa 3, proteger la administración con Cloudflare Access.

**Salida:** llaves nuevas funcionando, repositorio sin llaves en el árbol, administración protegida.

**Avance al 27 de noviembre de 2026** (copia `Prebelia-plus`, repositorio `adraw-dev/prebelia-plus`, **público**):

- Hecho: los dos `.dev.vars` salieron del historial de esta copia (el commit `a14587b` pasó a ser `3b2c748`) y ya no están en el control de versiones. Siguen en disco para correr en local.
- Pendiente: rotar las llaves. Siguen en el historial del repositorio original `Desprotz/chatbot-prebelia`.
- Hecho: el README ya no dice que las llaves vienen en el repositorio.
- Como el repositorio es público, **no se publica `admin-web` hasta terminar la etapa 3** (o hasta protegerla con Cloudflare Access): sus rutas no tienen control de acceso.
- Modelo: el Flujo 3 (web) y el Flujo 2 de WhatsApp usan Groq `openai/gpt-oss-120b`; el Flujo 2 de prueba usa `llama-3.3-70b-versatile`.

### Etapa 1. Decisiones (ver sección 5)

Se cierran las decisiones abiertas antes de crear tablas.

**Salida:** decisiones registradas en este documento.

### Etapa 2. Proyecto Supabase de prueba y esquema

- Reutilizar el proyecto de Supabase de `reto-prebel` (decisión D6): limpiarlo con `supabase/limpiar-reto-prebel.sql`.
- Aplicar el esquema de la sección 3 con `esquema.sql` y `bandeja-gh.sql` adaptados (archivos en `supabase/` de este repositorio).
- Cargar datos de prueba ficticios: 4 empleados, 2 gestores, 3 tipos de trámite.
- Pruebas SQL de RLS (`supabase/pruebas-rls.sql`):
  - sin sesión no se lee nada;
  - un empleado no ve filas de otro;
  - un gestor no ve trámites de otro responsable;
  - un empleado no puede cambiar el estado;
  - un empleado no puede crear un trámite a nombre de otro.

**Salida:** todas las pruebas de RLS pasan.

**Avance al 27 de noviembre de 2026:** los archivos están en `supabase/` (`esquema.sql`, `datos-prueba.json`, `sembrar.mjs`, `pruebas-rls.sql` y `README.md`). Decisiones de esta etapa:

- **Un solo archivo de esquema** (`esquema.sql`), en lugar de `esquema.sql` y `bandeja-gh.sql` como en `reto-prebel`.
- **El responsable lo pone el servidor.** Un trigger asigna título, responsable (`tipos_tramite.contacto_id`) y estado inicial al radicar. En `reto-prebel` los calculaba el navegador.
- **Los pasos de estado se validan en la base.** Rechazar exige escribir el motivo en `nota_gh`.

Las 10 pruebas pasaron en un PostgreSQL local (PGlite) que imita los roles de Supabase y `auth.uid()`. Además, las pruebas detectaron dos errores metidos a propósito en el esquema. **Falta correrlas en el proyecto real de Supabase**, que todavía no existe.

### Etapa 3. Login de Gestión Humana en la administración (admin-web)

- Agregar `supabase-js` a `admin-web/public/index.html` desde CDN (`cdn.jsdelivr.net/npm/`), con versión fijada.
- Pantalla de ingreso. Sin sesión no se muestran datos.
- Las Functions de `/api/preguntas` y `/api/importar` validan el token de Supabase (`auth.getUser` con el token). Solo un gestor autenticado puede crear, editar, borrar o importar. **Hoy esas rutas no tienen ningún control de acceso**, y este paso lo cierra.
- Lo que no cambia: la ruta de Qdrant (`lib/servicio.js`) y las 50 preguntas de `documentos_prueba/`.

**Salida:** sin token, las rutas responden 401. Con token de gestor, crear, editar, importar y exportar funcionan igual que hoy, y las 50 preguntas de prueba dan el mismo resultado.

**Avance al 27 de noviembre de 2026:**

- **Servidor.** `functions/api/_middleware.js` y `lib/sesion.js` validan el token con Supabase (`/auth/v1/user`) y buscan la fila en `gestores` con el mismo token: aplica RLS y no se usa `service_role`.
  - Sin token: 401. Cuenta que no es de gestor: 403.
  - Sin `SUPABASE_URL` o `SUPABASE_ANON_KEY`: 503, la administración queda cerrada.
  - Supabase caído: 502.
- **Rutas públicas:** `/api/chat`, `/api/config` (URL y clave pública de Supabase) y `/api/temas`.
- **`/api/temas` es nueva.** Hace falta porque `chat.html` leía `/api/preguntas`, que ahora exige sesión. Devuelve solo código, pregunta y categoría, igual que el `/api/preguntas` público de `chat-web`. `chat.html` pasa a usarla, y `chat-web` también la tiene. En `chat-web` se deja `/api/preguntas` para no romper páginas en caché.
- **Página.** Pantalla de ingreso: sin sesión no se muestra ni se pide nada de la base. Muestra el nombre del gestor y un botón Salir. `supabase-js` 2.118.0 se carga desde jsdelivr con hash de integridad (SRI).
- **Probado:**
  - Middleware con Supabase simulado: 19 casos.
  - Sitio local con wrangler y el Supabase real: 401 sin token y con token falso; las rutas públicas responden; la pantalla de ingreso se ve bien en Día, Noche y celular, sin errores en la consola.
- **Probado por el dueño:** el ingreso real con la cuenta de gestor `2000000001` funciona.
- **Falta probar:** que una cuenta de empleado quede rechazada. Crear, editar, importar y exportar con sesión no se probó, porque escribe en la colección real del bot. La lógica de Qdrant (`lib/servicio.js`) no cambió, salvo la función nueva `temas`.

### Etapa 4. Login y trámites para empleados (chat-web)

- Página nueva `tramites.html`, separada de `chat.html`. Ojo: `chat-web/preparar.mjs` borra `chat-web/public/` en cada despliegue y solo copia `marca/` y `chat.html` (como `index.html`). Una página nueva no llegaría a producción sin ajustar ese script para copiarla también.
- Ingreso con Supabase Auth. Mostrar el catálogo de `tipos_tramite`.
- Crear trámite: `POST /api/tramites` en una Function, que reenvía el token del empleado a Supabase. **No usa la clave de servicio**, así que RLS aplica.
- Ver "mis trámites" y su estado, con refresco cada 20 s, como en `reto-prebel`.
- El chat (`chat.html`) sigue anónimo y el Flujo 3 no cambia.

**Salida:** un empleado crea un trámite, ve su estado y no ve el de otro. El chat funciona como antes.

**Avance al 27 de noviembre de 2026:**

- **Página:** la fuente vive en `chat-web/paginas/tramites.html`, porque `public/` se borra en cada despliegue. `preparar.mjs` la copia a `public/tramites.html` y le aplica la misma revisión de enlaces a la administración que a `chat.html`.
- **API**, en `chat-web/functions/api/` con la lógica en `admin-web/lib/tramites.js`. Reenvía el token del empleado a Supabase y no usa `service_role`.
  - `GET /api/tramites`: sus trámites con el historial.
  - `POST /api/tramites`: radica. La cédula la pone el servidor según la sesión; el navegador solo manda el tipo y el comentario.
  - `GET /api/tramites/tipos`: el catálogo.
  - `GET /api/config`: pública.
- **Respuestas de error:** sin sesión, 401. Cuenta de Gestión Humana, 403: atiende desde la administración.
- **`TRAMITES_ACTIVOS`:** está en `chat-web/wrangler.toml`. Si no vale `"true"`, `/api/tramites` responde 503, la página muestra "no disponible" y `/api/config` no expone Supabase. El chat no cambia.
- **Enlace directo** a un trámite: `/tramites?tipo=<id>`. Queda listo para la etapa 6.
- **Probado:**
  - API con Supabase simulado: 17 casos. Incluyen: un empleado no ve los trámites de otro, se ignora la cédula o el estado que mande el navegador, la cuenta de gestor recibe 403, el interruptor apagado y Supabase caído.
  - Sitio local con wrangler y el Supabase real: 401 sin token y con token falso; el chat sigue respondiendo (110 temas).
  - La página con datos simulados en Día, Noche y celular: los 4 estados, una nota con HTML que se muestra como texto y el envío con su número de radicado.
- **Probado por el dueño:** radicó con la cuenta real `1000000001`. En Supabase quedó `TR-63609F5D`: a su cédula, en estado `enviada`, con el responsable `angela-quintero` (puesto por el trigger), con su comentario y con el evento de radicación firmado por su cuenta.

### Etapa 5. Bandeja de Gestión Humana

- Vista de trámites del responsable de cada gestor (o todos, para el administrador).
- Cambiar `estado` y `nota_gh`. El historial se guarda con el trigger de `tramite_eventos`.
- El empleado ve el cambio en su página.

**Salida:** un gestor cambia el estado de un trámite de su responsable y el empleado lo ve. Un gestor de otra área no lo ve.

**Avance al 27 de noviembre de 2026:**

- **Página:** `admin-web/public/bandeja.html` (`/bandeja`), separada de la base de conocimiento.
  - Comparte la misma sesión: misma clave de almacenamiento y mismo origen.
  - La base de conocimiento muestra el enlace "Bandeja de trámites" solo con sesión.
  - Filtros por estado con contadores (por defecto, "Pendientes"), búsqueda por nombre, cédula o radicado, y actualización cada 20 s, que se pausa mientras alguien escribe una nota.
  - Acciones según el estado: guardar nota; pasar a revisión; aprobar o rechazar. Rechazar exige el motivo antes de llamar a la API.
- **API**, detrás del middleware de gestor y con el token del gestor (RLS, sin `service_role`):
  - `GET /api/bandeja`: trámites con el empleado y el historial.
  - `PATCH /api/bandeja/:id`: solo envía `estado` y `nota_gh`. Si el trámite no es de su responsable, responde 404.
  - La llamada a Supabase pasó a `admin-web/lib/supabase.js`, compartida con los trámites de la etapa 4.
- **Probado:**
  - API con Supabase simulado: 18 casos. Incluyen: Nómina operativa solo ve y atiende lo de `angela-quintero`, la administradora ve todo, un empleado recibe 403, aprobar sin revisión, rechazar sin motivo, un trámite cerrado y campos de más.
  - Siguen pasando las 36 pruebas de las etapas 3 y 4.
  - La consulta de la bandeja contra el Supabase real (solo lectura) trae al empleado y el historial.
  - Sitio local: 401 sin token.
  - La página con datos simulados en Día, Noche y celular: pasar a revisión, aprobar, rechazar con motivo, la falta de motivo frena la acción, los contadores se actualizan y el HTML de un comentario se muestra como texto.
- **Probado por el dueño:** con la cuenta `2000000002` (Nómina operativa), `TR-63609F5D` pasó de `enviada` a `revision` y a `aprobada`, con su mensaje. El historial firma cada paso con la cuenta que lo hizo. `TR-DEMO0002` (de `lucia-mejia`) no cambió. La cuenta `1000000001` ve el trámite aprobado.

### Cambio: un solo sitio y un solo ingreso (27 de noviembre de 2026)

**Decisión del dueño:** no tener dos direcciones. El sistema identifica a la persona y la manda a donde debe ir. Esto reemplaza la idea de publicar la administración como un sitio aparte (etapa 3).

- **Un solo proyecto de Cloudflare Pages:** `chat-web`, `prebelia.pages.dev`.
  - Las Functions de la administración se mudaron a `chat-web/functions/api/`.
  - `admin-web` quedó como fuente de páginas y `lib/`. Ya no tiene `wrangler.toml` ni `package.json`.
  - El `/api/preguntas` público de solo lectura de `chat-web` se quitó: el chat usa `/api/temas`.
- **Rutas:**

  | Ruta | Quién | Qué es |
  |---|---|---|
  | `/` | Cualquiera | Chat anónimo, con botón **Ingresar** |
  | `/ingresar` | Cualquiera | Ingreso único |
  | `/tramites` | Empleados | Sus trámites |
  | `/bandeja` | Gestión Humana | Bandeja de trámites |
  | `/conocimiento` | Gestión Humana | Base de conocimiento (antes la página principal de `admin-web`) |

- **`GET /api/yo`:** valida el token y devuelve `{ rol: 'gestor' | 'empleado', … }`, o 403 si la cuenta no está en ninguna de las dos tablas.
- **`sesion.js`:** una sola sesión para todo el sitio (`prebelia-sesion`).
  - Sin sesión, cualquier página privada lleva a `/ingresar?siguiente=…`.
  - Una página de otro rol lleva a la página de inicio de su rol.
  - `siguiente` solo acepta páginas exactas del rol, así que no sirve para redirigir a otro sitio.
  - Al ingresar, Gestión Humana va a `/bandeja` y los empleados a `/tramites`.
- **`preparar.mjs`** revisa que las páginas públicas (`/` e `/ingresar`) no enlacen a páginas de Gestión Humana.
- **`/api/config`** entrega Supabase aunque `TRAMITES_ACTIVOS` sea `"false"`, para que Gestión Humana pueda seguir ingresando.
- **Probado:**
  - API: 19 casos de `/api/yo` y del enrutamiento del middleware; siguen pasando los de la bandeja (18), los trámites (17) y la etapa 3 (19).
  - `sesion.js`, en Node con una sesión simulada: 17 casos (cada rol, página equivocada, cuenta sin acceso, `siguiente` malicioso, contraseña mala).
  - Sitio local: las 6 rutas responden desde una sola dirección; sin sesión, `/tramites`, `/bandeja` y `/conocimiento` llevan a `/ingresar` recordando la página; el chat muestra Ingresar en escritorio y en celular.
- **Probado por el dueño:** las cuentas `2000000002` (gestor) y `1000000001` (empleada) ingresaron por `/ingresar` en el sitio único, y cada una llegó a su página.

### Etapa 6. Enlace del bot con los trámites (opcional, decisión)

- El bot responde "¿cómo pido X?" y enlaza a `tramites.html` con el tipo preseleccionado.
- **No se radica desde WhatsApp en esta fase.**
- Sin cambios en Qdrant. El cambio en n8n es solo de texto de respuesta.

**Salida:** el enlace aparece en la respuesta y lleva al tipo correcto.

**Avance al 27 de noviembre de 2026:**

- **Instrucciones del agente:** `herramientas/prompts.py` agrega la sección "TRÁMITES EN LÍNEA" a los dos agentes (web y WhatsApp).
  - La lista de trámites y sus enlaces (`https://prebelia.pages.dev/tramites?tipo=<id>`) sale de `supabase/datos-prueba.json`, la misma fuente del catálogo de Supabase. Si se agrega un trámite, se vuelve a correr `python -I herramientas/prompts.py flujos`.
  - El bot responde con la información de la base y al final agrega el enlace. No inventa enlaces para otros trámites, no radica y, si preguntan por el estado, manda a `/tramites`.
- **Flujos regenerados:** `flujos/flujo2_chatbot_whatsapp.json`, `flujos/flujo3_chatbot_web.json` y los dos `.txt`. Antes se comprobó que los archivos actuales eran idénticos a lo que genera el script, así que no se pisó ningún cambio manual. En los JSON solo cambia el texto del agente. El Flujo 2 de prueba no cambia.
- **Chat web:** convierte en enlace las direcciones `http(s)://`. Primero separa la dirección del texto y después escapa cada parte; la dirección nunca lleva comillas, `<` ni `>`.
- **Qdrant no cambia.**
- **Probado:**
  - Formato del chat: 10 casos (enlace al final de una frase, entre paréntesis y en una lista; negrita; comillas, HTML y `javascript:`, que no se convierten en enlace ni inyectan nada).
  - Una respuesta de ejemplo en el navegador: enlace en coral que abre en una pestaña nueva con `noopener`.
- **Falta (lo hace el dueño en n8n):** pegar `flujos/instrucciones_agente_web.txt` en el Flujo 3 y `flujos/instrucciones_agente_whatsapp.txt` en el Flujo 2 (nodo *Agente Gestión Humana* → *System Message*), publicar y preguntar "¿cómo pido un certificado laboral?".

### Etapa 7. Pruebas finales y despliegue

- Pruebas de extremo a extremo: login de empleado, crear, gestionar, ver estado; login de gestor; un intruso no entra.
- Falla de Supabase: el chat y las preguntas siguen funcionando, y la administración muestra un error claro.
- Variables en Cloudflare:
  - `SUPABASE_URL` y `SUPABASE_ANON_KEY` (públicas, con RLS);
  - `SUPABASE_SERVICE_ROLE_KEY` solo para Functions, si hace falta.
- Respaldo: exportar `tramites` y `tramite_eventos` cada semana. El plan gratuito de Supabase pausa proyectos sin uso y no tiene copias automáticas. Decidir si se paga un plan.

**Salida:** despliegue en Cloudflare Pages y pruebas de extremo a extremo en verde.

## 5. Decisiones

Revisadas con el dueño el 27 de noviembre de 2026. La etapa 0 (seguridad) queda **omitida por ahora**, por decisión del dueño; sigue pendiente antes de producción.

| # | Decisión | Resultado |
|---|---|---|
| D1 | Identidad de los empleados | **Cédula y contraseña, solo en la demo.** En producción, correo corporativo con Supabase Auth |
| D2 | ¿Quién puede radicar? | **Solo usuarios autenticados.** La solicitud queda a nombre de quien inicia sesión |
| D3 | ¿El bot radica trámites? | **No en esta fase.** Solo indica cómo y enlaza |
| D4 | Estados de un trámite | `enviada`, `revision`, `aprobada`, `rechazada` |
| D5 | Catálogo de trámites | **Tabla `tipos_tramite` ligada al `GH-###` de cada pregunta** |
| D6 | Proyecto de Supabase | **Se reutiliza el proyecto de `reto-prebel`** (`ehzlviflbjflphfyscso`), por decisión del dueño del 27 de noviembre de 2026 (antes: proyecto nuevo). Antes del esquema se corre `supabase/limpiar-reto-prebel.sql`, que borra las tablas y cuentas de prueba de `reto-prebel`. Desde ese momento el Portal GH de `reto-prebel` deja de funcionar con este proyecto |
| D7 | Datos al empezar | **Solo ficticios hasta revisión legal.** Los datos reales entran después de revisar el tratamiento de datos personales |
| D8 | Plan de Supabase | **Gratuito para la prueba.** Decidir plan pagado para producción |

Confirmado de nuevo el 27 de noviembre de 2026: se quedan los 4 estados de D4 y no se agregan comentarios ni adjuntos en esta fase (solo `nota_gh`).

Pendiente de definir: la región de Supabase (en la decisión D7 se recomendó Sudamérica) y el plan de producción de D8.

## 6. Plan de reversión

- Las etapas 3 a 5 se activan con una variable (`TRAMITES_ACTIVOS`). Si algo falla, se desactiva sin tocar el bot.
- Qdrant no cambia, así que revertir el bot es trivial.
- La base de Supabase se puede eliminar sin afectar el conocimiento del bot.

## 7. Riesgos

| Riesgo | Mitigación |
|---|---|
| Llaves expuestas en el historial del repositorio | Etapa 0: rotar y limpiar |
| La administración sigue sin login durante el desarrollo | Cloudflare Access hasta la etapa 3 |
| Una regla de RLS mal escrita expone datos | Pruebas SQL en la etapa 2 y pruebas de extremo a extremo |
| Supabase caído o bloqueado en la red corporativa | El chat de preguntas no depende de Supabase. La página de trámites muestra un error claro |
| Dos fuentes para un mismo trámite (Qdrant y Supabase) | `codigo_gh` es el único vínculo. Un script valida que exista en Qdrant |
| `preparar.mjs` borra `public/` y no copia la página nueva de trámites | Ajustarlo en la etapa 4 y probarlo con `npm run dev` |
| Proyecto gratuito pausado o sin respaldo | Exportación semanal y decisión D8 |
| Datos personales reales en un proveedor externo | Decisión D7 antes de cargar datos reales |

## 8. Fuera de alcance

- Migrar Qdrant a Supabase.
- Radicar trámites desde WhatsApp.
- Subir archivos adjuntos (en `reto-prebel` solo se guardan nombres; se mantiene así).
- Notificaciones por correo o WhatsApp.

## 9. Referencias

- Código de referencia (repositorio separado): `D:\Alejo Proyects\reto-prebel\supabase\esquema.sql`, `supabase\bandeja-gh.sql`, `app\src\lib\sesion.tsx`, `app\src\lib\bandeja.ts`, `app\src\lib\solicitudes.ts`.
- Código actual de este repositorio: `admin-web\lib\servicio.js` (ruta de Qdrant), `chat-web\preparar.mjs` (copia de `chat.html`), `admin-web\functions\api\`.
