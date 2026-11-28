// Bandeja de Gestión Humana (etapa 5 de docs/plan-hibrido.md).
// Todo con el token del gestor: los permisos por fila de Supabase deciden qué trámites ve (los de su
// responsable, o todos si es administrador) y solo le dejan cambiar estado y nota (supabase/esquema.sql).

import { HttpError } from './servicio.js';
import { clienteDe, llamar, leer } from './supabase.js';

const ESTADOS = new Set(['enviada', 'revision', 'aprobada', 'rechazada']);
const ID_VALIDO = /^TR-[A-Z0-9]{4,20}$/;
const MAX_NOTA = 2000;
const CAMPOS =
  'id,cedula,tipo_id,titulo,comentario,estado,responsable,nota_gh,creada,en_revision,lista,actualizada,' +
  'empleado:empleados(nombre,cargo,area,nomina,sede),tramite_eventos(estado,nota,creado)';

/** Trámites que atiende el gestor con sesión, del más reciente al más antiguo. */
export async function bandeja(env, token) {
  const s = clienteDe(env, token);
  const r = await llamar(s, `/rest/v1/tramites?select=${CAMPOS}&order=creada.desc&tramite_eventos.order=creado.asc&limit=500`);
  return { tramites: await leer(r, 'No se pudo cargar la bandeja') };
}

/**
 * Cambia el estado y/o la nota de un trámite. La base valida el paso (enviada → revision → aprobada | rechazada)
 * y que rechazar tenga motivo. Si el trámite no es del responsable del gestor, no se encuentra (404).
 */
export async function atender(env, token, idEntrada, datos) {
  const id = String(idEntrada ?? '').trim();
  if (!ID_VALIDO.test(id)) throw new HttpError(400, 'Radicado no válido.');
  const cambios = {};
  if (datos?.estado !== undefined) {
    if (!ESTADOS.has(datos.estado)) throw new HttpError(400, 'Estado no válido.');
    cambios.estado = datos.estado;
  }
  if (datos?.nota_gh !== undefined) {
    const nota = String(datos.nota_gh ?? '').replace(/\r\n/g, '\n').trim();
    if (nota.length > MAX_NOTA) throw new HttpError(400, `La nota supera ${MAX_NOTA} caracteres.`);
    cambios.nota_gh = nota || null;
  }
  if (!Object.keys(cambios).length) throw new HttpError(400, 'No llegó ningún cambio.');
  if (cambios.estado === 'rechazada' && !cambios.nota_gh) {
    throw new HttpError(400, 'Para rechazar un trámite escribe el motivo en la nota.');
  }

  const s = clienteDe(env, token);
  const r = await llamar(s, `/rest/v1/tramites?id=eq.${encodeURIComponent(id)}&select=${CAMPOS}`, {
    method: 'PATCH',
    headers: { prefer: 'return=representation' },
    body: JSON.stringify(cambios),
  });
  const filas = await leer(r, 'No se pudo actualizar el trámite');
  if (!Array.isArray(filas) || !filas.length) throw new HttpError(404, 'Ese trámite no existe o no lo atiendes tú. Recarga la bandeja.');
  return { tramite: filas[0] };
}
