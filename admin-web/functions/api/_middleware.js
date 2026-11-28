import { errorJson } from '../../lib/servicio.js';
import { exigirGestor } from '../../lib/sesion.js';

// Toda la API de la administración exige una sesión de Gestión Humana (Supabase), menos:
//   /api/chat   el chat sigue anónimo (decisión del plan, etapa 4)
//   /api/temas  lista pública de temas del chat (sin respuestas), igual que en chat-web
//   /api/config URL y clave pública de Supabase, para que la página pueda iniciar sesión
const PUBLICAS = new Set(['/api/chat', '/api/temas', '/api/config']);

export async function onRequest(context) {
  const ruta = new URL(context.request.url).pathname.replace(/\/+$/, '');
  if (PUBLICAS.has(ruta)) return context.next();
  try {
    context.data.gestor = await exigirGestor(context.env, context.request);
  } catch (e) {
    return errorJson(e);
  }
  return context.next();
}
