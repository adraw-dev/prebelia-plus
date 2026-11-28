import { listar, json, errorJson } from '../../../admin-web/lib/servicio.js';

// GET /api/preguntas (solo lectura): lo mínimo para pintar los temas del chat.
// No expone respuestas completas ni permite crear, editar o borrar.
export async function onRequestGet({ env }) {
  try {
    const { registros } = await listar(env);
    return json({
      registros: registros
        .filter((r) => r.tipo === 'pregunta')
        .map(({ tipo, codigo, pregunta, categoria }) => ({ tipo, codigo, pregunta, categoria })),
    });
  } catch (e) {
    return errorJson(e);
  }
}
