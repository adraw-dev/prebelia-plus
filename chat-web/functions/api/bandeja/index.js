import { json, errorJson } from '../../../../admin-web/lib/servicio.js';
import { bandeja } from '../../../../admin-web/lib/bandeja.js';

// GET /api/bandeja → { gestor, tramites } que atiende el gestor con sesión (el middleware ya lo validó)
export async function onRequestGet({ env, data }) {
  try {
    return json({ gestor: data.gestor, ...(await bandeja(env, data.token)) });
  } catch (e) {
    return errorJson(e);
  }
}
