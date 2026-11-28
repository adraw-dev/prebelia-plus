// Sesión de Gestión Humana para la administración (etapa 3 de docs/plan-hibrido.md).
// Valida el token de Supabase que manda la página y exige que la cuenta sea de un gestor.
// No usa la clave service_role: consulta Supabase con el token de la persona, así aplican los permisos por fila.

import { HttpError } from './servicio.js';

export function configSupabase(env) {
  const url = String(env.SUPABASE_URL || '').replace(/\/+$/, '');
  const anon = env.SUPABASE_ANON_KEY;
  if (!url || !anon) {
    // Sin configuración la administración queda cerrada, nunca abierta.
    throw new HttpError(503, 'Falta configurar SUPABASE_URL y SUPABASE_ANON_KEY en Cloudflare: la administración queda cerrada.');
  }
  return { url, anon };
}

async function pedir(url, headers) {
  try {
    return await fetch(url, { headers, signal: AbortSignal.timeout(10000) });
  } catch {
    throw new HttpError(502, 'No se pudo conectar con Supabase para validar la sesión. Intenta de nuevo en un momento.');
  }
}

/** Devuelve el gestor con sesión ({ cedula, nombre, cargo, admin }) o lanza 401 / 403. */
export async function exigirGestor(env, request) {
  const { url, anon } = configSupabase(env);
  const m = /^Bearer\s+(\S+)$/i.exec(request.headers.get('authorization') || '');
  if (!m) throw new HttpError(401, 'Inicia sesión para continuar.');
  const headers = { apikey: anon, authorization: `Bearer ${m[1]}` };

  const u = await pedir(`${url}/auth/v1/user`, headers);
  if (u.status === 401 || u.status === 403) throw new HttpError(401, 'Tu sesión venció. Vuelve a iniciar sesión.');
  if (!u.ok) throw new HttpError(502, `Supabase respondió ${u.status} al validar la sesión.`);
  const usuario = await u.json().catch(() => null);
  if (!usuario?.id) throw new HttpError(401, 'Tu sesión no es válida. Vuelve a iniciar sesión.');

  // Con el token de la persona, la política "gestor lee su fila" solo devuelve su propia fila.
  const g = await pedir(
    `${url}/rest/v1/gestores?select=cedula,nombre,cargo,admin&user_id=eq.${encodeURIComponent(usuario.id)}`,
    headers,
  );
  if (!g.ok) throw new HttpError(502, `Supabase respondió ${g.status} al buscar la cuenta de Gestión Humana.`);
  const filas = await g.json().catch(() => []);
  if (!Array.isArray(filas) || !filas.length) {
    throw new HttpError(403, 'Esta cuenta no es de Gestión Humana: no puede usar la administración.');
  }
  return filas[0];
}
