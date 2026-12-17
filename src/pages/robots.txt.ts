import S from '../datos/sitio.json';
export const GET = () => new Response(`User-agent: *\nAllow: /\n\nSitemap: ${S.config.url}/sitemap.xml\n`, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
