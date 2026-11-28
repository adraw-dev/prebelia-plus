import { importar, json, errorJson, leerJson } from '../../../admin-web/lib/servicio.js';

// POST /api/importar  body: { filas: [{ pregunta, respuesta, categoria, fila }] }
export async function onRequestPost({ request, env }) {
  try {
    const body = await leerJson(request);
    return json(await importar(env, body?.filas));
  } catch (e) {
    return errorJson(e);
  }
}
