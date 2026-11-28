import { estado, json, errorJson } from '../../../admin-web/lib/servicio.js';

// GET /api/estado → revisa la configuración y la conexión con Qdrant
export async function onRequestGet({ env }) {
  try {
    return json(await estado(env));
  } catch (e) {
    return errorJson(e);
  }
}
