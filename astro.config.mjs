import { defineConfig } from 'astro/config';

// Set SITE_URL when the domain is confirmed, e.g. https://healthcaredirect.co
export default defineConfig({
  site: process.env.SITE_URL || 'https://healthcaredirect.co',
  trailingSlash: 'always',
});
