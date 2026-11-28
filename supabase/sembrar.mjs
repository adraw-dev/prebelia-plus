// Carga los datos de prueba FICTICIOS en Supabase (decisiones D1 y D7 de docs/plan-hibrido.md):
// crea las cuentas (correo <cédula>@prebelia.demo, contraseña = la cédula) e inserta empleados, gestores,
// el catálogo de trámites y dos trámites de ejemplo. Se puede correr varias veces sin duplicar.
//
// Uso, desde la carpeta supabase (después de ejecutar esquema.sql en el SQL Editor):
//   node --use-system-ca sembrar.mjs
//
// Necesita supabase/.env con SUPABASE_URL y SUPABASE_SERVICE_ROLE_KEY (clave privada: nunca en el navegador).

import { readFileSync } from 'node:fs'

try {
  process.loadEnvFile(new URL('./.env', import.meta.url))
} catch {
  /* se usan las variables del entorno */
}

const URL_BASE = process.env.SUPABASE_URL?.replace(/\/$/, '')
const CLAVE = process.env.SUPABASE_SERVICE_ROLE_KEY
if (!URL_BASE || !CLAVE) {
  console.error('Falta SUPABASE_URL o SUPABASE_SERVICE_ROLE_KEY en supabase/.env')
  process.exit(1)
}

export const DOMINIO = 'prebelia.demo'
const datos = JSON.parse(readFileSync(new URL('./datos-prueba.json', import.meta.url), 'utf8'))
const cabeceras = { apikey: CLAVE, Authorization: `Bearer ${CLAVE}`, 'Content-Type': 'application/json' }

async function pedir(ruta, opciones = {}) {
  const r = await fetch(`${URL_BASE}${ruta}`, { ...opciones, headers: { ...cabeceras, ...(opciones.headers || {}) } })
  const texto = await r.text()
  const cuerpo = texto ? JSON.parse(texto) : null
  return { ok: r.ok, status: r.status, cuerpo }
}

async function usuariosExistentes() {
  const r = await pedir('/auth/v1/admin/users?per_page=1000')
  if (!r.ok) throw new Error(`No se pudo listar usuarios (${r.status}): ${JSON.stringify(r.cuerpo)}`)
  return new Map(r.cuerpo.users.map((u) => [u.email, u.id]))
}

async function upsert(tabla, filas, conflicto) {
  if (!filas.length) return
  const r = await pedir(`/rest/v1/${tabla}?on_conflict=${conflicto}`, {
    method: 'POST',
    headers: { Prefer: 'resolution=merge-duplicates,return=minimal' },
    body: JSON.stringify(filas),
  })
  if (!r.ok) throw new Error(`Error en ${tabla} (${r.status}): ${JSON.stringify(r.cuerpo)}`)
}

const existentes = await usuariosExistentes()

/** Crea la cuenta (si no existe) y devuelve su id. */
async function cuenta(cedula, nombre) {
  const correo = `${cedula}@${DOMINIO}`
  const id = existentes.get(correo)
  if (id) {
    console.log(`Cuenta existente: ${nombre} (${cedula})`)
    return id
  }
  const r = await pedir('/auth/v1/admin/users', {
    method: 'POST',
    body: JSON.stringify({ email: correo, password: cedula, email_confirm: true, user_metadata: { cedula } }),
  })
  if (!r.ok) throw new Error(`No se pudo crear ${correo} (${r.status}): ${JSON.stringify(r.cuerpo)}`)
  console.log(`Cuenta creada: ${nombre} (${cedula})`)
  return r.cuerpo.id
}

await upsert('tipos_tramite', datos.tipos_tramite, 'id')

for (const g of datos.gestores) {
  await upsert('gestores', [{ ...g, user_id: await cuenta(g.cedula, g.nombre) }], 'cedula')
}

for (const e of datos.empleados) {
  await upsert('empleados', [{ ...e, user_id: await cuenta(e.cedula, e.nombre) }], 'cedula')
}

// Trámites de ejemplo con fechas relativas a hoy. Con service_role el trigger respeta el estado que se envía.
const DIA = 86400000
await upsert(
  'tramites',
  datos.tramites.map(({ dias, ...t }) => {
    const creada = new Date(Date.now() - dias * DIA)
    const tipo = datos.tipos_tramite.find((x) => x.id === t.tipo_id)
    return {
      comentario: null,
      ...t,
      titulo: tipo.nombre,
      responsable: tipo.contacto_id,
      creada: creada.toISOString(),
      en_revision: t.estado !== 'enviada' ? new Date(creada.getTime() + DIA).toISOString() : null,
      lista: ['aprobada', 'rechazada'].includes(t.estado) ? new Date(creada.getTime() + 2 * DIA).toISOString() : null,
    }
  }),
  'id',
)

console.log(
  `Listo: ${datos.empleados.length} empleados, ${datos.gestores.length} cuentas de Gestión Humana, ` +
    `${datos.tipos_tramite.length} tipos de trámite y ${datos.tramites.length} trámites de ejemplo.`,
)
