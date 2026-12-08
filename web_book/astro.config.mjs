import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://www.pianodivino.com',
  base: '/audiocorso',
  integrations: [
    starlight({
      title: 'LITM — Tecnologia e Creatività',
      locales: {
        root: {
          label: 'Italiano',
          lang: 'it',
        },
      },
      description: 'Manuale universitario digitale del Laboratorio di Innovazione e Tecnologia Musicale (Prof. Giacomo Zavattoni · LIMEC SSML Milano)',
      logo: {
        dark: './src/assets/logo-litm.svg',
        light: './src/assets/logo-litm.svg',
        replacesTitle: false,
      },
      head: [
        {
          tag: 'meta',
          attrs: { property: 'og:type', content: 'website' },
        },
        {
          tag: 'meta',
          attrs: { property: 'og:site_name', content: 'LITM — Tecnologia e Creatività (LIMEC SSML Milano)' },
        },
        {
          tag: 'meta',
          attrs: { property: 'og:image', content: 'https://www.pianodivino.com/audiocorso/og-cover.png' },
        },
        {
          tag: 'meta',
          attrs: { property: 'og:image:width', content: '1200' },
        },
        {
          tag: 'meta',
          attrs: { property: 'og:image:height', content: '630' },
        },
        {
          tag: 'meta',
          attrs: { name: 'twitter:card', content: 'summary_large_image' },
        },
        {
          tag: 'meta',
          attrs: { name: 'twitter:image', content: 'https://www.pianodivino.com/audiocorso/og-cover.png' },
        },
        {
          tag: 'link',
          attrs: { rel: 'preconnect', href: 'https://fonts.googleapis.com' },
        },
        {
          tag: 'link',
          attrs: { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' },
        },
        {
          tag: 'link',
          attrs: {
            rel: 'stylesheet',
            href: 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap',
          },
        },
        {
          tag: 'link',
          attrs: {
            rel: 'stylesheet',
            href: 'https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap',
          },
        },
      ],
      components: {
        Header: './src/components/Header.astro',
        Footer: './src/components/Footer.astro',
        PageTitle: './src/components/PageTitle.astro',
        ThemeProvider: './src/components/ThemeProvider.astro',
      },
      sidebar: [
        {
          label: 'Manuale Universitario',
          items: [
            { label: "Introduzione & Piano dell'Opera", slug: 'index' },
            { label: 'Programma Ufficiale LIMEC 2026/2027', slug: 'programma' },
          ],
        },
        {
          label: 'I Capitoli del Corso',
          items: [
            { autogenerate: { directory: 'capitoli' } },
          ],
        },
        {
          label: 'Laboratori & Risorse',
          items: [
            { label: 'Simulatori Web Audio API', slug: 'simulatori' },
            { label: 'Discografia Ufficiale & ISRC (144 Brani)', slug: 'discografia' },
            { label: "Videoteca d'Archivio", slug: 'videoteca' },
            { label: 'Bibliografia & Brevetti Storici', slug: 'bibliografia' },
            { label: 'Simulazione Esame (120 Quesiti)', slug: 'test-esame' },
          ],
        },
      ],
      customCss: [
        './src/styles/custom.css',
      ],
    }),
  ],
});
