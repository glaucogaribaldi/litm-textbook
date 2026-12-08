import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://pianodivino.com',
  base: '/audiocorso',
  integrations: [
    starlight({
      title: 'LITM — Tecnologia e Creatività',
      description: 'Manuale universitario digitale del Laboratorio di Innovazione e Tecnologia Musicale (Prof. Giacomo Zavattoni · LIMEC SSML Milano)',
      logo: {
        dark: './src/assets/logo-litm.svg',
        light: './src/assets/logo-litm.svg',
        replacesTitle: false,
      },
      social: [
        { icon: 'github', label: 'GitHub', href: 'https://github.com/glaucogaribaldi/litm-textbook' },
      ],
      sidebar: [
        {
          label: 'Manuale Universitario',
          items: [
            { label: 'Introduzione & Piano dell\'Opera', slug: 'index' },
            { label: 'Programma Ufficiale LIMEC 2026/2027', slug: 'programma' },
          ],
        },
        {
          label: 'I Capitoli del Corso',
          items: [
            { autogenerate: { directory: 'capitoli' } }
          ],
        },
        {
          label: 'Laboratori & Risorse',
          items: [
            { label: 'Simulatori Web Audio API', slug: 'simulatori' },
            { label: 'Discografia Ufficiale & ISRC (144 Brani)', slug: 'discografia' },
            { label: 'Videoteca d\'Archivio', slug: 'videoteca' },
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
