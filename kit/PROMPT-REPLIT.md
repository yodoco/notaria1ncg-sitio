# Kit para construir el sitio en Replit · Notaría Pública No. 1

Diseño aprobado por el cliente: **C · Nocturna** con **paleta 2 · Institucional sobria**, sin foto personal del notario (en su sección va una foto de la recepción). Paquete **Esencial**: una página con 5 secciones, más el aviso de privacidad.

## Qué trae el kit

| Carpeta | Contenido |
| --- | --- |
| `referencia/` | El sitio aprobado funcionando: `index.html`, `aviso-de-privacidad.html`, `tokens.css`, `sitio.css` y `sitio.js`. Ábrelo en el navegador para verlo. |
| `contenido/` | `sitio.json`: todos los textos, datos de contacto, horario, servicios y SEO. `aviso-de-privacidad.md`: borrador del aviso. |
| `assets/` | Logotipo con fondo transparente, favicon, ícono para celular e imagen para compartir en redes (`og-image.png`). |
| `PUBLICACION.md` | Cuentas, dominio, Analytics, Search Console y perfil de Google. |

## Cómo usarlo en Replit

1. En Replit elige **Import from GitHub** y selecciona `yodoco/notaria1ncg-sitio` (autoriza tu cuenta de GitHub si lo pide). El kit ya está en la carpeta `kit/`. Sin GitHub: crea un proyecto nuevo, sube el zip y pide que lo descomprima en `kit/`.
2. Pega primero el **prompt de contexto** y después **una fase por mensaje**, en orden.
3. Al terminar cada fase, revisa sus criterios antes de pasar a la siguiente. Si algo no se parece a la referencia, pide que compare contra `kit/referencia/index.html`.
4. No le pidas que "mejore" el diseño ni los textos: ya están aprobados por el cliente.

---

## Prompt de contexto (pegar primero)

```
Vas a construir el sitio web de la Notaría Pública No. 1 de Nuevo Casas Grandes, Chihuahua, con Astro y salida estática.

Reglas:
1. La referencia visual aprobada por el cliente está en kit/referencia/ (index.html, aviso-de-privacidad.html, tokens.css, sitio.css y sitio.js). Reprodúcela con la mayor fidelidad: mismos colores, tipografías, tamaños, espacios, botones, campos y comportamiento. No cambies el diseño ni agregues adornos.
2. Todos los textos salen de kit/contenido/sitio.json. No inventes ni reescribas textos. Lo que dice "PENDIENTE" se queda visible tal cual hasta que yo lo reemplace en el JSON.
3. Alcance cerrado: página de inicio con 5 secciones (Inicio, Servicios, El Notario, Ubicación y horario, Contacto), página de aviso de privacidad y página 404. No agregues preguntas frecuentes, blog, galería ni fotos de personas. Las únicas fotos son las que indica sitio.json (notario.foto y, si existe, ubicacion.foto_fachada).
4. Sin frameworks de interfaz (nada de React, Vue o Tailwind). HTML semántico, CSS de kit/referencia y JavaScript mínimo.
5. Estructura pensada para crecer después a más páginas sin rehacer:
   - Los textos se importan directo de kit/contenido/sitio.json, sin copiarlos: así hay una sola fuente de textos
   - src/styles/tokens.css y src/styles/sitio.css (copias de la referencia)
   - src/components/: Encabezado, Hero, Servicios, Notario, Ubicacion, Contacto, Pie y BotonWhatsApp (.astro)
   - src/layouts/Base.astro con head, metadatos y scripts
   - src/pages/index.astro, aviso-de-privacidad.astro y 404.astro
   - public/: los archivos de kit/assets/
6. Español de México en todo (lang="es-MX").
7. Accesibilidad WCAG 2.2 AA: contraste, foco visible, áreas de toque de 44 px o más, etiquetas en todos los campos y navegación completa con teclado.
8. Al terminar cada fase, dime qué archivos cambiaste y cómo lo pruebo.
```

## Fase 1 · Estructura y estilos

```
Fase 1. Crea el proyecto Astro con salida estática y la estructura de carpetas del contexto. Copia tokens.css y sitio.css a src/styles y los archivos de kit/assets a public. Arma Base.astro y los componentes con el mismo HTML de kit/referencia/index.html, todavía con los textos escritos a mano. El menú móvil es un <details> como en la referencia. Muéstrame la vista previa.
```

Criterios para pasar a la fase 2:
- [ ] A 390 px y a 1366 px de ancho se ve igual que `kit/referencia/index.html`.
- [ ] Sin desplazamiento horizontal en 360 px.
- [ ] El menú móvil abre, cierra y lleva a cada sección.

## Fase 2 · Contenido desde el JSON

```
Fase 2. Conecta todos los componentes a kit/contenido/sitio.json (import directo); ya no debe quedar texto escrito a mano en los componentes. Los servicios se generan con un map de secciones.servicios.lista; si "documentos" viene vacío, no se muestra esa línea. Cada enlace de WhatsApp se arma con telefonos.whatsapp_e164 (sin el +) y el mensaje: whatsapp.general para el botón principal y el flotante, y whatsapp.por_servicio con el nombre del servicio en minúsculas para cada servicio, codificado con encodeURIComponent. El botón Llamar usa tel: con telefonos.fijo_e164. Conserva los atributos data-evento, data-ubicacion y data-servicio de la referencia. SEO de la estructura: el único H1 de la página es secciones.hero.h1, con el estilo del renglón chico (.eye); el lema secciones.hero.lema va en un <p class="lema"> con el estilo grande, igual que en la referencia. En El Notario, el H2 es notario.titulo, las razones van en una lista <ul> (texto en negritas + explicación) bajo un H3 con notario.razones_titulo, y notario.al_frente va al final en texto chico. En Ubicación muestra ubicacion.zona debajo de la dirección.
```

Criterios:
- [ ] Cambiar un texto en `kit/contenido/sitio.json` lo cambia en el sitio.
- [ ] Cada "Preguntar por WhatsApp" abre el chat con el nombre de su servicio.
- [ ] La página tiene un solo H1 ("Notaría Pública No. 1 en Nuevo Casas Grandes") y el lema se ve igual de grande que en la referencia.
- [ ] El Notario muestra "¿Qué hace un notario?", las 4 razones y la línea "Al frente de la notaría".
- [ ] La foto de la recepción sale con su texto alternativo, width/height y carga diferida (loading="lazy"). Si ubicacion.foto_fachada tiene datos, se muestra arriba del mapa; si es null, no aparece.

## Fase 3 · Formulario, mapa y botón flotante

```
Fase 3. El formulario de contacto envía con fetch a la variable de entorno PUBLIC_FORM_ENDPOINT (servicio de formularios en plan gratuito, como Web3Forms o Formspree; la clave va en variables de entorno, nunca en el código). Conserva la validación de kit/referencia/sitio.js: nombre, teléfono de 10 dígitos y casilla de aviso de privacidad, con mensajes accesibles. Mantén el campo trampa "empresa" contra spam. Muestra el mensaje de éxito o el de error de secciones.contacto.formulario y desactiva el botón mientras envía. El formulario solo pide nombre, teléfono, tipo de trámite y mensaje: no agregues campos.
Para el mapa, usa el iframe de Google Maps con src = secciones.ubicacion.mapa_iframe y title = secciones.ubicacion.mapa_titulo, con loading="lazy", referrerpolicy="strict-origin-when-cross-origin" y allowfullscreen, dentro del recuadro .mapa de la referencia. El enlace "Cómo llegar" usa secciones.ubicacion.url_como_llegar. No uses ninguna API de Google Maps con clave.
```

Criterios:
- [ ] Un envío de prueba llega a recepcionista@notaria1ncg.com.
- [ ] Con campos vacíos aparecen los errores y el foco va al primero.
- [ ] El mapa muestra el perfil "Notaría Pública Número 1" y carga solo al bajar a esa sección.

## Fase 4 · SEO y datos estructurados

```
Fase 4. En Base.astro agrega title y meta description desde sitio.json (seo), canonical, Open Graph, Twitter card, theme-color y favicons (public/favicon.ico, public/favicon.svg y public/apple-touch-icon.png). En el encabezado usa public/logo-notaria1-reducido.svg (versión sin arcos para tamaños chicos) y en la sección del notario public/logo-notaria1.svg. Copia el JSON-LD tipo "Notary" de kit/referencia/index.html y genéralo desde sitio.json, incluido alternateName con negocio.nombre y negocio.nombre_google ("Notaría Pública Número 1", como en el perfil de Google). Agrega sitemap con @astrojs/sitemap, robots.txt que lo enlace y la página 404 con el mismo encabezado y pie. La página del aviso de privacidad se genera desde kit/contenido/aviso-de-privacidad.md, pero sin el recuadro que dice "Borrador".
```

Criterios:
- [ ] La prueba de resultados enriquecidos de Google valida el negocio sin errores.
- [ ] `/sitemap-index.xml` y `/robots.txt` existen.
- [ ] Al compartir el enlace por WhatsApp aparece la imagen `og-image.png`.

## Fase 5 · Analytics

```
Fase 5. Agrega Google Analytics 4 con la variable de entorno PUBLIC_GA_ID, cargado con async y solo si la variable existe. Envía eventos con gtag desde los atributos data-evento: whatsapp_click (parámetros ubicacion y servicio), tel_click, email_click y maps_click; y form_submit (parámetro tramite) solo cuando el envío fue exitoso.
```

Criterios:
- [ ] Los eventos aparecen en el DebugView de GA4.
- [ ] En GA4, marca whatsapp_click, tel_click y form_submit como eventos clave.

## Fase 6 · Revisión final y build

```
Fase 6. Revisa todo el sitio y corrige: Lighthouse en celular con 90 o más en Rendimiento, Accesibilidad, Prácticas recomendadas y SEO; contraste AA en todos los textos; navegación completa con teclado; con "reducir movimiento" activado no debe haber animaciones; sin errores en la consola; imágenes con width y height. Después corre npm run build y confirma que dist/ queda listo para subir como sitio estático.
```

## Lista de aceptación antes de enseñárselo al cliente

- [ ] Se ve igual a la referencia en celular (360 y 390 px), tableta y computadora.
- [ ] Los textos son exactamente los de `sitio.json`, sin pendientes salvo los que falten del cliente.
- [ ] Los enlaces de WhatsApp, llamada, correo y "Cómo llegar" funcionan en un celular real.
- [ ] El formulario llega al correo de la notaría y muestra éxito o error.
- [ ] Dirección, teléfono y horario idénticos a los del perfil de Google.
- [ ] Lighthouse en celular con 90 o más en las cuatro categorías.
- [ ] El aviso de privacidad está aprobado por escrito antes de publicar.

## Agregar la foto de la fachada después

1. Pide la foto optimizada (WebP de 1260 × 840 px, sin datos de ubicación) y súbela a `public/fotos/fachada.webp`.
2. En `kit/contenido/sitio.json`, llena `secciones.ubicacion.foto_fachada` igual que `notario.foto`: `{"archivo": "fotos/fachada.webp", "ancho": 1260, "alto": 840, "alt": "Fachada de la Notaría Pública No. 1 en Av. Benito Juárez 1601-C"}`.
3. Pega en Replit: `Muestra ubicacion.foto_fachada arriba del mapa en el componente Ubicacion, con el mismo estilo de la foto del notario (.foto). No cambies nada más.`
