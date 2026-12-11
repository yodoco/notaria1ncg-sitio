# notaria1ncg.com · Sitio web de la Notaría Pública No. 1

Sitio de una página para la Notaría Pública No. 1 de Nuevo Casas Grandes, Chihuahua (Lic. Adrián Javier Contreras Sánchez). Paquete Esencial: Inicio, Servicios, El Notario, Ubicación y horario, Contacto, más el aviso de privacidad.

Diseño aprobado: **C · Nocturna** con **paleta 2 · Institucional sobria**.

## Estructura

| Carpeta o archivo | Qué contiene |
| --- | --- |
| `contenido/sitio.json` | Única fuente de textos, datos de contacto, horario, servicios, mapa y SEO |
| `contenido/aviso-de-privacidad.md` | Borrador del aviso de privacidad (pendiente de aprobación) |
| `referencia/` | Versión de referencia aprobada (HTML, `tokens.css`, `sitio.css`, `sitio.js`) |
| `assets/` | Logotipo (SVG y PNG), favicons, imagen para compartir y fotos |
| `herramientas/generar_referencia.py` | Regenera `referencia/` desde `contenido/` |
| `PROMPT-REPLIT.md` | Instrucciones por fases para construir el sitio en Replit con Astro |
| `PUBLICACION.md` | Hosting, dominio, formulario, Analytics y Search Console |

## Cómo se trabaja

1. Los textos se cambian solo en `contenido/sitio.json`.
2. Para ver la referencia: `python3 herramientas/generar_referencia.py` y abrir `referencia/index.html`.
3. El sitio final se construye en Replit siguiendo `PROMPT-REPLIT.md`; Replit hace commits a este mismo repositorio.

## Pendientes de la notaría

Ver la lista `pendientes` al final de `contenido/sitio.json`.

---
Desarrollo: Lic. Luis Octavio Domínguez Contreras, MA · 614 161 1905 · loctavio.dominguez@gmail.com
