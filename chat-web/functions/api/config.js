import { json, errorJson } from '../../../admin-web/lib/servicio.js';
import { configSupabase } from '../../../admin-web/lib/sesion.js';
import { tramitesActivos } from '../../../admin-web/lib/tramites.js';

// GET /api/config (pública) → { supabaseUrl, supabaseAnonKey, tramitesActivos }
// Son valores públicos: la clave anon solo sirve con los permisos por fila de Supabase.
// Se entregan aunque los trámites estén apagados: Gestión Humana sigue entrando a la administración.
export async function onRequestGet({ env }) {
  try {
    const { url, anon } = configSupabase(env);
    return json({ supabaseUrl: url, supabaseAnonKey: anon, tramitesActivos: tramitesActivos(env) });
  } catch (e) {
    return errorJson(e);
  }
}
