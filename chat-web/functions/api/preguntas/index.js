import { listar, crear, json, errorJson, leerJson } from '../../../../admin-web/lib/servicio.js';

// GET /api/preguntas  → lista todo lo que hay en Qdrant
export async function onRequestGet({ env }) {
  try {
    return json(await listar(env));
  } catch (e) {
    return errorJson(e);
  }
}

// POST /api/preguntas → crea una pregunta nueva
export async function onRequestPost({ request, env }) {
  try {
    return json(await crear(env, await leerJson(request)), 201);
  } catch (e) {
    return errorJson(e);
  }
}
