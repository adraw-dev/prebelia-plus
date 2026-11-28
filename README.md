# PrebelIA · Asistente de Gestión Humana de Prebel

Chatbot que responde dudas de los colaboradores de Prebel (cesantías, créditos, auxilios, licencias, certificados…) por **WhatsApp** y por **web**, usando la base oficial de Gestión Humana (110 preguntas en 14 temas). Antes se llamaba *Quantia*.

- Web publicada: **https://prebelia.pages.dev** (la dirección anterior `quantia-chat.pages.dev` redirige aquí). Es **un solo sitio** para todos: el chat, el ingreso, los trámites de los empleados y la administración de Gestión Humana.
- Proyecto del hackathon Estud-IA.

## Cómo funciona

```
Colaborador ──WhatsApp──▶ n8n · Flujo 2 ─┐
Colaborador ──web: /─────▶ prebelia.pages.dev ──▶ n8n · Flujo 3 ─┤
                                                                  ├─▶ Agente ──▶ busca en Qdrant (vectores Gemini)
Cualquiera ──/ingresar──▶ identifica quién es ─┬─▶ empleado: /tramites ──────────────▶ Supabase
                                               └─▶ Gestión Humana: /bandeja ─────────▶ Supabase
                                                                   /conocimiento ────▶ Qdrant (carga y edita la base)
```

**Base híbrida** (`docs/plan-hibrido.md`): Qdrant guarda el conocimiento del bot; Supabase guarda personas, ingreso y trámites.

| Pieza | Tecnología |
|---|---|
| Orquestación | n8n (hoy en `stagingn8n.ieb.co`) |
| Modelo de respuestas | OpenAI (`gpt-5-mini`; **se retira el 11-dic-2026**, hay que cambiarlo) |
| Búsqueda | Gemini `gemini-embedding-001` (3072 dims) + Qdrant Cloud, colección `gestion_humana` |
| Web | Cloudflare Pages + Functions |

## Carpetas

| Carpeta | Qué hay |
|---|---|
| `chat-web/` | **El sitio único** (proyecto Pages `prebelia`): toda la API (`functions/api/`), las páginas `/ingresar` y `/tramites` (`paginas/`) y `preparar.mjs`, que arma `public/` con todas las páginas. |
| `admin-web/` | Fuente de las páginas de Gestión Humana (`/conocimiento`, `/bandeja`), del chat (`chat.html`), de la sesión compartida (`sesion.js`) y de la lógica del servidor (`lib/`). Ya no se publica sola (ver `admin-web/LEEME.md`). |
| `supabase/` | Esquema, permisos por fila, datos de prueba y pruebas de la base de personas y trámites (ver `supabase/README.md` y `docs/plan-hibrido.md`). |
| `docs/` | `plan-hibrido.md`: plan de la base híbrida (Qdrant para el conocimiento, Supabase para personas y trámites). |
| `redireccion-quantia/` | Redirección 301 de la dirección vieja (`quantia-chat`) a la nueva. |
| `flujos/` | Flujos de n8n exportados y las **instrucciones del agente** (`instrucciones_agente_whatsapp.txt` → Flujo 2, `instrucciones_agente_web.txt` → Flujo 3). |
| `base_conocimiento/` | La base oficial en Excel/CSV (hoja "Pendientes Prebel" con 27 dudas por confirmar). |
| `herramientas/` | Scripts de Python que generan la base (`datos.py` + `generar.py`), las instrucciones del agente (`prompts.py`) y los PDF de inventario y costos. |
| `documentos/` | PDF de inventario tecnológico y costos de operación. |
| `video/quantia-lanzamiento/` | Video de lanzamiento hecho en código (`quantia.html` con `seek(t)`, `render.py`, `audio.py`, `capture.py`). Videos finales en `out/`. |
| `qr/` | Código QR del chat (`prebelia-qr.*`). |

## Correr en local

Requisitos: Node.js 18+, Python 3.11+.

```bash
cd chat-web
npm install
npm run dev
# todo en http://127.0.0.1:8790 : el chat en /, el ingreso en /ingresar
```

Al ingresar, el sitio identifica a la persona: Gestión Humana va a `/bandeja` (y desde ahí a `/conocimiento`) y los empleados a `/tramites`. Las cuentas de prueba están en `supabase/README.md`.

Las llaves van en `chat-web/.dev.vars`. **No están en el repositorio**: copia `chat-web/.dev.vars.example` y llénalo. Son `QDRANT_URL`, `QDRANT_API_KEY`, `GEMINI_API_KEY`, `N8N_CHAT_URL` (Production URL del Chat Trigger del Flujo 3), `SUPABASE_URL` y `SUPABASE_ANON_KEY`. Si alguna se cambia, actualiza el archivo y los secretos de Cloudflare.

## Publicar el sitio

```bash
cd chat-web
npm install
npx wrangler login
npm run deploy
```

Los secretos se cargan una vez con `npx wrangler pages secret bulk .dev.vars --project-name prebelia`.

Los trámites (`/tramites`) se apagan sin tocar el chat cambiando `TRAMITES_ACTIVOS` a `"false"`, en `chat-web/wrangler.toml` o en Cloudflare. Gestión Humana sigue pudiendo ingresar.

El proyecto aparte `base-conocimiento-gh` (la administración publicada sola) ya no se usa: si existe en Cloudflare, se puede borrar.

## Cambiar las instrucciones del agente

1. Editar `herramientas/prompts.py` (o `datos.py` para la base). La lista de trámites que el bot enlaza a `/tramites` sale de `supabase/datos-prueba.json`: si cambia el catálogo, vuelve a generar.
2. `python -I herramientas/prompts.py flujos` → regenera los `.txt` y los JSON de los flujos.
3. Pegar cada `.txt` en n8n → nodo *Agente Gestión Humana* → *System Message* → guardar y publicar.

## Pendientes conocidos

- **Cambiar el modelo de OpenAI antes del 11-dic-2026** (gpt-5-mini se retira; ver `documentos/PrebelIA_costos_operacion.pdf`).
- Prebel debe confirmar las 27 dudas de la hoja "Pendientes Prebel".
- En celular, las esferas del fondo del chat pueden tapar el texto de las respuestas.
- El bot a veces incluye teléfonos y correos de contacto aunque no se pidan.
- Para producción: n8n propio de Prebel, número de WhatsApp propio y verificado, cuentas de OpenAI/Gemini a nombre de Prebel.

## Datos sensibles

Las llaves (`.dev.vars`, `supabase/.env`) **no se suben**: están en `.gitignore`. La base de conocimiento incluye nombres, teléfonos y correos de personas de Gestión Humana.

Las llaves reales de Qdrant, Gemini, Groq y WhatsApp sí quedaron en el historial del repositorio original (`chatbot-prebelia`), así que **hay que rotarlas** (etapa 0 de `docs/plan-hibrido.md`): crear nuevas y borrar las viejas.
