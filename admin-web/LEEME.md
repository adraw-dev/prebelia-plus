# Base de conocimiento · Gestión Humana (página web)

Página para que Gestión Humana agregue, edite, borre, importe y exporte las preguntas
que responde el chatbot de WhatsApp. Escribe directamente en Qdrant, en el mismo
formato que lee el bot de n8n: **un registro por pregunta**, sin duplicados.

```
Página (Cloudflare Pages) → función /api (Cloudflare) → Gemini (embeddings) → Qdrant ← Bot n8n
                                  ↑
                     valida la sesión de Gestión Humana con Supabase
```

**Solo entra Gestión Humana.** La página pide cédula y contraseña (cuenta de Supabase Auth) y
el servidor revisa en cada llamada que la cuenta esté en la tabla `gestores`. Una cuenta de
empleado inicia sesión en Supabase, pero la administración la rechaza. Las cuentas se crean con
`../supabase/sembrar.mjs` (ver `../supabase/README.md`).

## Estructura

| Ruta | Qué es |
|---|---|
| `public/index.html` | La página (lo que ve Gestión Humana), con la pantalla de ingreso |
| `functions/api/...` | La API que corre en Cloudflare (guarda las llaves en secreto) |
| `functions/api/_middleware.js` | Exige la sesión de Gestión Humana en toda la API, menos `/api/chat`, `/api/temas` y `/api/config` |
| `lib/servicio.js` | La lógica: Qdrant + Gemini + control de duplicados |
| `lib/sesion.js` | Valida el token de Supabase y que la cuenta sea de un gestor |
| `wrangler.toml` | Configuración de Cloudflare |

## Publicar en Cloudflare (la primera vez)

Desde esta carpeta (`admin-web`), en una terminal:

```bash
npm install
npx wrangler login
npx wrangler pages project create base-conocimiento-gh --production-branch main
npx wrangler pages secret put QDRANT_URL --project-name base-conocimiento-gh
npx wrangler pages secret put QDRANT_API_KEY --project-name base-conocimiento-gh
npx wrangler pages secret put GEMINI_API_KEY --project-name base-conocimiento-gh
npx wrangler pages secret put SUPABASE_URL --project-name base-conocimiento-gh
npx wrangler pages secret put SUPABASE_ANON_KEY --project-name base-conocimiento-gh
npx wrangler pages deploy
```

Sin `SUPABASE_URL` y `SUPABASE_ANON_KEY` la administración queda **cerrada** (responde 503), no abierta.
La clave `service_role` de Supabase **no** va aquí.

- `wrangler login` abre el navegador para entrar a tu cuenta de Cloudflare.
- Cada `secret put` pide el valor: pégalo y presiona Enter. `QDRANT_URL` va con `:6333` al final.
- La página queda en `https://base-conocimiento-gh.pages.dev`.

## Chat web (chat.html) y el Flujo 3 de n8n

La página `chat.html` es el mismo asistente de WhatsApp, pero en la web. La página le pasa
cada mensaje a la función `/api/chat`, y esta lo reenvía al **Flujo 3** de n8n
(`../flujos/flujo3_chatbot_web.json`), que es el mismo agente (Groq + memoria + Qdrant).
Al mismo tiempo busca en Qdrant las preguntas más parecidas y las muestra como fuentes
(son las gotas que se iluminan).

1. En n8n, importa `flujo3_chatbot_web.json` y conecta las credenciales de Groq, Qdrant y
   Gemini (las mismas del flujo de WhatsApp).
2. Publica (activa) el flujo.
3. Abre el nodo **Mensaje de la página web** y copia la **Production URL** del chat. Termina en
   `/chat`, por ejemplo `https://stagingn8n.ieb.co/webhook/e7a1b2c3-…/chat`.
4. Guárdala en Cloudflare como secreto y vuelve a publicar:

```bash
npx wrangler pages secret put N8N_CHAT_URL --project-name base-conocimiento-gh
npx wrangler pages deploy
```

El chat queda en `https://base-conocimiento-gh.pages.dev/chat`. Si no se configura
`N8N_CHAT_URL`, el chat muestra un aviso en lugar de responder.

## Actualizar la página después de un cambio

```bash
npx wrangler pages deploy
```

## Probar en el computador (opcional)

1. Copia `.dev.vars.example` como `.dev.vars` y pon las llaves reales (también `SUPABASE_URL` y `SUPABASE_ANON_KEY`).
2. `npm install` y `npm run dev`, y abre `http://localhost:8788`.
3. Entra con una cuenta de Gestión Humana de prueba (ver `../supabase/README.md`).

## Importante

- **Login de Gestión Humana con Supabase** (etapa 3 de `../docs/plan-hibrido.md`). En la demo se
  entra con cédula y contraseña. En producción se usará el correo corporativo (decisión D1): el campo
  ya acepta un correo completo.
- El chat (`/api/chat`) y la lista de temas del chat (`/api/temas`, sin respuestas) siguen siendo públicos.
- El modelo de embeddings (`gemini-embedding-001`) debe ser el mismo que usa el bot en n8n.
- La colección se configura en `wrangler.toml` (`QDRANT_COLLECTION`).
- Usa **Exportar Excel** de vez en cuando como copia de seguridad: el plan gratis de
  Qdrant puede borrar el cluster si pasa semanas sin uso.
