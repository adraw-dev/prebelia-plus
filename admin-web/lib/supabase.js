// Llamadas a Supabase con el token de la persona (nunca con service_role): los permisos por fila deciden
// qué puede leer y cambiar. Lo usan los trámites de los empleados (tramites.js) y la bandeja de GH (bandeja.js).

import { HttpError } from './servicio.js';
import { configSupabase } from './sesion.js';

/** Token "Bearer" de la cabecera Authorization, o null. */
export function tokenDe(request) {
  return /^Bearer\s+(\S+)$/i.exec(request.headers.get('authorization') || '')?.[1] ?? null;
}

/** Contexto para llamar a Supabase como la persona dueña del token. */
export function clienteDe(env, token) {
  return { cfg: configSupabase(env), token };
}

export async function llamar(s, ruta, init = {}) {
  try {
    return await fetch(`${s.cfg.url}${ruta}`, {
      ...init,
      headers: {
        apikey: s.cfg.anon,
        authorization: `Bearer ${s.token}`,
        'content-type': 'application/json',
        ...(init.headers || {}),
      },
      signal: AbortSignal.timeout(10000),
    });
  } catch {
    throw new HttpError(502, 'No se pudo conectar con el sistema de trámites. Intenta de nuevo en un momento.');
  }
}

/** Lee la respuesta de PostgREST y traduce sus errores a mensajes para la persona. */
export async function leer(res, contexto) {
  const data = await res.json().catch(() => null);
  if (res.ok) return data;
  if (res.status === 401) throw new HttpError(401, 'Tu sesión venció. Vuelve a iniciar sesión.');
  const codigo = data?.code;
  if (codigo === '42501') throw new HttpError(403, 'No tienes permiso para hacer eso.');
  if (codigo === '23503') throw new HttpError(400, 'Ese trámite no existe.');
  // check_violation: los triggers de supabase/esquema.sql escriben el motivo en español.
  if (codigo === '23514' && data?.message && !/^new row/i.test(data.message)) throw new HttpError(400, data.message);
  throw new HttpError(502, `${contexto} (Supabase respondió ${res.status}).`);
}
