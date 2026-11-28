import { actualizar, borrar, json, errorJson, leerJson } from '../../../../admin-web/lib/servicio.js';

// PUT /api/preguntas/:id → edita una pregunta (mismo id: no se duplica)
export async function onRequestPut({ request, env, params }) {
  try {
    return json(await actualizar(env, params.id, await leerJson(request)));
  } catch (e) {
    return errorJson(e);
  }
}

// DELETE /api/preguntas/:id → borra una pregunta o fragmento
export async function onRequestDelete({ env, params }) {
  try {
    return json(await borrar(env, params.id));
  } catch (e) {
    return errorJson(e);
  }
}
