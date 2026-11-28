// Sesión única de PrebelIA para todas las páginas del sitio (/ingresar, /tramites, /bandeja, /conocimiento).
// Identifica a la persona (/api/yo) y la manda a su página: Gestión Humana a /bandeja, los empleados a /tramites.
// Necesita supabase-js cargado antes (window.supabase).
(() => {
  const CLAVE = 'prebelia-sesion';            // una sola sesión para todo el sitio
  const AVISO = 'prebelia-aviso';             // mensaje para mostrar en /ingresar después de redirigir
  const DOMINIO_DEMO = 'prebelia.demo';       // cuentas de la demo (decisión D1): <cédula>@prebelia.demo
  const INICIO = { gestor: '/bandeja', empleado: '/tramites' };
  // Páginas a las que se puede volver después de ingresar, según el rol (evita redirigir a otro sitio).
  const PERMITIDAS = { gestor: ['/bandeja', '/conocimiento'], empleado: ['/tramites'] };

  let sb = null;
  let cfg = null;

  async function iniciar() {
    if (sb) return { sb, cfg };
    const r = await fetch('/api/config');
    const datos = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(datos.error || `No se pudo leer la configuración (${r.status}).`);
    if (!window.supabase?.createClient) throw new Error('No se pudo cargar el inicio de sesión. Revisa tu conexión y recarga la página.');
    cfg = datos;
    sb = window.supabase.createClient(cfg.supabaseUrl, cfg.supabaseAnonKey, {
      auth: { persistSession: true, autoRefreshToken: true, storageKey: CLAVE },
    });
    return { sb, cfg };
  }

  /** Llama a la API del sitio con el token de la sesión. Si la sesión venció, manda a /ingresar. */
  async function api(ruta, opciones = {}) {
    await iniciar();
    const { data } = await sb.auth.getSession();
    const t = data.session?.access_token;
    const res = await fetch(ruta, {
      ...opciones,
      headers: { 'content-type': 'application/json', ...(t ? { authorization: `Bearer ${t}` } : {}) },
    });
    const cuerpo = await res.json().catch(() => ({}));
    if (!res.ok) {
      const e = new Error(cuerpo.error || `Error ${res.status}`);
      e.status = res.status;
      if (res.status === 401 && ruta !== '/api/yo') irAIngresar(e.message);
      throw e;
    }
    return cuerpo;
  }

  function irAIngresar(mensaje) {
    try { if (mensaje) sessionStorage.setItem(AVISO, mensaje); } catch {}
    const aqui = location.pathname + location.search;
    location.replace(`/ingresar${aqui && aqui !== '/ingresar' ? `?siguiente=${encodeURIComponent(aqui)}` : ''}`);
  }

  function tomarAviso() {
    try {
      const m = sessionStorage.getItem(AVISO);
      sessionStorage.removeItem(AVISO);
      return m || '';
    } catch {
      return '';
    }
  }

  /** A dónde va esta persona: la página que pidió (si es de su rol) o la de inicio de su rol. */
  function destino(quien, siguiente) {
    const ruta = String(siguiente || '');
    const camino = ruta.split(/[?#]/)[0].replace(/\/+$/, '');
    // Solo rutas del mismo sitio ("/algo", nunca "//otro-sitio" ni "https://…").
    if (ruta.startsWith('/') && !ruta.startsWith('//') && PERMITIDAS[quien.rol]?.includes(camino)) return ruta;
    return INICIO[quien.rol];
  }

  /**
   * Para las páginas privadas: devuelve quién es si su rol es el pedido. Si no hay sesión lo manda a /ingresar
   * (y después lo devuelve aquí); si es de otro rol lo manda a su propia página.
   */
  async function exigir(rol) {
    await iniciar();
    const { data } = await sb.auth.getSession();
    if (!data.session) {
      irAIngresar();
      return new Promise(() => {});
    }
    let quien;
    try {
      quien = await api('/api/yo');
    } catch (e) {
      if (e.status === 401 || e.status === 403) {
        await sb.auth.signOut().catch(() => {});
        irAIngresar(e.message);
        return new Promise(() => {});
      }
      throw e;
    }
    if (quien.rol !== rol) {
      location.replace(INICIO[quien.rol]);
      return new Promise(() => {});
    }
    return quien;
  }

  /** Ingresa con cédula (o correo) y contraseña. Devuelve quién es, o lanza un error con un mensaje claro. */
  async function entrar(usuario, clave) {
    await iniciar();
    const u = String(usuario || '').trim();
    const correo = u.includes('@') ? u : `${u.replace(/\D/g, '')}@${DOMINIO_DEMO}`;
    let respuesta;
    try {
      respuesta = await sb.auth.signInWithPassword({ email: correo, password: clave });
    } catch {
      throw new Error('No se pudo iniciar sesión. Revisa tu conexión e intenta de nuevo.');
    }
    if (respuesta.error) {
      throw new Error(respuesta.error.status === 400 ? 'Cédula o contraseña incorrecta.' : 'No se pudo iniciar sesión. Revisa tu conexión e intenta de nuevo.');
    }
    try {
      return await api('/api/yo');
    } catch (e) {
      await sb.auth.signOut().catch(() => {});
      throw e;
    }
  }

  /** Si ya hay sesión, quién es (o null). No redirige. */
  async function actual() {
    await iniciar();
    const { data } = await sb.auth.getSession();
    if (!data.session) return null;
    try {
      return await api('/api/yo');
    } catch {
      await sb.auth.signOut().catch(() => {});
      return null;
    }
  }

  async function salir() {
    try { await iniciar(); await sb.auth.signOut(); } catch {}
    location.replace('/ingresar');
  }

  window.PrebeliaSesion = { iniciar, api, exigir, entrar, actual, salir, destino, tomarAviso, INICIO };
})();
