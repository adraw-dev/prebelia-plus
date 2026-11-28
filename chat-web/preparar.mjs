// Arma public/ del sitio único de PrebelIA (prebelia.pages.dev). public/ se borra y se vuelve a crear cada vez.
//
//   /              chat anónimo           ← admin-web/public/chat.html
//   /ingresar      ingreso único          ← paginas/ingresar.html (identifica y manda a cada quien a lo suyo)
//   /tramites      empleados              ← paginas/tramites.html
//   /bandeja       Gestión Humana         ← admin-web/public/bandeja.html
//   /conocimiento  Gestión Humana         ← admin-web/public/index.html
//   /sesion.js     sesión compartida      ← admin-web/public/sesion.js
import { cpSync, mkdirSync, rmSync, readFileSync, writeFileSync } from 'node:fs';
const admin = new URL('../admin-web/public/', import.meta.url);
const paginas = new URL('./paginas/', import.meta.url);
const destino = new URL('./public/', import.meta.url);
rmSync(destino, { recursive: true, force: true });
mkdirSync(destino, { recursive: true });
cpSync(new URL('marca/', admin), new URL('marca/', destino), { recursive: true });

function copiar(desde, hacia, { publica }) {
  const html = readFileSync(desde, 'utf8');
  // Las páginas públicas (sin sesión) no pueden enlazar directo a las de Gestión Humana:
  // el único camino es /ingresar, que revisa quién es la persona.
  if (publica && /index\.html|\/admin|\/conocimiento|\/bandeja/i.test(html)) {
    throw new Error(`${hacia} enlaza a una página de Gestión Humana: revisa antes de publicar.`);
  }
  writeFileSync(new URL(hacia, destino), html);
}
copiar(new URL('chat.html', admin), 'index.html', { publica: true });
copiar(new URL('ingresar.html', paginas), 'ingresar.html', { publica: true });
copiar(new URL('tramites.html', paginas), 'tramites.html', { publica: false });
copiar(new URL('bandeja.html', admin), 'bandeja.html', { publica: false });
copiar(new URL('index.html', admin), 'conocimiento.html', { publica: false });
copiar(new URL('sesion.js', admin), 'sesion.js', { publica: false });
