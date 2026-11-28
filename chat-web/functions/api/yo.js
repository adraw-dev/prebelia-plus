import { json, errorJson } from '../../../admin-web/lib/servicio.js';
import { quienEs } from '../../../admin-web/lib/sesion.js';

// GET /api/yo → { rol: 'gestor' | 'empleado', nombre, cargo, admin? }. Con esto /ingresar manda a cada quien
// a su página: Gestión Humana a /bandeja, los empleados a /tramites.
export async function onRequestGet({ env, request }) {
  try {
    return json(await quienEs(env, request));
  } catch (e) {
    return errorJson(e);
  }
}
