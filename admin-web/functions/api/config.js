import { json, errorJson } from '../../lib/servicio.js';
import { configSupabase } from '../../lib/sesion.js';

// GET /api/config (pública) → { supabaseUrl, supabaseAnonKey }
// Son valores públicos: la clave anon solo sirve con los permisos por fila de Supabase.
export async function onRequestGet({ env }) {
  try {
    const { url, anon } = configSupabase(env);
    return json({ supabaseUrl: url, supabaseAnonKey: anon });
  } catch (e) {
    return errorJson(e);
  }
}
