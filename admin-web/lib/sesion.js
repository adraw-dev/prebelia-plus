// Sesión de PrebelIA (etapa 3 de docs/plan-hibrido.md y sitio unificado).
// Valida el token de Supabase que manda la página y dice quién es la persona: un gestor de Gestión Humana
// o un empleado. No usa la clave service_role: consulta Supabase con el token de la persona (RLS).

import { HttpError } from './servicio.js';

export function configSupabase(env) {
  const url = String(env.SUPABASE_URL || '').replace(/\/+$/, '');
  const anon = env.SUPABASE_ANON_KEY;
  if (!url || !anon) {
    // Sin configuración todo lo que exige sesión queda cerrado, nunca abierto.
    throw new HttpError(503, 'Falta configurar SUPABASE_URL y SUPABASE_ANON_KEY en Cloudflare: el ingreso está cerrado.');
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

/** Valida el token y devuelve lo necesario para consultar Supabase como esa persona. */
async function validar(env, request) {
  const { url, anon } = configSupabase(env);
  const m = /^Bearer\s+(\S+)$/i.exec(request.headers.get('authorization') || '');
  if (!m) throw new HttpError(401, 'Inicia sesión para continuar.');
  const headers = { apikey: anon, authorization: `Bearer ${m[1]}` };
  const u = await pedir(`${url}/auth/v1/user`, headers);
  if (u.status === 401 || u.status === 403) throw new HttpError(401, 'Tu sesión venció. Vuelve a iniciar sesión.');
  if (!u.ok) throw new HttpError(502, `Supabase respondió ${u.status} al validar la sesión.`);
  const usuario = await u.json().catch(() => null);
  if (!usuario?.id) throw new HttpError(401, 'Tu sesión no es válida. Vuelve a iniciar sesión.');
  return { url, headers, uid: encodeURIComponent(usuario.id) };
}

async function filaPropia(v, tabla, campos) {
  // Se filtra por user_id: Gestión Humana puede leer a todos los empleados.
  const r = await pedir(`${v.url}/rest/v1/${tabla}?select=${campos}&user_id=eq.${v.uid}`, v.headers);
  if (!r.ok) throw new HttpError(502, `Supabase respondió ${r.status} al buscar tu cuenta.`);
  const filas = await r.json().catch(() => []);
  return Array.isArray(filas) && filas.length ? filas[0] : null;
}

/** Devuelve el gestor con sesión ({ cedula, nombre, cargo, admin }) o lanza 401 / 403. */
export async function exigirGestor(env, request) {
  const v = await validar(env, request);
  const g = await filaPropia(v, 'gestores', 'cedula,nombre,cargo,admin');
  if (!g) throw new HttpError(403, 'Esta cuenta no es de Gestión Humana: no puede usar la administración.');
  return g;
}

/**
 * Quién tiene la sesión, para mandarlo a su página: { rol: 'gestor', nombre, cargo, admin }
 * o { rol: 'empleado', nombre, cargo }. Una cuenta que no está en ninguna de las dos tablas recibe 403.
 */
export async function quienEs(env, request) {
  const v = await validar(env, request);
  const g = await filaPropia(v, 'gestores', 'nombre,cargo,admin');
  if (g) return { rol: 'gestor', ...g };
  const e = await filaPropia(v, 'empleados', 'nombre,cargo');
  if (e) return { rol: 'empleado', ...e };
  throw new HttpError(403, 'Tu cuenta no tiene acceso a PrebelIA. Escríbele a Gestión Humana.');
}
