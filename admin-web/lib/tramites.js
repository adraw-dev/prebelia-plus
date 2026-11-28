// Trámites de los empleados (etapa 4 de docs/plan-hibrido.md). La usan las Functions de chat-web.
// Todo se hace con el token del empleado, sin la clave service_role: los permisos por fila de Supabase
// deciden qué puede ver y radicar (ver supabase/esquema.sql).

import { HttpError } from './servicio.js';
import { configSupabase } from './sesion.js';

const MAX_COMENTARIO = 2000;
const TIPO_VALIDO = /^[a-z0-9]+(-[a-z0-9]+)*$/;

/** Los trámites se apagan con TRAMITES_ACTIVOS (sin tocar el chat). Solo "true" los enciende. */
export function tramitesActivos(env) {
  return String(env.TRAMITES_ACTIVOS ?? '').trim().toLowerCase() === 'true';
}

async function llamar(s, ruta, init = {}) {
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

async function leer(res, contexto) {
  const data = await res.json().catch(() => null);
  if (res.ok) return data;
  if (res.status === 401) throw new HttpError(401, 'Tu sesión venció. Vuelve a iniciar sesión.');
  const codigo = data?.code;
  if (codigo === '42501') throw new HttpError(403, 'No tienes permiso para hacer eso.');
  if (codigo === '23503') throw new HttpError(400, 'Ese trámite no existe.');
  if (codigo === '23514' && data?.message && !/^new row/i.test(data.message)) throw new HttpError(400, data.message);
  throw new HttpError(502, `${contexto} (Supabase respondió ${res.status}).`);
}

/**
 * Valida la sesión y que la cuenta sea de un empleado. Devuelve el contexto para las demás funciones.
 * Una cuenta de Gestión Humana recibe 403: atiende los trámites desde la administración.
 */
export async function exigirEmpleado(env, request) {
  if (!tramitesActivos(env)) {
    throw new HttpError(503, 'Los trámites no están disponibles por ahora. Si es urgente, escríbele a Gestión Humana.');
  }
  const cfg = configSupabase(env);
  const m = /^Bearer\s+(\S+)$/i.exec(request.headers.get('authorization') || '');
  if (!m) throw new HttpError(401, 'Inicia sesión para ver tus trámites.');
  const s = { cfg, token: m[1], empleado: null };

  const u = await llamar(s, '/auth/v1/user');
  if (u.status === 401 || u.status === 403) throw new HttpError(401, 'Tu sesión venció. Vuelve a iniciar sesión.');
  const usuario = await leer(u, 'No se pudo validar la sesión');
  if (!usuario?.id) throw new HttpError(401, 'Tu sesión no es válida. Vuelve a iniciar sesión.');

  // Se filtra por user_id porque Gestión Humana puede leer a todos los empleados.
  const e = await llamar(s, `/rest/v1/empleados?select=cedula,nombre,cargo,nomina,sede&user_id=eq.${encodeURIComponent(usuario.id)}`);
  const filas = await leer(e, 'No se pudo leer tu perfil');
  if (!Array.isArray(filas) || !filas.length) {
    throw new HttpError(403, 'Esta página es para colaboradores. Gestión Humana atiende los trámites desde la administración.');
  }
  s.empleado = filas[0];
  return s;
}

/** Catálogo de trámites que se pueden radicar. */
export async function catalogo(s) {
  const r = await llamar(s, '/rest/v1/tipos_tramite?select=id,nombre,descripcion,codigo_gh&activo=is.true&order=orden.asc,nombre.asc');
  return { tipos: await leer(r, 'No se pudo cargar el catálogo de trámites') };
}

/** Trámites del empleado con su historial, del más reciente al más antiguo. */
export async function misTramites(s) {
  const campos = 'id,tipo_id,titulo,comentario,estado,nota_gh,creada,en_revision,lista,actualizada,tramite_eventos(estado,nota,creado)';
  const r = await llamar(
    s,
    `/rest/v1/tramites?select=${campos}&cedula=eq.${encodeURIComponent(s.empleado.cedula)}&order=creada.desc&tramite_eventos.order=creado.asc`,
  );
  const { cedula: _cedula, ...empleado } = s.empleado;
  return { empleado, tramites: await leer(r, 'No se pudieron cargar tus trámites') };
}

/** Radica un trámite a nombre de quien tiene la sesión. El responsable, el título y el estado los pone la base. */
export async function radicar(s, datos) {
  const tipo = String(datos?.tipo_id ?? '').trim();
  const comentario = String(datos?.comentario ?? '').replace(/\r\n/g, '\n').trim();
  if (!tipo || tipo.length > 80 || !TIPO_VALIDO.test(tipo)) throw new HttpError(400, 'Elige un trámite de la lista.');
  if (comentario.length > MAX_COMENTARIO) throw new HttpError(400, `El comentario supera ${MAX_COMENTARIO} caracteres.`);
  const r = await llamar(s, '/rest/v1/tramites?select=id,tipo_id,titulo,estado,creada', {
    method: 'POST',
    headers: { prefer: 'return=representation' },
    body: JSON.stringify({ cedula: s.empleado.cedula, tipo_id: tipo, comentario: comentario || null }),
  });
  const filas = await leer(r, 'No se pudo radicar el trámite');
  return { tramite: Array.isArray(filas) ? filas[0] : filas };
}
