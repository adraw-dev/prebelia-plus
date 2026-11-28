import { errorJson } from '../../../../admin-web/lib/servicio.js';
import { exigirEmpleado } from '../../../../admin-web/lib/tramites.js';

// /api/tramites y todo lo de abajo: exige la sesión de un empleado (Supabase) y que TRAMITES_ACTIVOS sea "true".
export async function onRequest(context) {
  try {
    context.data.sesion = await exigirEmpleado(context.env, context.request);
  } catch (e) {
    return errorJson(e);
  }
  return context.next();
}
