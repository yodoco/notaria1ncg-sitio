# Publicación de notaria1ncg.com en Replit

Replit **solo publica** el sitio. El código se construye y se prueba fuera de Replit, y la carpeta `dist/` ya viene lista en este repositorio. En Replit no se escribe ni se edita código, y no se usa el Agent.

> **Antes de publicar:** el notario aprueba por escrito la versión final (textos y las 40 preguntas frecuentes) y se cubre el segundo pago, como dice el contrato.

## 1. Cuenta de Replit a nombre de la notaría

Según el contrato, el código, el dominio y las cuentas quedan a nombre del notario.

1. Crear la cuenta de Replit con un correo de la notaría (por ejemplo, recepcionista@notaria1ncg.com) y activar la verificación en dos pasos.
2. El plan gratuito incluye un despliegue estático. Si Replit pidiera un plan de pago para conectar el dominio, se decide con el notario antes de contratarlo.
3. El desarrollador no necesita la contraseña: si hace falta, la notaría lo invita como colaborador.

## 2. Importar el repositorio (una sola vez)

1. En Replit: **Create** → **Import from GitHub** → `yodoco/notaria1ncg-sitio`.
2. Replit lee el archivo `.replit` del repositorio: Node 22, vista previa con `node herramientas/vista-previa.mjs` y despliegue **Static** con la carpeta `dist`.
3. Botón **Run**: abre la vista previa. Debe verse el sitio completo.

> Si el repositorio de GitHub es privado, Replit pedirá conectar la cuenta de GitHub que tiene acceso.

## 3. Publicar

1. **Publish** (o **Deploy**) → tipo **Static**.
2. Carpeta pública: `dist`. Comando de construcción: **vacío** (la carpeta ya viene construida).
3. Publicar y revisar el sitio en la dirección temporal que da Replit (`….replit.app`): inicio, servicios, una página de trámite, contacto y aviso de privacidad, en celular y computadora.

## 4. Conectar el dominio en Squarespace

El dominio está registrado en Squarespace (antes Google Domains) y el correo es Google Workspace. **Solo se cambian los registros del sitio web; el correo no se toca.**

### En Replit
1. **Publishing → Domains → Connect your own domain** → `notaria1ncg.com`.
2. Copiar el registro **A** (una IP) y el registro **TXT** (`replit-verify=…`).
3. Repetir para `www.notaria1ncg.com`: Replit da otro registro A y **otro TXT**, ambos con nombre `www`.

### En Squarespace (Domains → notaria1ncg.com → DNS)
1. Borrar el grupo **Opciones predeterminadas de Squarespace** completo: los 4 registros A (198.185.159.144, 198.185.159.145, 198.49.23.144, 198.49.23.145), el CNAME `www` → `ext-sq.squarespace.com` y el registro HTTPS.
2. Agregar en **Registros personalizados**:

| Tipo | Nombre | Valor |
| --- | --- | --- |
| A | `@` | IP que dio Replit para notaria1ncg.com |
| TXT | `@` | `replit-verify=…` de notaria1ncg.com |
| A | `www` | IP que dio Replit para www |
| TXT | `www` | `replit-verify=…` de www |

3. **No tocar:** MX (`smtp.google.com`), TXT de SPF (`v=spf1 include:_spf.google.com ~all`), TXT `google._domainkey` (DKIM), el grupo `_domainconnect` ni los servidores de nombres (nameservers).
4. Los TXT `replit-verify` se quedan **para siempre**: Replit los usa para renovar el certificado SSL.
5. Solo debe quedar **un** registro A en `@`, el de Replit.

### Verificar
- En Replit, iniciar la verificación. La propagación puede tardar de minutos a 48 horas.
- Revisar `https://notaria1ncg.com` y `https://www.notaria1ncg.com` con candado.
- Enviar un correo de prueba a recepcionista@notaria1ncg.com para confirmar que el correo sigue funcionando.
- Recomendado aparte: activar la verificación en dos pasos de la cuenta de Squarespace y agregar un registro DMARC.

## 5. Actualizaciones

1. Los cambios se hacen y se prueban en GitHub (rama `main`), con la carpeta `dist/` ya construida.
2. En Replit: herramienta **Git** → **Pull** para traer la última versión.
3. **Publish** → **Republish**.

## 6. Después de publicar

1. **Formulario (Web3Forms, gratis hasta 250 mensajes al mes):** crear la clave en web3forms.com con recepcionista@notaria1ncg.com, pegarla en `config.formulario.access_key` de `src/datos/sitio.json`, construir y publicar. Mientras no haya clave, el formulario abre WhatsApp con el mensaje escrito.
2. **Google Analytics 4:** crear la propiedad a nombre de la notaría, pegar el ID (`G-…`) en `config.ga_id`, construir y publicar. Marcar como eventos clave: `whatsapp_click`, `tel_click`, `form_submit`. También se registran `email_click` y `maps_click`.
3. **Search Console:** propiedad de dominio `notaria1ncg.com` (se verifica con un TXT en Squarespace) y enviar `https://notaria1ncg.com/sitemap.xml`.
4. **Perfil de Google de la notaría:** sitio web `https://notaria1ncg.com/?utm_source=google&utm_medium=organic&utm_campaign=perfil`, agregar el teléfono fijo 636 688 1930 y revisar horario.
5. **Directorios:** pedir a Justia la corrección de los datos de la Notaría No. 1 de Nuevo Casas Grandes (aún muestra al titular anterior).
