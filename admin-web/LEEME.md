# admin-web · páginas y lógica compartida

Esta carpeta **ya no se publica sola**. Guarda la fuente de las páginas y la lógica que usa el
**sitio único** de PrebelIA, que se publica desde `../chat-web` (`https://prebelia.pages.dev`).
`../chat-web/preparar.mjs` copia estas páginas a `chat-web/public/` en cada despliegue.

```
                      ┌─ /              chat anónimo (chat.html) ── /api/chat ──▶ n8n · Flujo 3 ──▶ Qdrant
prebelia.pages.dev ───┼─ /ingresar      un solo ingreso: identifica a la persona (/api/yo) y la manda a lo suyo
                      ├─ /tramites      empleados ──▶ Supabase (con su token)
                      ├─ /bandeja       Gestión Humana ──▶ Supabase (con su token)
                      └─ /conocimiento  Gestión Humana ──▶ /api/preguntas ──▶ Gemini (embeddings) ──▶ Qdrant ◀── bot de n8n
```

## Qué hay aquí

| Ruta | Qué es | Se publica como |
|---|---|---|
| `public/chat.html` | El chat (el mismo asistente de WhatsApp, en la web), con el botón **Ingresar** | `/` |
| `public/index.html` | Base de conocimiento: agregar, editar, borrar, importar y exportar las preguntas de Qdrant | `/conocimiento` |
| `public/bandeja.html` | Bandeja de trámites: cada gestor ve los de su responsable y los pasa a revisión, aprueba o rechaza con un mensaje | `/bandeja` |
| `public/sesion.js` | Sesión única del sitio: ingresar, saber quién es y mandarlo a su página | `/sesion.js` |
| `public/marca/` | Logos | `/marca/` |
| `lib/servicio.js` | Qdrant + Gemini + control de duplicados (un registro por pregunta, en el formato que lee n8n) | (lo usan las Functions de `chat-web`) |
| `lib/sesion.js` | Valida el token de Supabase y dice si es un gestor o un empleado | |
| `lib/supabase.js`, `lib/tramites.js`, `lib/bandeja.js` | Llamadas a Supabase con el token de la persona (RLS), trámites de los empleados y bandeja de GH | |

Las otras páginas del sitio (`/ingresar`, `/tramites`) están en `../chat-web/paginas/`, y la API en `../chat-web/functions/api/`.

## Quién entra a dónde

- **Gestión Humana** (tabla `gestores`): `/bandeja` y `/conocimiento`. Al ingresar va a la bandeja.
- **Empleados** (tabla `empleados`): `/tramites`.
- Sin sesión, cualquier página privada lleva a `/ingresar` y, después de ingresar, devuelve a donde iba.
- Si alguien abre una página que no es de su rol, lo lleva a la suya.
- El servidor lo vuelve a revisar en cada llamada: `/api/preguntas`, `/api/importar`, `/api/estado` y `/api/bandeja` exigen un gestor; `/api/tramites` exige un empleado.
- Las cuentas se crean con `../supabase/sembrar.mjs` (ver `../supabase/README.md`). En la demo se entra con cédula y contraseña; en producción será el correo corporativo (decisión D1), y el campo ya acepta un correo completo.

## Probar y publicar

Todo se hace desde `../chat-web` (ver el README de la raíz):

```bash
cd ../chat-web
npm install
npm run dev      # http://127.0.0.1:8790
npm run deploy   # publica prebelia.pages.dev
```

## Chat web y el Flujo 3 de n8n

`chat.html` le pasa cada mensaje a `/api/chat`, que lo reenvía al **Flujo 3** de n8n
(`../flujos/flujo3_chatbot_web.json`): el mismo agente de WhatsApp (Groq + memoria + Qdrant).
Al mismo tiempo busca en Qdrant las preguntas más parecidas y las muestra como fuentes.

1. En n8n, importa `flujo3_chatbot_web.json` y conecta las credenciales de Groq, Qdrant y Gemini.
2. Publica (activa) el flujo.
3. Copia la **Production URL** del nodo **Mensaje de la página web** (termina en `/chat`).
4. Guárdala en Cloudflare como `N8N_CHAT_URL` del proyecto `prebelia`.

Si no se configura `N8N_CHAT_URL`, el chat muestra un aviso en lugar de responder.

## Importante

- El modelo de embeddings (`gemini-embedding-001`) debe ser el mismo que usa el bot en n8n.
- La colección se configura en `../chat-web/wrangler.toml` (`QDRANT_COLLECTION`).
- Usa **Exportar Excel** de vez en cuando como copia de seguridad: el plan gratis de Qdrant puede borrar el cluster si pasa semanas sin uso.
