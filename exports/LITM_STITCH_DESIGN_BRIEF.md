# LITM — Corso Universitario Moderno Musicale Interattivo (Brief & Specifiche per Google Stitch / Figma)

## 1. Identità del Progetto e Obiettivo di Design
- **Titolo Ufficiale:** *Laboratorio di Innovazione e Tecnologia Musicale (LITM) — Tecnologia e Creatività*
- **Istituzione & Docente:** LIMEC SSML Milano (A.A. 2026/2027, 2° Anno, 30 ore) · Docente: **Prof. Giacomo Zavattoni**
- **URL Produzione Attuale:** `https://pianodivino.com/audiocorso/` (Astro Starlight Static Web Book + Web Audio API + Spotify OAuth + Pagefind Search)
- **Direzione Estetica ("Corso Universitario Moderno Musicale Interattivo"):**
  - Unire l'**autorevolezza editoriale di un manuale universitario d'eccellenza** (tipografia ad alta leggibilità, gerarchia accademica chiara, note storiche, brevetti e bibliografia strutturata) con l'**estetica tattile e immersiva di uno studio di registrazione / DAW contemporanea** (*Dark Studio Console*, accenti blu/ciano oscilloscopio, verde Spotify, oro valvolare per i brevetti e verde smeraldo per il simulatore d'esame).
  - **Lettura a tutta pagina (Full-Width Reading Layout):** nessuna barra laterale ingombrante che schiaccia il testo; colonna di lettura centrale ampia e respirante (`760px–960px`, `18.5px` Georgia/Inter, interlinea `1.75`), con il sommario e l'indice generale del volume collocati in fondo al capitolo come un'elegante appendice bibliografica a due colonne.

---

## 2. Prompt Pronto da Incollare su Google Stitch (`https://stitch.google.com/`)

> **COPIA E INCOLLA QUESTO PROMPT IN GOOGLE STITCH INSIEME AL FILE `LITM_Corso_Universitario_Musicale_Interattivo.fig`:**
>
> "Redesign and refine this interactive university music technology textbook (*LITM — Laboratorio di Innovazione e Tecnologia Musicale: Tecnologia e Creatività*, Prof. Giacomo Zavattoni, LIMEC SSML Milano).
> The visual language must feel like a **modern interactive university music course** that blends **high-end academic publishing** (MIT Press / Cambridge University Press clarity) with a **modern dark-mode audio engineering studio & DAW interface** (Ableton / Teenage Engineering / Apple Logic Pro precision).
>
> **Core Design System & Tokens:**
> - **Backgrounds:** Studio Obsidian `#0D1117` (main canvas), Console Surface `#161B22` (cards & modules), Elevated Control `#1F2633` (interactive inputs & options), Editorial Hero Banner `linear-gradient(135deg, #141D2B 0%, #0D121C 100%)`.
> - **Accents:** Electric Studio Blue `#388BFD` (primary interactive & active borders), Cyan Waveform `#79C0FF` (eyebrows, audio nodes, technical diagrams), Spotify Official Green `#1DB954` (playlist console), Exam Emerald `#2EA043` (25-minute countdown timer & correct answers), Warm Tube Gold `#E2B341` (historical patents & bibliography).
> - **Typography:** Clean geometric sans-serif (`Inter` / `Plus Jakarta Sans`, 700–800 weight) for headings, UI controls, badges, and technical specs; refined editorial serif (`Georgia` / `Newsreader`, `18.5px`, line-height `1.75`) for long-form historical narrative and italic chapter leads.
>
> **Key Interactive Modules to Harmonize Across All Screens:**
> 1. **Home Splash & 8 Course Modules Grid:** Hero banner with dual CTAs (*'Inizia dal Capitolo 01'* + *'Simulazione d'Esame 16 Domande · 25 min'*), a 2x4 grid of the 8 chronological chapters (from Paleolithic bone flutes and Guido d'Arezzo to Abbey Road 4-track tape, Moog/DX7 synths, SP-1200/MPC sampling, and modern DAWs/Auto-Tune), plus a full-width green highlight card for the Exam Simulator and quick-access cards for the 8 Spotify Playlists, 8 Web Audio Simulators, 68 archival videos, and 32 academic sources.
> 2. **8-Section Chapter Template (Full-Width Centered Column, No Sidebars):**
>    - Horizontal **Chapter Editorial Banner** at the top (Eyebrow badge `CAPITOLO XX · LABORATORIO LITM`, large H1 title, italic lead summary).
>    - **Section 1 (*Il Problema Creativo*)** & **Section 2 (*La Storia e i Protagonisti*)** with framed historical figures (`figure.litm-figure`, max-height `400px`, rounded corners, subtle caption).
>    - **Section 3 (*Principi e Strumenti*)**: 2 widescreen vector SVG technical diagrams (`viewBox 1040x480`) + 3 structured machine specification cards (`.litm-tech-spec` with *Architettura* & *Impatto musicale*).
>    - **Section 4 (*Casi Studio: Dalla Tecnica allo Stile*)**: 16:9 YouTube nocookie embeds + custom HTML5 WAV lab audio players.
>    - **Section 5 (*Guida all'Ascolto*)**: 3 milestone tracks analyzed with exact timestamps (`0:00`, `1:15`, etc.).
>    - **Section 6 (*La Playlist del Capitolo*)**: Dark `#121212` Spotify Master Console header with green badge (`18 BRANI CERTIFICATI ISRC`), curator metadata, *'APRI IN SPOTIFY ↗'* pill button, and locked `352px`-tall embedded Spotify playlist player.
>    - **Section 7 (*Laboratorio Interattivo*)**: Embedded live Web Audio API DSP simulator (`sim_01`..`sim_08`) with real-time waveform canvas, tactile rotary/slider controls, and a 3-step *Percorso di Sperimentazione*.
>    - **Section 8 (*Sintesi e Glossario*)**: 5 key takeaways box (`.litm-summary-box`) + 6-term essential glossary, followed by a **2-column Bibliography-style Bottom Navigation Footer** (*Sommario del Capitolo* + *Indice del Volume & Risorse*).
> 3. **Official Exam Simulator (`/audiocorso/test-esame/`):** Interactive testing bench with mode selector (*Esame Ufficiale 16 Domande: 2 per Capitolo* vs *Allenamento per singolo Capitolo 15 Domande*), live **25:00 countdown timer pill** (green → amber at 5:00 → red at 3:00 with auto-submit), question cards with 5 options (**A, B, C, D randomized + E fixed 'Nessuna delle risposte precedenti'**), instant grading on a **0–100 scale** (`6.25` pts/question, passing threshold `60/100`), and expandable pedagogical explanations."

---

## 3. Contenuto dei 4 Artboard nel File `.fig` (`LITM_Corso_Universitario_Musicale_Interattivo.fig`)
Il file `.fig` (formato binario nativo Figma `fig-kiwi` v101 + `meta.json` + `thumbnail.png`, 146 nodi vettoriali editabili) contiene sulla canvas principale **4 Artboard completi (`1440px` desktop)**:
1. `00_Design_System_&_Stitch_Architecture_Brief` (`1440 × 1200`): Palette colori, token tipografici e architettura dei 3 pilastri (Capitoli, Simulatori DSP, Simulatore d'Esame).
2. `01_Home_Splash_&_8_Course_Modules_Grid` (`1440 × 2100`): Navbar con ricerca Pagefind, Hero Splash con doppio pulsante CTA, griglia 2×4 degli 8 capitoli, card in evidenza per la Simulazione d'Esame e card per Playlist Spotify, Simulatori e Bibliografia.
3. `02_Interactive_Chapter_Layout_Template` (`1440 × 2400`): Template completo di un capitolo a tutta larghezza (Banner Editoriale d'apertura, Diagramma Tecnico SVG a 3 testine, Console Master Spotify da `352px`, Simulatore Web Audio API con oscilloscopio e controlli, e Footer di navigazione a due colonne in stile bibliografia).
4. `03_Official_Exam_Simulator_&_Academic_Bibliography` (`1440 × 1800`): Interfaccia del Simulatore d'Esame (barra superiore, timer `25:00`, scheda domanda a 5 opzioni A–E con risposta corretta evidenziata, pannello risultato `87.5 / 100`) e anteprima delle schede della Bibliografia Generale (32 fonti e brevetti storici).
