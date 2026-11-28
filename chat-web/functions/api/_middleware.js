import { errorJson } from '../../../admin-web/lib/servicio.js';
import { exigirGestor } from '../../../admin-web/lib/sesion.js';
import { tokenDe } from '../../../admin-web/lib/supabase.js';

// Toda la API exige una sesión de Gestión Humana (Supabase), menos:
//   /api/chat       el chat sigue anónimo
//   /api/temas      lista pública de temas del chat (sin respuestas)
//   /api/config     URL y clave pública de Supabase, para que las páginas puedan iniciar sesión
//   /api/yo         dice si la sesión es de un gestor o de un empleado (valida el token por su cuenta)
//   /api/tramites/* trámites de los empleados: los protege su propio middleware (tramites/_middleware.js)
const PUBLICAS = new Set(['/api/chat', '/api/temas', '/api/config', '/api/yo']);

export async function onRequest(context) {
  const ruta = new URL(context.request.url).pathname.replace(/\/+$/, '');
  if (PUBLICAS.has(ruta) || ruta === '/api/tramites' || ruta.startsWith('/api/tramites/')) return context.next();
  try {
    context.data.gestor = await exigirGestor(context.env, context.request);
    context.data.token = tokenDe(context.request); // para consultar Supabase como el gestor (RLS)
  } catch (e) {
    return errorJson(e);
  }
  return context.next();
}
