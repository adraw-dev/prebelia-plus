import { json, errorJson, leerJson } from '../../../../admin-web/lib/servicio.js';
import { misTramites, radicar } from '../../../../admin-web/lib/tramites.js';

// GET /api/tramites → { empleado, tramites } del empleado con sesión
export async function onRequestGet({ data }) {
  try {
    return json(await misTramites(data.sesion));
  } catch (e) {
    return errorJson(e);
  }
}

// POST /api/tramites  body: { tipo_id, comentario } → { tramite }
export async function onRequestPost({ request, data }) {
  try {
    return json(await radicar(data.sesion, await leerJson(request)), 201);
  } catch (e) {
    return errorJson(e);
  }
}
