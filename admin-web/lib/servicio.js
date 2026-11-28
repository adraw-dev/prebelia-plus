// Lógica compartida de la API: guarda cada pregunta como UN punto en Qdrant,
// en el mismo formato que usa n8n (payload.content + payload.metadata),
// para que el bot de WhatsApp la encuentre sin cambios.

const MODELO_EMBEDDINGS = 'gemini-embedding-001';
const DIMENSION_POR_DEFECTO = 3072;
const MAX_PREGUNTA = 500;
const MAX_RESPUESTA = 4000;
const MAX_CATEGORIA = 80;
export const MAX_FILAS_POR_IMPORTACION = 25;

export class HttpError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

export function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
  });
}

export function errorJson(err) {
  const status = err instanceof HttpError ? err.status : 500;
  if (status >= 500) console.error(err);
  return json({ error: err.message || 'Error inesperado' }, status);
}

export async function leerJson(request) {
  try {
    return await request.json();
  } catch {
    throw new HttpError(400, 'La solicitud no tiene un JSON válido.');
  }
}

// ---------- Configuración ----------

const VARIABLES_REQUERIDAS = ['QDRANT_URL', 'QDRANT_API_KEY', 'GEMINI_API_KEY'];

function variablesFaltantes(env) {
  return VARIABLES_REQUERIDAS.filter((k) => !env[k]);
}

function config(env) {
  const faltan = variablesFaltantes(env);
  if (faltan.length) {
    throw new HttpError(500, `Faltan variables de configuración en Cloudflare: ${faltan.join(', ')}`);
  }
  return {
    qdrantUrl: env.QDRANT_URL.replace(/\/+$/, ''),
    qdrantKey: env.QDRANT_API_KEY,
    geminiKey: env.GEMINI_API_KEY,
    geminiBase: (env.GEMINI_BASE_URL || 'https://generativelanguage.googleapis.com').replace(/\/+$/, ''),
    coleccion: env.QDRANT_COLLECTION || 'gestion_humana',
  };
}

// ---------- Utilidades de texto ----------

// Normaliza una pregunta para detectar duplicados: sin tildes, minúsculas, sin signos.
export function clave(texto) {
  return String(texto ?? '')
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, ' ')
    .trim();
}

function limpiar(texto) {
  return String(texto ?? '').replace(/\r\n/g, '\n').trim();
}

// Texto que se guarda y se convierte en vector: es lo que el bot lee.
function textoParaBot({ pregunta, respuesta, categoria }) {
  return `${categoria ? `Categoría: ${categoria}\n` : ''}Pregunta: ${pregunta}\nRespuesta: ${respuesta}`;
}

function validar(datos) {
  const pregunta = limpiar(datos?.pregunta);
  const respuesta = limpiar(datos?.respuesta);
  const categoria = limpiar(datos?.categoria);
  if (!pregunta) throw new HttpError(400, 'Falta la pregunta.');
  if (!respuesta) throw new HttpError(400, 'Falta la respuesta.');
  if (pregunta.length > MAX_PREGUNTA) throw new HttpError(400, `La pregunta supera ${MAX_PREGUNTA} caracteres.`);
  if (respuesta.length > MAX_RESPUESTA) throw new HttpError(400, `La respuesta supera ${MAX_RESPUESTA} caracteres.`);
  if (categoria.length > MAX_CATEGORIA) throw new HttpError(400, `La categoría supera ${MAX_CATEGORIA} caracteres.`);
  return { pregunta, respuesta, categoria };
}

function normalizarId(id) {
  const texto = String(id ?? '').trim();
  if (/^\d+$/.test(texto)) return Number(texto);
  if (/^[0-9a-f-]{32,36}$/i.test(texto)) return texto;
  throw new HttpError(400, 'Identificador no válido.');
}

// ---------- Qdrant ----------

async function qdrant(cfg, method, path, body) {
  let res;
  try {
    res = await fetch(`${cfg.qdrantUrl}${path}`, {
      method,
      headers: { 'api-key': cfg.qdrantKey, 'content-type': 'application/json' },
      body: body ? JSON.stringify(body) : undefined,
    });
  } catch (e) {
    throw new HttpError(502, `No se pudo conectar con Qdrant: ${e.message}`);
  }
  if (res.status === 404) return null;
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    const detalle = data?.status?.error || res.statusText;
    throw new HttpError(502, `Qdrant respondió ${res.status}: ${detalle}`);
  }
  return data.result;
}

const rutaColeccion = (cfg) => `/collections/${encodeURIComponent(cfg.coleccion)}`;

async function infoColeccion(cfg) {
  const info = await qdrant(cfg, 'GET', rutaColeccion(cfg));
  if (!info) return null;
  const size = info.config?.params?.vectors?.size;
  if (typeof size !== 'number') {
    throw new HttpError(500, 'La colección de Qdrant tiene un formato de vectores inesperado.');
  }
  return { dimension: size, total: info.points_count ?? null };
}

async function asegurarColeccion(cfg) {
  const info = await infoColeccion(cfg);
  if (info) return info.dimension;
  await qdrant(cfg, 'PUT', rutaColeccion(cfg), {
    vectors: { size: DIMENSION_POR_DEFECTO, distance: 'Cosine' },
  });
  return DIMENSION_POR_DEFECTO;
}

async function todosLosPuntos(cfg) {
  const puntos = [];
  let offset = null;
  do {
    const r = await qdrant(cfg, 'POST', `${rutaColeccion(cfg)}/points/scroll`, {
      limit: 250,
      with_payload: true,
      with_vector: false,
      ...(offset != null ? { offset } : {}),
    });
    if (!r) return [];
    puntos.push(...r.points);
    offset = r.next_page_offset ?? null;
  } while (offset != null);
  return puntos;
}

async function guardarPuntos(cfg, puntos) {
  if (!puntos.length) return;
  await qdrant(cfg, 'PUT', `${rutaColeccion(cfg)}/points?wait=true`, { points: puntos });
}

function aRegistro(punto) {
  const meta = punto.payload?.metadata || {};
  const contenido = punto.payload?.content ?? punto.payload?.pageContent ?? '';
  if (meta.pregunta) {
    return {
      id: punto.id,
      tipo: 'pregunta',
      codigo: meta.codigo ?? null,
      pregunta: meta.pregunta,
      respuesta: meta.respuesta ?? '',
      categoria: meta.categoria ?? '',
      actualizado: meta.actualizado ?? null,
    };
  }
  // Pedazos cargados con el formulario anterior de n8n (documento cortado).
  return {
    id: punto.id,
    tipo: 'fragmento',
    codigo: null,
    pregunta: '',
    respuesta: contenido,
    categoria: '',
    actualizado: null,
  };
}

// ---------- Gemini (embeddings) ----------

async function embeddings(cfg, textos, dimension) {
  const vectores = [];
  for (let i = 0; i < textos.length; i += 100) {
    const lote = textos.slice(i, i + 100);
    const body = {
      requests: lote.map((text) => ({
        model: `models/${MODELO_EMBEDDINGS}`,
        content: { parts: [{ text }] },
        ...(dimension !== DIMENSION_POR_DEFECTO ? { outputDimensionality: dimension } : {}),
      })),
    };
    let res;
    try {
      res = await fetch(`${cfg.geminiBase}/v1beta/models/${MODELO_EMBEDDINGS}:batchEmbedContents`, {
        method: 'POST',
        headers: { 'x-goog-api-key': cfg.geminiKey, 'content-type': 'application/json' },
        body: JSON.stringify(body),
      });
    } catch (e) {
      throw new HttpError(502, `No se pudo conectar con Gemini: ${e.message}`);
    }
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      throw new HttpError(502, `Gemini respondió ${res.status}: ${data?.error?.message || res.statusText}`);
    }
    for (const e of data.embeddings || []) vectores.push(e.values);
  }
  if (vectores.length !== textos.length) {
    throw new HttpError(502, 'Gemini no devolvió todos los vectores.');
  }
  return vectores;
}

// Código estable y legible para citar una pregunta (GH-001, GH-002…). Nunca se reutiliza.
function generadorDeCodigos(registros) {
  let mayor = 0;
  for (const r of registros) {
    const m = /^GH-(\d+)$/.exec(r.codigo || '');
    if (m) mayor = Math.max(mayor, Number(m[1]));
  }
  return () => `GH-${String(++mayor).padStart(3, '0')}`;
}

function construirPunto(id, datos, vector, origen, codigo) {
  return {
    id,
    vector,
    payload: {
      content: textoParaBot(datos),
      metadata: {
        codigo,
        pregunta: datos.pregunta,
        respuesta: datos.respuesta,
        categoria: datos.categoria,
        clave: clave(datos.pregunta),
        actualizado: new Date().toISOString(),
        origen,
      },
    },
  };
}

function buscarDuplicado(registros, pregunta, excluirId) {
  const c = clave(pregunta);
  return registros.find(
    (r) => r.tipo === 'pregunta' && clave(r.pregunta) === c && String(r.id) !== String(excluirId ?? ''),
  );
}

// ---------- Operaciones públicas ----------

export async function estado(env) {
  const faltan = variablesFaltantes(env);
  if (faltan.length) return { configurado: false, faltan };
  const cfg = config(env);
  const info = await infoColeccion(cfg);
  return {
    configurado: true,
    coleccion: cfg.coleccion,
    existe: Boolean(info),
    total: info?.total ?? 0,
    dimension: info?.dimension ?? null,
  };
}

export async function listar(env) {
  const cfg = config(env);
  const puntos = await todosLosPuntos(cfg);
  const registros = puntos.map(aRegistro);
  const numero = (r) => Number(/^GH-(\d+)$/.exec(r.codigo || '')?.[1] ?? Infinity);
  registros.sort((a, b) => {
    if (a.tipo !== b.tipo) return a.tipo === 'pregunta' ? -1 : 1;
    return numero(a) - numero(b) || a.pregunta.localeCompare(b.pregunta, 'es');
  });
  return { coleccion: cfg.coleccion, registros };
}

// Lista pública para los temas del chat: solo código, pregunta y categoría (nunca las respuestas).
export async function temas(env) {
  const { registros } = await listar(env);
  return {
    registros: registros
      .filter((r) => r.tipo === 'pregunta')
      .map(({ tipo, codigo, pregunta, categoria }) => ({ tipo, codigo, pregunta, categoria })),
  };
}

export async function crear(env, datosEntrada) {
  const cfg = config(env);
  const datos = validar(datosEntrada);
  const registros = (await todosLosPuntos(cfg)).map(aRegistro);
  const dup = buscarDuplicado(registros, datos.pregunta);
  if (dup) {
    throw new HttpError(409, `Ya existe una pregunta igual: "${dup.pregunta}". Edítala en lugar de crear otra.`);
  }
  const dimension = await asegurarColeccion(cfg);
  const [vector] = await embeddings(cfg, [textoParaBot(datos)], dimension);
  const id = crypto.randomUUID();
  const codigo = generadorDeCodigos(registros)();
  await guardarPuntos(cfg, [construirPunto(id, datos, vector, 'manual', codigo)]);
  return { id, codigo, ...datos };
}

export async function actualizar(env, idEntrada, datosEntrada) {
  const cfg = config(env);
  const id = normalizarId(idEntrada);
  const datos = validar(datosEntrada);
  const existente = await qdrant(cfg, 'GET', `${rutaColeccion(cfg)}/points/${encodeURIComponent(id)}`);
  if (!existente) throw new HttpError(404, 'Esa pregunta ya no existe. Recarga la página.');
  const registros = (await todosLosPuntos(cfg)).map(aRegistro);
  const dup = buscarDuplicado(registros, datos.pregunta, id);
  if (dup) {
    throw new HttpError(409, `Ya existe otra pregunta igual: "${dup.pregunta}".`);
  }
  const dimension = await asegurarColeccion(cfg);
  const [vector] = await embeddings(cfg, [textoParaBot(datos)], dimension);
  const codigo = existente.payload?.metadata?.codigo || generadorDeCodigos(registros)();
  await guardarPuntos(cfg, [construirPunto(id, datos, vector, 'manual', codigo)]);
  return { id, codigo, ...datos };
}

export async function borrar(env, idEntrada) {
  const cfg = config(env);
  const id = normalizarId(idEntrada);
  await qdrant(cfg, 'POST', `${rutaColeccion(cfg)}/points/delete?wait=true`, { points: [id] });
  return { id, borrado: true };
}

// Busca en Qdrant las preguntas más parecidas a un texto (las que el bot usaría para responder).
export async function buscar(env, texto, limite = 4) {
  const cfg = config(env);
  const consulta = limpiar(texto);
  if (!consulta) throw new HttpError(400, 'Escribe una pregunta.');
  const info = await infoColeccion(cfg);
  if (!info) return [];
  const [vector] = await embeddings(cfg, [consulta], info.dimension);
  const r = await qdrant(cfg, 'POST', `${rutaColeccion(cfg)}/points/search`, {
    vector,
    limit: limite + 2,
    with_payload: true,
  });
  return (r || [])
    .map((p) => ({ ...aRegistro(p), score: p.score }))
    .filter((x) => x.tipo === 'pregunta')
    .slice(0, limite);
}

// Envía un mensaje al mismo agente de n8n que responde por WhatsApp (su Chat Trigger público)
// y, en paralelo, busca las preguntas de la base más relacionadas para mostrarlas como fuentes.
export async function conversar(env, mensaje, sesion) {
  const texto = limpiar(mensaje);
  if (!texto) throw new HttpError(400, 'Escribe una pregunta.');
  if (texto.length > 1000) throw new HttpError(400, 'El mensaje es muy largo (máximo 1000 caracteres).');
  if (!env.N8N_CHAT_URL) {
    throw new HttpError(500, 'Falta configurar N8N_CHAT_URL (la dirección del chat público de n8n).');
  }
  const idSesion = /^[A-Za-z0-9_-]{8,64}$/.test(String(sesion || '')) ? sesion : crypto.randomUUID();

  const [respuesta, fuentes] = await Promise.allSettled([
    fetch(env.N8N_CHAT_URL, {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ action: 'sendMessage', sessionId: idSesion, chatInput: texto }),
      signal: AbortSignal.timeout(90000),
    }),
    buscar(env, texto, 3),
  ]);

  if (respuesta.status === 'rejected') {
    throw new HttpError(502, 'El asistente no respondió a tiempo. Intenta de nuevo en un momento.');
  }
  const res = respuesta.value;
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new HttpError(502, `El asistente respondió con un error (${res.status}). Revisa que el flujo de n8n esté publicado.`);
  }
  const salida = Array.isArray(data) ? data[0] : data;
  const textoRespuesta = String(salida?.output ?? salida?.text ?? salida?.respuesta ?? '').trim();
  if (!textoRespuesta) throw new HttpError(502, 'El asistente no devolvió una respuesta.');

  return {
    sesion: idSesion,
    respuesta: textoRespuesta,
    fuentes: fuentes.status === 'fulfilled'
      ? fuentes.value.map(({ codigo, pregunta, categoria, score }) => ({ codigo, pregunta, categoria, score }))
      : [],
  };
}

// Importa filas {pregunta, respuesta, categoria}. Si la pregunta ya existe
// (misma pregunta sin importar tildes/mayúsculas), la ACTUALIZA: nunca duplica.
export async function importar(env, filasEntrada) {
  const cfg = config(env);
  if (!Array.isArray(filasEntrada) || !filasEntrada.length) {
    throw new HttpError(400, 'No llegaron filas para importar.');
  }
  if (filasEntrada.length > MAX_FILAS_POR_IMPORTACION) {
    throw new HttpError(400, `Envía máximo ${MAX_FILAS_POR_IMPORTACION} filas por solicitud.`);
  }

  const registros = (await todosLosPuntos(cfg)).map(aRegistro);
  const porClave = new Map(registros.filter((r) => r.tipo === 'pregunta').map((r) => [clave(r.pregunta), r]));

  const resultado = { creadas: 0, actualizadas: 0, sinCambios: 0, errores: [] };
  const pendientes = [];
  const siguienteCodigo = generadorDeCodigos(registros);

  filasEntrada.forEach((fila, i) => {
    let datos;
    try {
      datos = validar(fila);
    } catch (e) {
      resultado.errores.push({ fila: fila?.fila ?? i + 1, motivo: e.message });
      return;
    }
    const c = clave(datos.pregunta);
    const existente = porClave.get(c);
    if (existente) {
      const igual =
        existente.respuesta === datos.respuesta &&
        (existente.categoria || '') === datos.categoria &&
        existente.pregunta === datos.pregunta;
      if (igual) {
        resultado.sinCambios++;
        return;
      }
      const codigo = existente.codigo || siguienteCodigo();
      pendientes.push({ id: existente.id, datos, nuevo: false, codigo });
      porClave.set(c, { ...existente, ...datos, codigo });
    } else {
      const id = crypto.randomUUID();
      const codigo = siguienteCodigo();
      pendientes.push({ id, datos, nuevo: true, codigo });
      porClave.set(c, { id, tipo: 'pregunta', ...datos, codigo });
    }
  });

  if (pendientes.length) {
    // Si el archivo trae la misma pregunta dos veces, gana la última.
    const creadosAqui = new Set(pendientes.filter((p) => p.nuevo).map((p) => String(p.id)));
    const unicos = [...new Map(pendientes.map((p) => [String(p.id), p])).values()].map((p) => ({
      ...p,
      nuevo: creadosAqui.has(String(p.id)),
    }));
    const dimension = await asegurarColeccion(cfg);
    const vectores = await embeddings(cfg, unicos.map((p) => textoParaBot(p.datos)), dimension);
    await guardarPuntos(
      cfg,
      unicos.map((p, i) => construirPunto(p.id, p.datos, vectores[i], 'importado', p.codigo)),
    );
    for (const p of unicos) p.nuevo ? resultado.creadas++ : resultado.actualizadas++;
  }

  return resultado;
}
