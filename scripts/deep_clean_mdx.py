import re
from pathlib import Path

DOCS_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")
CHAPTERS_ROOT = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\chapters")

# 1. Riscriviamo programma.mdx, index.mdx, videoteca.mdx e bibliografia.mdx con HTML/MDX 100% pulito
prog_mdx = """---
title: "Programma Ufficiale del Corso (A.A. 2026/2027)"
description: "Syllabus accademico approvato LIMEC SSML Milano — Laboratorio di Innovazione e Tecnologia Musicale"
---

<div class="litm-callout litm-callout-tip"><strong>Inquadramento Ufficiale:</strong> Laboratorio di Innovazione e Tecnologia Musicale (LITM) — Tecnologia e Creatività. Docente: <strong>Prof. Giacomo Zavattoni</strong> · LIMEC SSML Milano (Secondo anno, 30 ore complessive).</div>

## Obiettivi Formativi e Metodo Epistemologico
Il corso fornisce agli studenti gli strumenti teorici, storici, elettroacustici e critici per comprendere come ogni svolta espressiva della storia musicale sia stata innescata da una trasformazione materiale nelle tecnologie di generazione, notazione, registrazione, manipolazione e distribuzione del suono. Ogni modulo segue la catena causale: **Esigenza Creativa → Limite Tecnico → Invenzione/Brevetto → Principio Fisico-Operativo → Nuove Frontiere Espressive**.

## Struttura degli 8 Moduli Ufficiali
1. **[Modulo 01 — Musica, tecnica e creatività: le origini](/audiocorso/capitoli/01-musica-tecnica-origini/):** Archeoacustica paleolitica, serie armonica naturale, monocordo pitagorico, temperamento equabile, organologia, liuteria cremonese e invenzione del fortepiano di Bartolomeo Cristofori.
2. **[Modulo 02 — Dalla tradizione orale alla notazione musicale](/audiocorso/capitoli/02-tradizione-orale-notazione/):** Memoria biologica, chironomia, neumi sangallesi e beneventani, tetragramma, solmisazione e Mano Guidoniana di Guido d'Arezzo, notazione mensurale e stampa a caratteri mobili di Ottaviano Petrucci (1501).
3. **[Modulo 03 — La nascita della registrazione sonora](/audiocorso/capitoli/03-nascita-registrazione-sonora/):** Condizione acusmatica, Phonautographe di Scott de Martinville (1857), Fonografo a cilindro di Edison (1877), Grammofono a disco di Berliner (1887), Enrico Caruso a Milano (1902), *Phonograph Effect* e rivoluzione elettrica Western Electric (1925).
4. **[Modulo 04 — Nastro magnetico, montaggio e studio di registrazione](/audiocorso/capitoli/04-nastro-magnetico-studio/):** Magnetofono AEG, polarizzazione AC Bias, Ampex 200A, *Musique Concrète* di Schaeffer, Studio di Fonologia RAI, *Slapback Echo* al Sun Studio, *Sel-Sync* multitraccia di Les Paul, *Wall of Sound* di Phil Spector e le rivoluzioni dei Beatles ad Abbey Road (*Tomorrow Never Knows*, *Rain*, *Strawberry Fields Forever*).
5. **[Modulo 05 — Laboratorio in studio: ascolto, segnale e costruzione del suono](/audiocorso/capitoli/05-laboratorio-studio-segnale/):** Protocollo di ascolto critico A/B a LUFS pareggiati, somma mono, stereofonia e Dolby Atmos 7.1.4 / Binaurale, trasduttori microfonici (dinamici, a nastro, a condensatore), *Gain Staging*, EQ parametrico, compressori (VCA, FET, Opto, Vari-Mu) e *mini-mix* pratico.
6. **[Modulo 06 — Strumenti elettronici, sintetizzatori e MIDI](/audiocorso/capitoli/06-strumenti-elettronici-synth-midi/):** Dal Theremin, Ondes Martenot, Hammond e Mellotron al dualismo East Coast (Robert Moog, sintesi sottrattiva e filtro Ladder 24 dB/oct) vs West Coast (Don Buchla), polifonici analogici, Sintesi FM (John Chowning / Yamaha DX7) e protocollo universale MIDI 1.0 (1983).
7. **[Modulo 07 — Campionamento, remix e cultura del riuso](/audiocorso/capitoli/07-campionamento-remix-riuso/):** Dub giamaicano, Bronx 1973 (DJ Kool Herc e *Merry-Go-Round*, Grandmaster Flash), Fairlight CMI, campionatori a 12-bit E-mu SP-1200 e Akai MPC60/MPC3000 di Roger Linn, *layering* (Public Enemy), *micro-chopping* (DJ Premier, J Dilla), *mash-up* e diritto d'autore (*Pelham*).
8. **[Modulo 08 — Audio digitale, DAW e home studio](/audiocorso/capitoli/08-audio-digitale-daw/):** Teorema di Nyquist-Shannon (44,1 kHz), quantizzazione Bit Depth (16 vs 24 bit) e Dithering, latenza di buffer, evoluzione delle DAW (Cubase, Pro Tools, VST, Ableton Live), Vocal Comping, Auto-Tune (brevetto Hildebrand 1997, Cher, T-Pain), Loudness War (-14 LUFS) e *Bedroom Studio* (Billie Eilish & Finneas).
"""
(DOCS_DIR / "programma.mdx").write_text(prog_mdx, encoding="utf-8")

index_mdx = """---
title: "Laboratorio di Innovazione e Tecnologia Musicale"
description: "Tecnologia e Creatività — Manuale Universitario Digitale Ufficiale (Prof. Giacomo Zavattoni · LIMEC SSML Milano)"
template: splash
hero:
  tagline: "Manuale Universitario Interattivo (154.000 parole · 8 Capitoli · 8 Playlist Spotify Ufficiali · 68 Video d'Archivio · 8 Simulatori Web Audio API). Docente: Prof. Giacomo Zavattoni — LIMEC SSML Milano, A.A. 2026/2027."
  image:
    file: ../../assets/logo-litm.svg
  actions:
    - text: Inizia dal Capitolo 01 (Le Origini)
      link: /audiocorso/capitoli/01-musica-tecnica-origini/
      icon: right-arrow
      variant: primary
    - text: Esplora il Capitolo Pilota (Cap. 04: Il Nastro)
      link: /audiocorso/capitoli/04-nastro-magnetico-studio/
      icon: star
      variant: secondary
---

## Architettura del Manuale Universitario (Edizione Integrale v2.0.0)

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:1.15rem;margin:1.8rem 0;">
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/01-musica-tecnica-origini/" style="color:#79c0ff;text-decoration:none;">01. Musica, tecnica e creatività: le origini</a></h3><p>Archeoacustica paleolitica, serie armonica naturale, monocordo pitagorico, temperamento equabile, liuteria cremonese e il fortepiano di Bartolomeo Cristofori.</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/02-tradizione-orale-notazione/" style="color:#79c0ff;text-decoration:none;">02. Dalla tradizione orale alla notazione</a></h3><p>Memoria orale, chironomia, neumi in campo aperto, tetragramma e Mano Guidoniana di Guido d'Arezzo, Ars Nova e stampa a tripla impressione di Petrucci (1501).</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/03-nascita-registrazione-sonora/" style="color:#79c0ff;text-decoration:none;">03. La nascita della registrazione sonora</a></h3><p>Phonautographe (1857), Fonografo di Edison (1877), Grammofono di Berliner (1887), Enrico Caruso a Milano (1902), Phonograph Effect e incisione elettrica (1925).</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/04-nastro-magnetico-studio/" style="color:#79c0ff;text-decoration:none;">04. Nastro magnetico, montaggio e studio</a></h3><p>Magnetofono e AC Bias, Musique Concrète, Sun Studio Slapback Echo, Sel-Sync di Les Paul, Wall of Sound e i Beatles ad Abbey Road (Tomorrow Never Knows).</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/05-laboratorio-studio-segnale/" style="color:#79c0ff;text-decoration:none;">05. Laboratorio in studio: ascolto e suono</a></h3><p>Protocollo A/B a LUFS pareggiati, somma mono, stereofonia e Dolby Atmos 7.1.4, trasduttori microfonici, Gain Staging, EQ parametrico e compressori.</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/06-strumenti-elettronici-synth-midi/" style="color:#79c0ff;text-decoration:none;">06. Strumenti elettronici, synth e MIDI</a></h3><p>Theremin, Hammond, Mellotron, Moog East Coast vs Buchla West Coast, polifonici analogici, Sintesi FM (Yamaha DX7) e protocollo universale MIDI 1.0.</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/07-campionamento-remix-riuso/" style="color:#79c0ff;text-decoration:none;">07. Campionamento, remix e cultura del riuso</a></h3><p>Dub giamaicano, DJ Kool Herc e Grandmaster Flash, E-mu SP-1200 e Akai MPC60/3000, Public Enemy, micro-chopping (DJ Premier, J Dilla) e diritto d'autore.</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/08-audio-digitale-daw/" style="color:#79c0ff;text-decoration:none;">08. Audio digitale, DAW e home studio</a></h3><p>Teorema di Nyquist-Shannon, quantizzazione e Dithering, Pro Tools, VST e Ableton Live, Vocal Comping, Auto-Tune (Cher, T-Pain) e Bedroom Studio (Billie Eilish).</p></div>
</div>

## Risorse Multimediali & Laboratori Integrati
- **[🎧 Discografia Ufficiale & 8 Playlist Spotify (144 Brani ISRC)](/audiocorso/discografia/):** Player multi-traccia Spotify incorporati per ciascun modulo e schede critiche complete.
- **[🎛️ 8 Simulatori Interattivi Web Audio API](/audiocorso/simulatori/):** Laboratori DSP client-side eseguibili direttamente nel browser.
- **[📺 Videoteca d'Archivio (68 Video Verificati)](/audiocorso/videoteca/):** Documentari storici, restauri organologici e analisi di studio.
- **[📚 Bibliografia Accademica & Brevetti USPTO](/audiocorso/bibliografia/):** Fonti primarie, manuali internazionali e brevetti storici.
"""
(DOCS_DIR / "index.mdx").write_text(index_mdx, encoding="utf-8")

# 2. In tutti i file .mdx convertiamo i blocchi HTML multi-linea che contengono Markdown in HTML puro su righe compatte (senza righe vuote tra tag HTML e senza ** o * non convertiti)
for f in sorted(DOCS_DIR.rglob("*.mdx")):
    txt = f.read_text(encoding="utf-8")
    parts = txt.split("---", 2)
    if len(parts) < 3:
        continue
    fm, body = parts[1], parts[2]

    # Rimuovi graffe e autolink
    body = body.replace("{", "(").replace("}", ")")
    body = re.sub(r"<(https?://[^>]+)>", r"[\1](\1)", body)

    # Funzione che sanifica l'interno di ogni blocco HTML (<div...>...</div>, <details...>...</details>)
    def sanitize_block(text_in):
        lines = text_in.splitlines()
        out = []
        depth = 0
        for line in lines:
            s = line.strip()
            # Conta aperture e chiusure di div/details/ul/ol/table
            opens = len(re.findall(r"<(div|details|ul|ol|table)\b", s))
            closes = len(re.findall(r"</(div|details|ul|ol|table)>", s))
            if depth > 0 or opens > 0:
                # Siamo dentro un blocco HTML: converti markdown inline in HTML puro e salta righe vuote!
                if s == "":
                    depth += (opens - closes)
                    continue
                line = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", line)
                line = re.sub(r"(?<![\*\w/])\*([^*\n]+)\*(?![\*\w])", r"<em>\1</em>", line)
                line = re.sub(r"`([^`]+)`", r"<code>\1</code>", line)
                # Se una riga dentro <div> o <details> inizia con "- ", convertila in "• " + <br/> così MDX non apre un <ul> markdown non chiuso dentro un <div> HTML!
                if s.startswith("- "):
                    indent = line[:len(line) - len(line.lstrip())]
                    line = f"{indent}<p style=\"margin:0.35rem 0;\">• {s[2:]}</p>"
                elif re.match(r"^\d+\.\s+", s):
                    indent = line[:len(line) - len(line.lstrip())]
                    line = f"{indent}<p style=\"margin:0.35rem 0;\">{s}</p>"
            depth = max(0, depth + opens - closes)
            out.append(line)
        return "\n".join(out)

    clean_body = sanitize_block(body)
    final_txt = f"---{fm}---\n{clean_body}"
    f.write_text(final_txt, encoding="utf-8")
    if (CHAPTERS_ROOT / f.name).exists():
        (CHAPTERS_ROOT / f.name).write_text(final_txt, encoding="utf-8")
    print(f"  Deep-cleaned HTML/MDX in {f.relative_to(DOCS_DIR)}")

print("DEEP_CLEAN_COMPLETE!")