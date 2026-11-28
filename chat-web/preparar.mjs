// Arma public/ para publicar: el chat de admin-web como página de inicio (así hay una sola versión de chat.html)
// y la página de trámites de los empleados (paginas/tramites.html). public/ se borra y se vuelve a crear cada vez.
import { cpSync, mkdirSync, rmSync, readFileSync, writeFileSync } from 'node:fs';
const origen = new URL('../admin-web/public/', import.meta.url);
const destino = new URL('./public/', import.meta.url);
rmSync(destino, { recursive: true, force: true });
mkdirSync(destino, { recursive: true });
cpSync(new URL('marca/', origen), new URL('marca/', destino), { recursive: true });

// Ninguna página pública puede enlazar a la administración.
function copiar(desde, nombre, hacia) {
  const html = readFileSync(desde, 'utf8');
  if (/index\.html|\/admin/i.test(html)) throw new Error(`${nombre} enlaza a la administración: revisa antes de publicar.`);
  writeFileSync(new URL(hacia, destino), html);
}
copiar(new URL('chat.html', origen), 'chat.html', 'index.html');
copiar(new URL('./paginas/tramites.html', import.meta.url), 'paginas/tramites.html', 'tramites.html');
