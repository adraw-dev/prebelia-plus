import { temas, json, errorJson } from '../../lib/servicio.js';

// GET /api/temas (pública): lo mínimo para pintar los temas del chat. Sin respuestas.
export async function onRequestGet({ env }) {
  try {
    return json(await temas(env));
  } catch (e) {
    return errorJson(e);
  }
}
