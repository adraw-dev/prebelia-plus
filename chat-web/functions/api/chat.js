import { conversar, json, errorJson, leerJson } from '../../../admin-web/lib/servicio.js';

// POST /api/chat  body: { mensaje, sesion } → { respuesta, sesion, fuentes }
export async function onRequestPost({ request, env }) {
  try {
    const body = await leerJson(request);
    return json(await conversar(env, body?.mensaje, body?.sesion));
  } catch (e) {
    return errorJson(e);
  }
}
