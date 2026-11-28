// Copia el chat de admin-web a public/ (como página de inicio). Así hay una sola versión de chat.html.
import { cpSync, mkdirSync, rmSync, readFileSync, writeFileSync } from 'node:fs';
const origen = new URL('../admin-web/public/', import.meta.url);
const destino = new URL('./public/', import.meta.url);
rmSync(destino, { recursive: true, force: true });
mkdirSync(destino, { recursive: true });
cpSync(new URL('marca/', origen), new URL('marca/', destino), { recursive: true });
const html = readFileSync(new URL('chat.html', origen), 'utf8');
if (/index\.html|\/admin/i.test(html)) throw new Error('chat.html enlaza a la administración: revisa antes de publicar.');
writeFileSync(new URL('index.html', destino), html);
