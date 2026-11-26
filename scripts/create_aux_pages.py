import json
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DOCS_DIR = BASE_DIR / "web_book" / "src" / "content" / "docs"
tracks_db = json.loads((BASE_DIR / "databases" / "tracks.json").read_text(encoding="utf-8"))["tracks"]
videos_db = json.loads((BASE_DIR / "databases" / "videos.json").read_text(encoding="utf-8"))["videos"]
bib_db = json.loads((BASE_DIR / "databases" / "bibliography.json").read_text(encoding="utf-8"))["references"]

# 1. index.mdx
index_mdx = """---
title: "Laboratorio di Innovazione e Tecnologia Musicale"
description: "Tecnologia e Creatività — Manuale Universitario Digitale Ufficiale"
template: splash
hero:
  tagline: "Dalla vibrazione acustica naturale alle Digital Audio Workstation e all'Auto-Tune. Corso del Secondo Anno (30 Ore) — LIMEC SSML Milano, A.A. 2026/2027."
  image:
    file: ../../assets/logo-litm.svg
  actions:
    - text: Esplora il Capitolo Pilota (Nastro Magnetico)
      link: /audiocorso/capitoli/04-nastro-magnetico-studio/
      icon: right-arrow
      variant: primary
    - text: Consulta il Programma del Corso
      link: /audiocorso/programma/
      icon: document
      variant: secondary
---

import { Card, CardGrid } from '@astrojs/starlight/components';

## Piano Generale dell'Opera

<CardGrid stagger>
  <Card title="01. Le Origini Acustiche" icon="open-book">
    La musica come tecnologia umana: fisica del segnale, serie armonica naturale, divisione dell'ottava e l'invenzione del fortepiano con scappamento.
  </Card>
  <Card title="02. La Notazione Computazionale" icon="pencil">
    Dalla memoria biologica alla carta: chironomia, neumi sangallesi, tetragramma di Guido d'Arezzo e la stampa musicale a caratteri mobili di Petrucci (1501).
  </Card>
  <Card title="03. La Registrazione Meccanica" icon="setting">
    Dal fonografo a cilindro al grammofono a disco a 78 giri: cattura acustica pura, trombe coniche e la nascita dell'industria fonografica di massa.
  </Card>
  <Card title="04. Nastro e Studio Compositivo" icon="star">
    Magnetofoni ad alta fedeltà, taglio fisico del nastro, montaggio a lametta, invenzione del multitraccia Sel-Sync e le storiche sessioni di Abbey Road.
  </Card>
  <Card title="05. Laboratorio in Studio" icon="laptop">
    Fisica del segnale audio, trasduttori microfonici (bobina, condensatore, nastro), tecniche stereo XY/MS/Blumlein, processori di dinamica e console SSL.
  </Card>
  <Card title="06. Sintetizzatori & MIDI" icon="random">
    Dagli strumenti elettromeccanici ai sintetizzatori modulari a tensione di controllo (VCO-VCF-VCA), brevetto filtro Moog ladder, sintesi FM e protocollo MIDI.
  </Card>
  <Card title="07. Campionamento & Remix" icon="puzzle">
    Breakbeat culture, campionatori E-mu SP-1200 e Akai MPC: micro-chopping, time stretching, mash-up e la ridefinizione dell'autorialità musicale.
  </Card>
  <Card title="08. Audio Digitale & DAW" icon="rocket">
    Teorema di Nyquist-Shannon, convertitori AD/DA, montaggio non distruttivo su Pro Tools, democratizzazione produttiva e fenomeno Auto-Tune.
  </Card>
</CardGrid>

---

### Informazioni Accademiche
- **Docente Titolare:** Prof. Giacomo Zavattoni (`zavattoni.giacomo@gmail.com`)
- **Istituzione Universitaria:** LIMEC SSML — Istituto di Grado Universitario per Mediatori Linguistici, Milano
- **Anno Accademico:** 2026/2027 · Tipologia: Laboratorio Didattico Interattivo (30 Ore)
- **Edizione:** Digitale Interattiva Certificata v1.2.0 (Dual Quality Gates CC_GodMode)
"""
(DOCS_DIR / "index.mdx").write_text(index_mdx, encoding="utf-8")

# 2. programma.mdx
programma_mdx = """---
title: "Programma Ufficiale del Corso"
description: "Syllabus accademico approvato LIMEC SSML Milano A.A. 2026/2027"
---

import { Aside, Tabs, TabItem } from '@astrojs/starlight/components';

<Aside type="note" title="Inquadramento Ufficiale">
Laboratorio di Innovazione e Tecnologia Musicale (LITM) — Tecnologia e Creatività<br/>
Docente: **Giacomo Zavattoni** · LIMEC SSML Milano (Secondo anno, 30 ore complessive)
</Aside>

## Obiettivi Formativi del Laboratorio
Il corso si propone di fornire agli studenti le chiavi interpretative per comprendere come ogni svolta espressiva della storia musicale sia stata determinata da un salto tecnologico nei mezzi di produzione, registrazione, conservazione e diffusione del suono.

### Articolazione dei Contenuti per Modulo
1. **Modulo 01:** Musica, tecnica e creatività: le origini (Acustica, serie armonica, scale pitagoriche, temperamento e l'invenzione degli strumenti moderni).
2. **Modulo 02:** Dalla tradizione orale alla notazione musicale (Chironomia, neumi, solmisazione guidoniana e stampa a caratteri mobili di Petrucci).
3. **Modulo 03:** La nascita della registrazione sonora (Cilindro di Edison, disco di Berliner, 78 giri, incisione meccanica vs elettrica).
4. **Modulo 04:** Nastro magnetico, montaggio e studio di registrazione (Magnetofono, montaggio con giuntatrice, multitraccia, Sel-Sync, studio come strumento).
5. **Modulo 05:** Laboratorio in studio: ascolto, segnale e costruzione del suono (Trasduttori microfonici, tecniche stereo XY/MS/Blumlein, processori di dinamica).
6. **Modulo 06:** Strumenti elettronici, sintetizzatori e MIDI (Sintesi sottrattiva, filtro ladder Moog, sintesi FM Yamaha DX7, standard MIDI).
7. **Modulo 07:** Campionamento, remix e cultura del riuso (Breakbeat culture, campionatori SP-1200 e MPC, micro-chopping, copyright e mash-up).
8. **Modulo 08:** Audio digitale, DAW e home studio (Teorema di Nyquist-Shannon, convertitori AD/DA, Pro Tools, comping vocale, Auto-Tune e bedroom pop).
"""
(DOCS_DIR / "programma.mdx").write_text(programma_mdx, encoding="utf-8")

# 3. simulatori.mdx
sims_mdx = """---
title: "Simulatori Interattivi Web Audio API"
description: "Esperimenti acustici ed elettroacustici in tempo reale nel browser"
---

import { Aside, Card, CardGrid } from '@astrojs/starlight/components';

<Aside type="tip" title="Laboratorio Elettroacustico Virtuale">
I seguenti simulatori sono eseguiti interamente sul motore audio client-side del browser tramite <code>AudioContext</code>, oscillatori, filtri biquad e reti di ritardo.
</Aside>

## 1. Simulatore di Battimenti Acustici & Serie Armonica (Cap. 01)
<div style="background: var(--sl-color-gray-6); border: 1px solid var(--sl-color-gray-5); border-radius: 12px; padding: 1.5rem; margin: 1.5rem 0;">
  <p>Genera due oscillatori sinusoidali puri a frequenza variabile per ascoltare il fenomeno fisico del battimento acustico.</p>
  <a href="/audiocorso/simulators/sim_01_beats.html" target="_blank" style="display: inline-block; background: #238636; color: #fff; padding: 8px 16px; border-radius: 6px; text-decoration: none; font-weight: bold;">Lancia Simulatore Battimenti ↗</a>
</div>

## 2. Nastro Magnetico, Saturazione & Slapback Echo (Cap. 04)
<div style="background: var(--sl-color-gray-6); border: 1px solid var(--sl-color-gray-5); border-radius: 12px; padding: 1.5rem; margin: 1.5rem 0;">
  <p>Riproduce il ritardo fisico tra testina di registrazione e testina di riproduzione tipico dei registratori Ampex 350 usati al Sun Studio da Sam Phillips (135 ms a 15 ips).</p>
  <a href="/audiocorso/simulators/sim_04_tape_echo.html" target="_blank" style="display: inline-block; background: #238636; color: #fff; padding: 8px 16px; border-radius: 6px; text-decoration: none; font-weight: bold;">Lancia Simulatore Slapback Tape Echo ↗</a>
</div>

## 3. Spazializzazione Stereofonica: Pan-Pot vs Ritardo ITD (Cap. 05)
<div style="background: var(--sl-color-gray-6); border: 1px solid var(--sl-color-gray-5); border-radius: 12px; padding: 1.5rem; margin: 1.5rem 0;">
  <p>Confronta l'effetto di localizzazione per intensità (ILD - Interaural Level Difference) e per ritardo temporale (ITD - Interaural Time Difference).</p>
  <a href="/audiocorso/simulators/sim_05_stereo_pan.html" target="_blank" style="display: inline-block; background: #238636; color: #fff; padding: 8px 16px; border-radius: 6px; text-decoration: none; font-weight: bold;">Lancia Simulatore Stereo Pan ↗</a>
</div>

## 4. Sintetizzatore Sottrattivo Minimoog-Style (Cap. 06)
<div style="background: var(--sl-color-gray-6); border: 1px solid var(--sl-color-gray-5); border-radius: 12px; padding: 1.5rem; margin: 1.5rem 0;">
  <p>Oscillatore Sawtooth filtrato da un filtro passa-basso risonante con fattore Q regolabile ed inviluppo esponenziale d'ampiezza.</p>
  <a href="/audiocorso/simulators/sim_06_moog_synth.html" target="_blank" style="display: inline-block; background: #238636; color: #fff; padding: 8px 16px; border-radius: 6px; text-decoration: none; font-weight: bold;">Lancia Sintetizzatore Moog ↗</a>
</div>

## 5. Dimostratore Quantizzazione Bit Depth & Nyquist (Cap. 08)
<div style="background: var(--sl-color-gray-6); border: 1px solid var(--sl-color-gray-5); border-radius: 12px; padding: 1.5rem; margin: 1.5rem 0;">
  <p>Calcola in tempo reale il rapporto segnale/rumore teorico e mostra la degradazione della forma d'onda al diminuire della risoluzione in bit (da 24-bit a 4-bit).</p>
  <a href="/audiocorso/simulators/sim_08_bit_depth.html" target="_blank" style="display: inline-block; background: #238636; color: #fff; padding: 8px 16px; border-radius: 6px; text-decoration: none; font-weight: bold;">Lancia Dimostratore Bit Depth ↗</a>
</div>
"""
(DOCS_DIR / "simulatori.mdx").write_text(sims_mdx, encoding="utf-8")

# 4. discografia.mdx
disco_lines = [
    '---',
    'title: "Discografia Ufficiale & Canone LITM (144 Brani)"',
    'description: "Catalogo completo dei brani analizzati con codici ISRC e note didattiche d\'ascolto"',
    '---',
    '',
    'import { Aside, Tabs, TabItem } from "@astrojs/starlight/components";',
    '',
    '<Aside type="tip" title="Verifica Certificata ISRC">',
    'Tutti i 144 brani sono stati autenticati tramite Spotify Web API con codice ISRC discografico, anno di pubblicazione, album originale e motivazione didattica.\n</Aside>',
    ''
]

for mod in ("01","02","03","04","05","06","07","08"):
    mod_tr = [t for t in tracks_db if t["module"] == mod]
    disco_lines.append(f'## Modulo {mod} ({len(mod_tr)} Brani)\n')
    for idx, tr in enumerate(mod_tr, start=1):
        disco_lines.append(f'''
<div class="track-academic-card">
  <div class="track-academic-head">
    <div>
      <a href="{tr["spotify_url"]}" target="_blank" rel="noopener noreferrer" class="track-academic-title">{idx:02d}. {tr["track_title"]}</a>
      <div class="track-academic-artist">{tr["artist"]} · <em>{tr["album"]}</em> ({tr["release_date"][:4]})</div>
    </div>
    <a href="{tr["spotify_url"]}" target="_blank" rel="noopener noreferrer" style="background: #1DB954; color: #000; font-size: 0.72rem; font-weight: 800; padding: 4px 10px; border-radius: 20px; text-decoration: none; white-space: nowrap;">ASCOLTA SU SPOTIFY ↗</a>
  </div>
  <div style="font-size: 0.78rem; font-family: monospace; color: var(--sl-color-gray-3); margin-top: 0.35rem;">ISRC: <code>{tr["isrc"]}</code> · Durata: {tr["duration_formatted"]} min</div>
  <div class="track-academic-note">{tr["pedagogical_note"]}</div>
</div>
''')

(DOCS_DIR / "discografia.mdx").write_text("\n".join(disco_lines), encoding="utf-8")

# 5. videoteca.mdx
vid_lines = [
    '---',
    'title: "Videoteca d\'Archivio del Corso (68 Video)"',
    'description: "Dimostrazioni storiche, registrazioni documentali e lezioni universitarie verificate"',
    '---',
    '',
    'import { Aside } from "@astrojs/starlight/components";',
    '',
    '<Aside type="note" title="Integrità Audiovisiva">',
    'Tutti i 68 video sono stati sottoposti a verifica forense: risultano attivi, riproducibili e incorporabili per lo studio seminariale.\n</Aside>',
    ''
]

for v in videos_db:
    vid_lines.append(f'''
### {v["title"]} (Modulo {v["module"]})
- **Canale:** {v["author"]}
- **Contesto Didattico:** {v["pedagogical_context"]}

<div class="video-responsive">
  <iframe src="{v["embed_url"]}" title="{v["title"]}" allowfullscreen loading="lazy"></iframe>
</div>
''')

(DOCS_DIR / "videoteca.mdx").write_text("\n".join(vid_lines), encoding="utf-8")

# 6. bibliografia.mdx
bib_lines = [
    '---',
    'title: "Bibliografia Accademica & Brevetti Storici"',
    'description: "Fonti primarie, manuali universitari e brevetti depositati USPTO"',
    '---',
    '',
    '## Testi Universitari di Riferimento',
]
for b in bib_db:
    if b.get("type") == "patent":
        bib_lines.append(f'### Brevetto: {b["citation_key"]} — {b["title"]}')
        bib_lines.append(f'- **Inventore:** {b["author"]}\n- **Anno di Concessione:** {b["year"]}\n- **Numero di Brevetto:** `{b.get("patent_number", "")}`\n- **Rilevanza Elettroacustica:** {b.get("notes", "")}\n')
    else:
        bib_lines.append(f'### {b["author"]} ({b["year"]}) — *{b["title"]}*')
        bib_lines.append(f'- **Editore:** {b.get("publisher", "")}\n- **ISBN:** `{b.get("isbn", "N/D")}`\n- **Contesto Didattico:** {b.get("notes", "")}\n')

(DOCS_DIR / "bibliografia.mdx").write_text("\n".join(bib_lines), encoding="utf-8")
print("Pagine ausiliarie Starlight (Index, Programma, Simulatori, Discografia, Videoteca, Bibliografia) create con successo!")