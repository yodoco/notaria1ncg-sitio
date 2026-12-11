# notaria1ncg.com · Sitio web de la Notaría Pública No. 1

Sitio de una página para la Notaría Pública No. 1 de Nuevo Casas Grandes, Chihuahua. Paquete Esencial: Inicio, Servicios, El Notario, Ubicación y horario, Contacto, más el aviso de privacidad.

Diseño aprobado: **C · Nocturna** con **paleta 2 · Institucional sobria**.

## Estructura

| Carpeta o archivo | Qué contiene |
| --- | --- |
| `kit/contenido/sitio.json` | Única fuente de textos, datos de contacto, horario, servicios, mapa y SEO |
| `kit/contenido/aviso-de-privacidad.md` | Aviso de privacidad |
| `kit/referencia/` | Versión de referencia aprobada (HTML, `tokens.css`, `sitio.css`, `sitio.js`) |
| `kit/assets/` | Logotipo (SVG y PNG), favicons, imagen para compartir y fotos |
| `kit/herramientas/generar_referencia.py` | Regenera `kit/referencia/` desde `kit/contenido/` |
| `kit/PROMPT-REPLIT.md` | Instrucciones por fases para construir el sitio en Replit con Astro |
| `kit/PUBLICACION.md` | Hosting, dominio, formulario, Analytics y Search Console |

El sitio en Astro (carpetas `src/` y `public/`) lo crea Replit en la raíz de este repositorio.

## Cómo se trabaja

1. Los textos se cambian solo en `kit/contenido/sitio.json`.
2. Para ver la referencia: `cd kit && python3 herramientas/generar_referencia.py` y abrir `kit/referencia/index.html`.
3. En Replit: **Import from GitHub** → `yodoco/notaria1ncg-sitio`, y seguir `kit/PROMPT-REPLIT.md`. Replit hace commits a este mismo repositorio.

## Pendientes de la notaría

Ver la lista `pendientes` al final de `kit/contenido/sitio.json`.

---
Desarrollo: Lic. Luis Octavio Domínguez Contreras, MA · 614 161 1905 · loctavio.dominguez@gmail.com
