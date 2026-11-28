import { json } from '../../lib/servicio.js';

// GET /api/sesion → el gestor con sesión. El middleware ya validó el token (401 / 403 si no).
export async function onRequestGet({ data }) {
  return json({ gestor: data.gestor });
}
