from pathlib import Path

DOCS_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")

index_mdx = """---
title: "Laboratorio di Innovazione e Tecnologia Musicale"
description: "Tecnologia e Creatività — Manuale del Laboratorio (Prof. Giacomo Zavattoni · LIMEC SSML Milano)"
template: splash
hero:
  tagline: "Come gli strumenti, le macchine e le idee hanno trasformato il modo di creare, registrare e ascoltare la musica. Manuale interattivo con 8 Playlist Spotify, Video, Audio e Simulatori — LIMEC SSML Milano, A.A. 2026/2027."
  image:
    file: ../../assets/logo-litm.svg
  actions:
    - text: "Inizia dal Capitolo 01 (Le Origini)"
      link: /audiocorso/capitoli/01-musica-tecnica-origini/
      icon: right-arrow
      variant: primary
    - text: "Vai al Capitolo 04 (Il Nastro & Abbey Road)"
      link: /audiocorso/capitoli/04-nastro-magnetico-studio/
      icon: star
      variant: secondary
---

## Gli 8 Capitoli del Laboratorio

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(285px,1fr));gap:1.1rem;margin:1.5rem 0;">
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/01-musica-tecnica-origini/" style="color:#79c0ff;text-decoration:none;">01. Musica, tecnica e creatività: le origini</a></h3><p>Dai flauti preistorici alla nascita del pianoforte: come i materiali, le corde vibranti e l'acustica degli spazi hanno dato forma ai suoni.</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/02-tradizione-orale-notazione/" style="color:#79c0ff;text-decoration:none;">02. Dalla tradizione orale alla notazione</a></h3><p>Fermare la musica sulla pagina: dalla memoria viva ai neumi, dal rigo di Guido d'Arezzo alla stampa musicale e alle partiture grafiche.</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/03-nascita-registrazione-sonora/" style="color:#79c0ff;text-decoration:none;">03. La nascita della registrazione sonora</a></h3><p>Catturare l'aria: dal fonografo a cilindro di Edison al disco a 78 giri di Berliner, Enrico Caruso e l'arrivo del microfono elettrico.</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/04-nastro-magnetico-studio/" style="color:#79c0ff;text-decoration:none;">04. Nastro magnetico, montaggio e studio</a></h3><p>Quando lo studio diventa uno strumento musicale: tagliare il nastro, il multitraccia di Les Paul, l'eco del Sun Studio e i Beatles ad Abbey Road.</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/05-laboratorio-studio-segnale/" style="color:#79c0ff;text-decoration:none;">05. Laboratorio in studio: ascolto e suono</a></h3><p>Imparare ad ascoltare: il viaggio del segnale dal microfono alle casse, la scelta dei microfoni, lo spazio stereo, il Dolby Atmos e il mix.</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/06-strumenti-elettronici-synth-midi/" style="color:#79c0ff;text-decoration:none;">06. Strumenti elettronici, synth e MIDI</a></h3><p>Scolpire l'elettricità: dal Theremin e dal Mellotron ai sintetizzatori Moog, alla rivoluzione digitale del DX7 e al linguaggio MIDI.</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/07-campionamento-remix-riuso/" style="color:#79c0ff;text-decoration:none;">07. Campionamento, remix e cultura del riuso</a></h3><p>Suonare i dischi degli altri: dal Dub giamaicano e dal Bronx di Kool Herc ai campionatori SP-1200 e MPC, fino a Public Enemy e J Dilla.</p></div>
  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/capitoli/08-audio-digitale-daw/" style="color:#79c0ff;text-decoration:none;">08. Audio digitale, DAW e home studio</a></h3><p>Lo studio dentro un portatile: come funziona l'audio digitale, l'editing non distruttivo, l'Auto-Tune e il bedroom pop di Billie Eilish.</p></div>
</div>

## Ascolta e Sperimenta
- **[🎧 Le 8 Playlist Spotify del Corso (144 Brani)](/audiocorso/discografia/):** Ascolta direttamente in pagina tutte le playlist create per accompagnare i capitoli.
- **[🎛️ Gli 8 Simulatori Sonori Interattivi](/audiocorso/simulatori/):** Gioca nel browser con battimenti, eco a nastro, panning stereo, sintetizzatori Moog e drum pad.
- **[📺 Videoteca del Laboratorio](/audiocorso/videoteca/):** Tutti i video storici, i restauri e i dietro le quinte in studio raccolti in un'unica pagina.
"""
(DOCS_DIR / "index.mdx").write_text(index_mdx, encoding="utf-8")

prog_mdx = """---
title: "Il Percorso del Laboratorio"
description: "Guida ai temi del Laboratorio di Innovazione e Tecnologia Musicale — LIMEC SSML Milano"
---

<div class="litm-callout litm-callout-tip"><strong>Laboratorio di Innovazione e Tecnologia Musicale: Tecnologia e Creatività</strong> — Docente: <strong>Giacomo Zavattoni</strong> · LIMEC SSML Milano (A.A. 2026/2027).</div>

## L'Idea del Corso
La storia della musica non è fatta solo di note, accordi e grandi compositori, ma anche di **strumenti, materiali, stanze, microfoni, nastri e software**. Ogni volta che compare una nuova tecnologia sonora, i musicisti non si limitano a usarla come previsto dagli ingegneri: la spingono al limite, ne scoprono i difetti e li trasformano in un nuovo stile espressivo.

In ogni capitolo di questo manuale seguiamo sempre lo stesso filo rosso:
1. **Il Problema Creativo:** cosa volevano fare i musicisti e quale limite fisico li bloccava.
2. **L'Invenzione:** come funziona la nuova tecnologia spiegato in modo semplice e concreto.
3. **Dalla Tecnica allo Stile:** come gli artisti e i produttori l'hanno usata per cambiare la musica.
4. **L'Ascolto e la Pratica:** cosa notare nei brani delle playlist Spotify e come sperimentare in prima persona con i simulatori sonori.

## I Temi degli 8 Capitoli
1. **[Capitolo 01 — Le origini acustiche](/audiocorso/capitoli/01-musica-tecnica-origini/):** Gesto, materiale e regola; i primi strumenti preistorici; gli armonici naturali; come si accordano le note e come nasce il pianoforte moderno.
2. **[Capitolo 02 — Dalla voce alla pagina](/audiocorso/capitoli/02-tradizione-orale-notazione/):** La memoria orale, i neumi, l'invenzione del rigo musicale di Guido d'Arezzo, la stampa di Ottaviano Petrucci e le partiture contemporanee.
3. **[Capitolo 03 — Catturare il suono](/audiocorso/capitoli/03-nascita-registrazione-sonora/):** Il cilindro di Edison, il disco a 78 giri di Berliner, Enrico Caruso e il passaggio dalla tromba meccanica al microfono elettrico.
4. **[Capitolo 04 — Il nastro e lo studio](/audiocorso/capitoli/04-nastro-magnetico-studio/):** Tagliare e incollare il tempo, l'eco a nastro del Sun Studio, il multitraccia di Les Paul e la rivoluzione dei Beatles ad Abbey Road.
5. **[Capitolo 05 — Dentro lo studio di registrazione](/audiocorso/capitoli/05-laboratorio-studio-segnale/):** Come si ascolta davvero, il percorso del segnale, i tipi di microfono, lo spazio stereo, il Dolby Atmos e gli strumenti del mix.
6. **[Capitolo 06 — Sintetizzatori e MIDI](/audiocorso/capitoli/06-strumenti-elettronici-synth-midi/):** Dal Theremin e dal Mellotron ai synth analogici Moog, alla sintesi digitale degli anni '80 e al linguaggio universale MIDI.
7. **[Capitolo 07 — Campionamento e cultura del riuso](/audiocorso/capitoli/07-campionamento-remix-riuso/):** Il Dub giamaicano, la nascita dell'Hip-Hop nel Bronx, i campionatori SP-1200 e MPC, il *chopping* e le sfide del diritto d'autore.
8. **[Capitolo 08 — Audio digitale, DAW e home studio](/audiocorso/capitoli/08-audio-digitale-daw/):** Come il suono diventa digitale, il montaggio su computer, la storia dell'Auto-Tune e la rivoluzione del bedroom pop.
"""
(DOCS_DIR / "programma.mdx").write_text(prog_mdx, encoding="utf-8")
print("HOME E PROGRAMMA AGGIORNATI CON TAGLIO AGILE!")