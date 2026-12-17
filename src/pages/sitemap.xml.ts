import S from '../datos/sitio.json';
import SV from '../datos/servicios.json';
const hoy = new Date().toISOString().slice(0, 10);
const rutas = [
  ['/', '1.0'], ['/servicios/', '0.9'],
  ...SV.principales.map((s) => [`/servicios/${s.slug}/`, '0.8']),
  ['/contacto/', '0.7'], ['/aviso-de-privacidad/', '0.2'],
];
export const GET = () => new Response(
  `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n` +
  rutas.map(([r, p]) => `  <url><loc>${S.config.url}${r}</loc><lastmod>${hoy}</lastmod><priority>${p}</priority></url>`).join('\n') +
  `\n</urlset>\n`,
  { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
