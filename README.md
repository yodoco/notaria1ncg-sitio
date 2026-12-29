# notaria1ncg.com · Sitio web de la Notaría Pública No. 1

Sitio de la Notaría Pública No. 1 de Nuevo Casas Grandes, Chihuahua (Lic. Adrián Javier Contreras Sánchez, Distrito Judicial Galeana).

Diseño aprobado: **C · Nocturna** con **paleta 2 · Institucional sobria**. Sin precios publicados: cada página invita a cotizar por WhatsApp.

## Páginas (12)

| Ruta | Contenido |
| --- | --- |
| `/` | Inicio: la notaría, qué hace un notario, 8 trámites, cómo prepararse, glosario, ubicación, preguntas generales |
| `/servicios/` | Catálogo completo: 8 trámites principales y los demás servicios, por grupo |
| `/servicios/<trámite>/` | 8 páginas: qué es, cuándo se necesita, documentos (imprimibles), pasos, 5 preguntas frecuentes |
| `/contacto/` | WhatsApp, teléfono, correo, mapa, horario y formulario |
| `/aviso-de-privacidad/` | Aviso de privacidad |
| `/404.html` | Página no encontrada |

Además: `sitemap.xml`, `robots.txt` y `llms.txt` (resumen para asistentes de IA). Cada página lleva datos estructurados (Notary, Service, FAQPage, BreadcrumbList).

## Dónde se cambia cada cosa

| Archivo | Qué contiene |
| --- | --- |
| `src/datos/sitio.json` | Datos de la notaría, horario, textos del inicio y contacto, SEO, ID de Analytics y clave del formulario |
| `src/datos/servicios.json` | Los 8 trámites (documentos, pasos, preguntas) y el catálogo de otros servicios |
| `src/contenido/aviso-de-privacidad.md` | Aviso de privacidad |
| `src/estilos/tokens.css` | Colores, tipografía y medidas del diseño |
| `public/` | Logotipo, favicons, imagen para compartir y fotos |

## Cómo se trabaja

1. Los cambios se hacen en `src/` y se construyen con Node 22: `npm ci` y `npm run build`.
2. La carpeta `dist/` resultante **se sube al repositorio**: es lo que Replit publica.
3. Vista previa local: `npm run preview` (sirve `dist/` en el puerto 3000).
4. Para publicar, ver [`docs/PUBLICACION.md`](docs/PUBLICACION.md).

## Pendientes de la notaría

Ver la lista `pendientes` al final de `src/datos/sitio.json`.

---
Desarrollo: Lic. Luis Octavio Domínguez Contreras, MA · 614 161 1905 · loctavio.dominguez@gmail.com
