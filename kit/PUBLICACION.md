# Publicación del sitio · notaria1ncg.com

Todo queda a nombre de la notaría. Usa el correo recepcionista@notaria1ncg.com para crear las cuentas y comparte las contraseñas solo con quien la notaría indique.

## 1. Antes de publicar (requisitos del contrato)

- [ ] Versión final aprobada por escrito (WhatsApp o correo).
- [ ] Pago final del 50% recibido.
- [ ] Aviso de privacidad aprobado por la notaría.
- [ ] Reseña del notario y textos de servicios validados por escrito.

## 2. Hosting: Netlify (plan gratuito)

1. Crea la cuenta de Netlify con el correo de la notaría e invítate como colaborador.
2. Sube la carpeta `dist/` que genera Replit (arrastrar y soltar), o conecta el repositorio si lo usas.
3. En variables de entorno agrega `PUBLIC_FORM_ENDPOINT` y `PUBLIC_GA_ID`, y vuelve a publicar.
4. En **Domain management**, agrega `notaria1ncg.com` y `www.notaria1ncg.com`. Elige `notaria1ncg.com` como dominio principal.

## 3. Dominio en Squarespace (solo registros A y CNAME)

En Squarespace › Dominios › notaria1ncg.com › DNS:

| Tipo | Host | Valor |
| --- | --- | --- |
| A | @ | 75.2.60.5 |
| CNAME | www | el subdominio que asigne Netlify (por ejemplo `nombre-del-sitio.netlify.app`) |

- Confirma en Netlify el valor del registro A antes de capturarlo; Netlify lo muestra en la pantalla del dominio.
- **No cambies los nameservers.**
- **No toques MX, SPF, DKIM ni DMARC.** Son los del correo de la notaría.
- Si ya existen registros A o CNAME de una página de Squarespace, reemplázalos solo a ellos.
- Toma captura de la tabla DNS antes y después del cambio.
- Al propagar, activa el certificado HTTPS en Netlify y verifica que http y www redirijan a https://notaria1ncg.com.

## 4. Formulario de contacto

- Crea la cuenta del servicio de formularios (Web3Forms o Formspree, plan gratuito) con recepcionista@notaria1ncg.com.
- Envía una prueba desde el sitio publicado y confirma que llega (revisa spam la primera vez).
- Avisa a recepción de qué remitente llegarán los mensajes.

## 5. Google Analytics 4

1. Crea la propiedad "Notaría Pública No. 1 · Sitio web" con zona horaria de Chihuahua y moneda MXN.
2. Copia el ID de medición (G-…) a `PUBLIC_GA_ID` en Netlify.
3. Marca como eventos clave: `whatsapp_click`, `tel_click` y `form_submit`.
4. Da acceso de administrador a la cuenta de la notaría.

## 6. Google Search Console

1. Agrega la propiedad de dominio `notaria1ncg.com`; la verificación es un registro TXT en Squarespace (no afecta el correo).
2. Envía `https://notaria1ncg.com/sitemap-index.xml`.
3. Solicita la indexación de la página de inicio.

## 7. Perfil de Google de la notaría

- Sitio web del perfil: `https://notaria1ncg.com/?utm_source=google&utm_medium=organic&utm_campaign=perfil_google`
- Agrega el teléfono fijo 636 688 1930 como número adicional; el principal sigue siendo 636 699 9500.
- Verifica que dirección y horario sean idénticos a los del sitio.
- Pide a 5 o 10 clientes recientes que dejen una reseña; el perfil todavía no tiene.
- Pide la corrección en directorios que aún muestran al notario anterior de la Notaría 1 con otra dirección y teléfono, como Justia (mexico.justia.com/estatales/chihuahua/notarias). Nombre, dirección y teléfono deben coincidir en todas partes.

## 8. Revisión después de publicar

- [ ] https://notaria1ncg.com carga con candado y sin errores.
- [ ] WhatsApp, llamada, correo y "Cómo llegar" funcionan desde un celular.
- [ ] El formulario llega a recepción.
- [ ] Los eventos aparecen en GA4 (Tiempo real).
- [ ] El correo de la notaría sigue funcionando: envía y recibe una prueba el mismo día del cambio de DNS.
- [ ] La vista previa del enlace en WhatsApp muestra la imagen y el título.
- [ ] Entrega a la notaría la lista de cuentas creadas y quién tiene acceso.
