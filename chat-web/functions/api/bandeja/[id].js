import { json, errorJson, leerJson } from '../../../../admin-web/lib/servicio.js';
import { atender } from '../../../../admin-web/lib/bandeja.js';

// PATCH /api/bandeja/:id  body: { estado?, nota_gh? } → { tramite }
export async function onRequestPatch({ request, env, data, params }) {
  try {
    return json(await atender(env, data.token, params.id, await leerJson(request)));
  } catch (e) {
    return errorJson(e);
  }
}
