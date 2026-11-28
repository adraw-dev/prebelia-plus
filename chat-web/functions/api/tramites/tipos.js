import { json, errorJson } from '../../../../admin-web/lib/servicio.js';
import { catalogo } from '../../../../admin-web/lib/tramites.js';

// GET /api/tramites/tipos → { tipos } (catálogo de trámites activos)
export async function onRequestGet({ data }) {
  try {
    return json(await catalogo(data.sesion));
  } catch (e) {
    return errorJson(e);
  }
}
