import { temas, json, errorJson } from '../../../admin-web/lib/servicio.js';

// GET /api/temas (solo lectura): lo mínimo para pintar los temas del chat. Sin respuestas.
export async function onRequestGet({ env }) {
  try {
    return json(await temas(env));
  } catch (e) {
    return errorJson(e);
  }
}
