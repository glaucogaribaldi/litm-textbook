import fs from 'node:fs';
import { StitchToolClient } from '@google/stitch-sdk';

const p = ['/home/pianodivino', '.openclaw', 'credentials', 'stitch-api.key'].join('/');
const client = new StitchToolClient({ apiKey: fs.readFileSync(p, 'utf8').trim() });
const projectId = '1080704410587946573';
const homeScreenId = 'ad3f74afd4d343b8b6e526cab5331bbf';

const prompt = `Propose 4 distinct, world-class Home Page design archetypes for an interactive university music technology textbook ('LITM — Laboratorio di Innovazione e Tecnologia Musicale: Tecnologia e Creatività', Prof. Giacomo Zavattoni, LIMEC SSML Milano, A.A. 2026/2027), while keeping 100% of the functional entry points intact (8 chronological Chapters 01–08, Official Exam Simulator with 16 randomized questions out of 120 and 25:00 timer, 8 Official Spotify Playlists with 144 ISRC tracks, 8 Web Audio API DSP Simulators, 68 archival videos, and 32 academic bibliography & patent sources):
1) Variant 1 — Ableton Learning Music & Synths Studio Matrix (Dark tactile DAW console #0D1117, interactive 2x4 module pads with live waveform previews, transport bar, and studio rack quick-launchers for Spotify, DSP Simulators, and the 25-min Exam);
2) Variant 2 — MIT Press & Pudding.cool Warm Academic Monograph (High-contrast ivory/parchment #FBF9F5 & ink #14171F editorial layout, Newsreader literary serif typography, chronological timeline of the 8 chapters with archival patent stamps and clean academic cards for Spotify, DSP labs, and Exam);
3) Variant 3 — Teenage Engineering / Bauhaus Modular Grid (Ultra-crisp Swiss architectural grid, tabular monospace numerals, high-contrast industrial accents in signal orange #FF5500, cyan #00D2FF, and Spotify green #1DB954, modular hardware tiles for the 8 chapters and interactive test bench);
4) Variant 4 — Apple Music Classical / Conservatory Listening Room (Deep nocturnal conservatory palette with warm gold #E2B341 & royal blue #388BFD accents, split hero featuring the integrated Spotify Master Course Console alongside the 8 chronological chapters and prominent Exam Simulator banner).`;

console.log('Calling generate_variants for 4 Home Page variants on project', projectId);
const res = await client.callTool('generate_variants', {
  projectId,
  selectedScreenIds: [homeScreenId],
  prompt,
  deviceType: 'DESKTOP',
  variantOptions: {
    variantCount: 4,
    creativeRange: 'REIMAGINE',
    aspects: ['LAYOUT', 'COLOR_SCHEME', 'TEXT_FONT']
  }
});

console.log('GENERATE_VARIANTS_RESULT:', JSON.stringify(res, null, 2).slice(0, 3000));
const afterList = await client.callTool('list_screens', { projectId });
fs.writeFileSync('/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK/sources/stitch_1080704410587946573/screens_after_variants.json', JSON.stringify(afterList, null, 2));
console.log('TOTAL SCREENS NOW:', (afterList.screens || []).length);
for (const s of (afterList.screens || [])) {
  console.log(' -', s.name, '|', s.title);
}