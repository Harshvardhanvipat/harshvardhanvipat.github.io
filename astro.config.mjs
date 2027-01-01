// @ts-check
import { defineConfig } from 'astro/config';

// The site URL lives here and only here (ADR 0003). Moving to a custom domain later
// means changing this one value.
export default defineConfig({
  site: 'https://harshvardhanvipat.github.io',
  trailingSlash: 'ignore',
  build: {
    format: 'directory',
  },
});
