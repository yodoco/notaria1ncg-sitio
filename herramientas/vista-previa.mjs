// Servidor mínimo para ver la carpeta dist/ (sin dependencias). Uso: npm run preview
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { join, extname, normalize } from 'node:path';

const raiz = join(process.cwd(), 'dist');
const puerto = Number(process.env.PORT) || 3000;
const tipos = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.ico': 'image/x-icon', '.webp': 'image/webp', '.woff2': 'font/woff2', '.woff': 'font/woff', '.xml': 'application/xml', '.txt': 'text/plain; charset=utf-8', '.json': 'application/json' };

createServer(async (req, res) => {
  let ruta = normalize(decodeURIComponent(new URL(req.url, 'http://x').pathname)).replace(/^(\.\.[/\\])+/, '');
  let archivo = join(raiz, ruta);
  try {
    if ((await stat(archivo)).isDirectory()) archivo = join(archivo, 'index.html');
    res.writeHead(200, { 'Content-Type': tipos[extname(archivo)] || 'application/octet-stream' });
    res.end(await readFile(archivo));
  } catch {
    res.writeHead(404, { 'Content-Type': tipos['.html'] });
    res.end(await readFile(join(raiz, '404.html')).catch(() => 'No encontrado'));
  }
}).listen(puerto, '0.0.0.0', () => console.log(`Vista previa en http://localhost:${puerto}`));
