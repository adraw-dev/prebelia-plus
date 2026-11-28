import { json, errorJson } from '../../../admin-web/lib/servicio.js';
import { configSupabase } from '../../../admin-web/lib/sesion.js';
import { tramitesActivos } from '../../../admin-web/lib/tramites.js';

// GET /api/config (pública) → { tramitesActivos, supabaseUrl, supabaseAnonKey }
// Son valores públicos: la clave anon solo sirve con los permisos por fila de Supabase.
export async function onRequestGet({ env }) {
  try {
    if (!tramitesActivos(env)) return json({ tramitesActivos: false });
    const { url, anon } = configSupabase(env);
    return json({ tramitesActivos: true, supabaseUrl: url, supabaseAnonKey: anon });
  } catch (e) {
    return errorJson(e);
  }
}
