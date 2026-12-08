import fs from 'node:fs';
import { StitchToolClient } from '@google/stitch-sdk';

const p = ['/home/pianodivino', '.openclaw', 'credentials', 'stitch-api.key'].join('/');
const client = new StitchToolClient({ apiKey: fs.readFileSync(p, 'utf8').trim() });
const projectId = '1080704410587946573';

const variants = [
  {
    label: 'Variante 1 — Ableton Learning Music & Tactile DAW Matrix',
    prompt: `Design ONLY the Home Page titled 'HOME VARIANTE 1 — Ableton & Tactile DAW Matrix' for the interactive university music technology textbook 'LITM — Laboratorio di Innovazione e Tecnologia Musicale: Tecnologia e Creatività' (Prof. Giacomo Zavattoni, LIMEC SSML Milano, A.A. 2026/2027). Style inspired by Ableton Learning Music & Learning Synths: dark tactile studio matrix (#0B0E14 canvas, #151A24 module pads, electric cyan #00E5FF, studio blue #388BFD, Spotify green #1DB954). Include: (1) Top studio transport navbar with course title, search, and 'Inizia Esame (25:00)' button; (2) Split Hero with interactive waveform visualizer + dual CTAs ('Inizia dal Capitolo 01' and 'Simulazione d'Esame 16 Domande · 25 min'); (3) 2x4 interactive MPC/Ableton-style module matrix for the 8 Chapters (01 Origini e Acustica, 02 Notazione e Stampa, 03 Registrazione Acustica ed Elettrica, 04 Nastro Magnetico e Abbey Road, 05 Signal Flow e Mix, 06 Sintetizzatori e MIDI, 07 Campionamento e Riuso, 08 Audio Digitale, DAW e Auto-Tune), each card showing a mini DSP badge and Spotify playlist tag; (4) Full-width Exam Simulator launch console (120 questions pool, 16 randomized, 25:00 countdown timer, 0-100 score); (5) 3 Studio Rack cards for the 8 Official Spotify Playlists (144 ISRC tracks), 8 Web Audio API Simulators, and 32 Academic Bibliography & Patent sources.`
  },
  {
    label: 'Variante 2 — MIT Press & Pudding.cool Editorial Monograph',
    prompt: `Design ONLY the Home Page titled 'HOME VARIANTE 2 — MIT Press & Pudding Editorial Monograph' for the interactive university music technology textbook 'LITM — Laboratorio di Innovazione e Tecnologia Musicale: Tecnologia e Creatività' (Prof. Giacomo Zavattoni, LIMEC SSML Milano, A.A. 2026/2027). Style inspired by MIT Press Direct, Distill.pub, and The Pudding: high-contrast warm academic paper (#F9F6F0 background, #FFFFFF cards, deep ink #12151C typography, royal academic blue #0052CC, archival patent gold #C88A12, Spotify green #1DB954), using refined literary serif headings (Newsreader / Playfair Display) paired with crisp technical sans-serif (Inter). Include: (1) Academic monograph masthead with LIMEC SSML Milano crest and navigation; (2) Editorial essay-style Hero banner with dual CTAs ('Inizia dal Capitolo 01' and 'Simulazione d'Esame 16 Domande · 25 min'); (3) Chronological 8-Chapter Syllabus Index (01 to 08) formatted like an interactive museum & university press catalog with historical dates (40.000 a.C. to 2026), patent badges, and direct chapter links; (4) Prominent Academic Assessment Box for the 120-Question Official Exam Simulator (16 questions, 25:00 timer, 0-100 grading); (5) Resource index for the 8 Spotify Course Playlists (144 ISRC tracks), 8 Web Audio API DSP Simulators, 68 Archival Videos, and 32 Bibliography & Patent sources.`
  },
  {
    label: 'Variante 3 — Teenage Engineering & Bauhaus Modular Grid',
    prompt: `Design ONLY the Home Page titled 'HOME VARIANTE 3 — Teenage Engineering & Bauhaus Grid' for the interactive university music technology textbook 'LITM — Laboratorio di Innovazione e Tecnologia Musicale: Tecnologia e Creatività' (Prof. Giacomo Zavattoni, LIMEC SSML Milano, A.A. 2026/2027). Style inspired by Teenage Engineering, Braun/Dieter Rams, and Swiss Bauhaus technical manuals: ultra-crisp 1px architectural grid (#141619 carbon background, #1E2126 machined aluminum panels, signal orange #FF5500 primary accent, technical cyan #00D2FF, Spotify green #1DB954, emerald #2EA043), using geometric grotesk (Plus Jakarta Sans) and tabular monospace labels (JetBrains Mono). Include: (1) Precision hardware-style top bar with specification readout and quick links; (2) Technical blueprint Hero banner with dual CTAs ('01 // INIZIA CAPITOLO 01' and 'EXAM // SIMULAZIONE 16 QUESITI · 25:00'); (3) 8-Module Hardware Specification Grid (MOD 01 to MOD 08) with tabular index numbers, acoustic/electronic schematic tags, and direct launch triggers; (4) Dedicated Exam Test-Bench Module (120 questions database, 16 drawn, 25-min timer, 0-100 scale); (5) Modular dock for the 8 Official Spotify Playlists (144 ISRC tracks), 8 Web Audio API DSP Simulators, and 32 Bibliography & Patent records.`
  },
  {
    label: 'Variante 4 — Apple Music Classical & Conservatory Listening Room',
    prompt: `Design ONLY the Home Page titled 'HOME VARIANTE 4 — Conservatory & Spotify Listening Room' for the interactive university music technology textbook 'LITM — Laboratorio di Innovazione e Tecnologia Musicale: Tecnologia e Creatività' (Prof. Giacomo Zavattoni, LIMEC SSML Milano, A.A. 2026/2027). Style inspired by Apple Music Classical and MasterClass: deep nocturnal acoustic hall aesthetic (#0A0C12 velvet dark background, #131824 elevated glass panels, warm brass/gold #E2B341, electric sapphire #388BFD, Spotify Official Green #1DB954). Include: (1) Conservatory header with navigation; (2) Immersive Split Hero featuring the course introduction and dual CTAs on the left, and a live preview of the Official Course Spotify Master Console & Web Audio Oscilloscope on the right; (3) Curated 2x4 Exhibition Gallery of the 8 Chapters (01 Origini to 08 Audio Digitale & Auto-Tune) showing chapter cover art, listening duration, and interactive simulator badge; (4) Official Exam Simulator Banner (16 randomized questions from 120, 25:00 countdown timer, 0-100 score); (5) Quick access cards to the 8 Spotify Playlists (144 ISRC tracks), 8 Web Audio API Simulators, 68 Archival Videos, and 32 Academic Bibliography & Patent sources.`
  }
];

for (let i = 0; i < variants.length; i++) {
  const v = variants[i];
  console.log(`[${i+1}/4] Generating on Stitch:`, v.label);
  const t0 = Date.now();
  try {
    const res = await client.callTool('generate_screen_from_text', {
      projectId,
      prompt: v.prompt,
      deviceType: 'DESKTOP',
      modelId: 'GEMINI_3_8_FLASH'
    });
    console.log(`  -> Completed [${i+1}/4] in ${((Date.now()-t0)/1000).toFixed(1)}s`);
  } catch (err) {
    console.error(`  -> Error on [${i+1}/4]:`, err.message || err);
  }
}

const finalScreens = await client.callTool('list_screens', { projectId });
fs.writeFileSync('/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK/sources/stitch_1080704410587946573/screens_with_4_home_variants.json', JSON.stringify(finalScreens, null, 2));
console.log('FINAL SCREENS COUNT:', (finalScreens.screens || []).length);
for (const s of (finalScreens.screens || [])) {
  console.log(' *', s.name, '|', s.title);
}