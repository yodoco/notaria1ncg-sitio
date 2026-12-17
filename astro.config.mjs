// Sitio estático: `npm run build` genera la carpeta dist/, que Replit publica tal cual.
import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://notaria1ncg.com',
  trailingSlash: 'always',
  build: { format: 'directory', inlineStylesheets: 'always' },
  devToolbar: { enabled: false },
});
