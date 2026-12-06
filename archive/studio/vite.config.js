import { defineConfig } from 'vite';
import { resolve } from 'node:path';

export default defineConfig({
  base: './',
  build: {
    outDir: 'dist',
    emptyOutDir: true,
    assetsDir: 'studio-assets',
    rollupOptions: {
      input: { studio: resolve(process.cwd(), 'studio.html'), studioEn: resolve(process.cwd(), 'studio-en.html') },
    },
  },
});