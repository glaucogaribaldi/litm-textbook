import json, re, shutil
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
WEB_BOOK = BASE / "web_book"
DOCS = WEB_BOOK / "src" / "content" / "docs"
CAPITOLI = DOCS / "capitoli"
CHAPTERS_ROOT = BASE / "chapters"

test_esame_lines = [
  "---",
  'title: "Simulazione d\'Esame e Test di Autovalutazione"',
  'description: "Simulatore ufficiale della prova scritta a risposta multipla (120 quesiti: 15 per ciascuno degli 8 capitoli, estrazione randomizzata di 16 domande, voto da 0 a 100)"',
  "tableOfContents: false",
  "---",
  "",
  '<div class="litm-chapter-banner">',
  '<div class="litm-chapter-banner-text">',
  '<span class="litm-chapter-eyebrow">PROVA SCRITTA & AUTOVALUTAZIONE · LABORATORIO LITM</span>',
  '<h1 class="litm-chapter-main-title">Simulazione d\'Esame e Test di Preparazione</h1>',
  '<p class="litm-chapter-lead">Banco di prova interattivo basato su una banca dati certificata di 120 quesiti (15 per ciascuno degli 8 capitoli). Ogni domanda propone 4 opzioni randomizzate più l\'opzione fissa "Nessuna delle risposte precedenti".</p>',
  "</div>",
  "</div>",
  "",
  '<div class="litm-callout litm-callout-tip"><strong>Regolamento della Simulazione Ufficiale:</strong> La prova d\'esame estrae casualmente <strong>16 domande (esattamente 2 per ciascuno degli 8 capitoli del corso)</strong>. Il punteggio è espresso in <strong>centesimi (da 0 a 100 punti</strong>, pari a <strong>6,25 punti</strong> per ciascuna risposta esatta, senza penalità per le risposte errate). Dal menu a tendina del simulatore puoi anche selezionare la modalità <strong>Allenamento per singolo Capitolo</strong> per esercitarti su tutte le 15 domande di uno specifico modulo.</div>',
  "",
  '<div style="margin: 1.5rem 0;">',
  '  <iframe src="/audiocorso/simulators/sim_exam.html" style="width: 100%; height: 1180px; border: 1px solid rgba(121, 192, 255, 0.28); border-radius: 14px; background: #0d1117; box-shadow: 0 12px 32px rgba(0, 0, 0, 0.45);" title="Simulatore d\'Esame LITM (120 Quesiti)"></iframe>',
  "</div>",
  "",
  "## Struttura del Pool di 120 Domande (15 per Capitolo)",
  "",
  "- **Capitolo 01 — Musica, tecnica e creatività: le origini (15 quesiti):** Archeoacustica e flauti paleolitici di Hohle Fels e Geißenklösterle, monocordo pitagorico, serie armonica naturale, comma pitagorico, meccanica a scappamento di Bartolomeo Cristofori, temperamento equabile, J.S. Bach, Beethoven, acustica degli spazi e John Cage (*4'33\"*).",
  "- **Capitolo 02 — Dalla tradizione orale alla notazione musicale (15 quesiti):** Chironomia e neumi in campo aperto, Guido d'Arezzo (tetragramma, solmisazione *Ut–La* e Mano Guidoniana), notazione mensurale e Pérotin (*Viderunt omnes*), stampa a tripla impressione di Ottaviano Petrucci (*Odhecaton A*, 1501), Josquin des Prez (*Mille regretz*) e partiture grafiche (*Treatise* di Cornelius Cardew).",
  "- **Capitolo 03 — La nascita della registrazione sonora (15 quesiti):** Fonautografo di Scott de Martinville (1857/1860), Fonografo a cilindro di Edison (1877, *hill-and-dale*) vs Grammofono a disco di Berliner (1887, incisione laterale), banda passante acustica (250–2.500 Hz), Violino Stroh, Enrico Caruso (1902), *phonograph effects* e forma-canzone di 3 minuti, ODJB e Mamie Smith, svolta elettrica del 1925, *crooning* e Louis Armstrong (*West End Blues*).",
  "- **Capitolo 04 — Nastro magnetico, montaggio e studio di registrazione (15 quesiti):** Fritz Pfleumer, AEG Magnetophon e polarizzazione *AC Bias*, Jack Mullin e Ampex 200A, *splicing* e montaggio, Pierre Schaeffer e *Musique Concrète*, Studio di Fonologia RAI di Milano, *Slapback Tape Echo* al Sun Studio (Elvis Presley), Les Paul (*sound-on-sound* e *Sel-Sync*), Neumann U 47, Studer J37 a 4 piste, *bouncing*, ADT, *tape loops* e *varispeed* ad Abbey Road (*Tomorrow Never Knows*, *Rain*, *Strawberry Fields Forever*).",
  "- **Capitolo 05 — Laboratorio in studio: ascolto, segnale e costruzione del suono (15 quesiti):** *Signal flow* e differenza tra *Gain* e *Fader*, microfoni dinamici vs condensatore (+48V Phantom), diagrammi polari ed effetto di prossimità, centro fantasma e tecniche stereo (*XY*, *ORTF*, *Mid-Side*), i 4 strumenti del mixaggio (Volume, Panning, EQ sottrattivo, Compressione: *Threshold, Ratio, Attack, Release*), *Kind of Blue*, *Aja*, *Billie Jean* (Bruce Swedien) e *gated reverb* (*In the Air Tonight*).",
  "- **Capitolo 06 — Strumenti elettronici, sintetizzatori e MIDI (15 quesiti):** Theremin, Ondes Martenot, organo Hammond a ruote foniche e cabinet Leslie, Mellotron Mk II a nastri, sintesi sottrattiva *East Coast* (Bob Moog, VCO–VCF Ladder 24 dB/oct–VCA, inviluppo ADSR, Minimoog) vs *West Coast* (Don Buchla), EMS Synthi AKS (*On the Run*), Giorgio Moroder (*I Feel Love*), Vangelis (Yamaha CS-80), sintesi FM digitale di John Chowning (Yamaha DX7, 1983) e protocollo MIDI 1.0.",
  "- **Capitolo 07 — Campionamento, remix e cultura del riuso (15 quesiti):** Sound System giamaicani e Dub (King Tubby, Lee 'Scratch' Perry), 11 agosto 1973 nel Bronx e *Merry-Go-Round* di DJ Kool Herc, *Quick Mix Theory* di Grandmaster Flash, *Funky Drummer* (Clyde Stubblefield), Fairlight CMI, campionamento a 12-bit e trucco dei 45 giri sull'E-mu SP-1200, Akai MPC60/3000 e Roger Linn, *chopping* (DJ Premier), micro-timing non quantizzato di J Dilla (*Donuts*), *Bomb Squad* (*Fight the Power*), *Time-Stretching* e diritto d'autore (Campionamento vs Interpolazione, *The Grey Album*).",
  "- **Capitolo 08 — Audio digitale, DAW e home studio (15 quesiti):** Teorema di Nyquist-Shannon e frequenza di campionamento (44,1 kHz), *aliasing*, risoluzione in bit (*Bit Depth*, gamma dinamica e *bitcrushing*), buffer e latenza, Digidesign Pro Tools, standard Steinberg VST (1996), Ableton Live (*Session View* e *Warping*), *comping* vocale, Fatboy Slim (*The Rockafeller Skank*), algoritmo di autocorrelazione sismica di Andy Hildebrand (Antares Auto-Tune, 1997), effetto *Retune Speed = 0* in *Believe* di Cher (1998), Kanye West/T-Pain e rivoluzione del *Bedroom Pop* (Billie Eilish e Finneas)."
]

(DOCS / "test-esame.mdx").write_text("\n".join(test_esame_lines) + "\n", encoding="utf-8")
print("Created test-esame.mdx!")

cfg_path = WEB_BOOK / "astro.config.mjs"
cfg_txt = cfg_path.read_text(encoding="utf-8")
if "test-esame" not in cfg_txt:
    cfg_txt = cfg_txt.replace(
        "{ label: 'Bibliografia & Brevetti Storici', slug: 'bibliografia' },",
        "{ label: 'Bibliografia & Brevetti Storici', slug: 'bibliografia' },\n            { label: 'Simulazione Esame (120 Quesiti)', slug: 'test-esame' },"
    )
    cfg_path.write_text(cfg_txt, encoding="utf-8")
    print("Updated astro.config.mjs!")

idx_path = DOCS / "index.mdx"
idx_txt = idx_path.read_text(encoding="utf-8")
if "/audiocorso/test-esame/" not in idx_txt:
    idx_txt = idx_txt.replace(
        '- text: "Vai al Capitolo 04 (Il Nastro & Abbey Road)"\n      link: /audiocorso/capitoli/04-nastro-magnetico-studio/',
        '- text: "Simulazione d\'Esame (16 Domande / 120 Quesiti)"\n      link: /audiocorso/test-esame/'
    )
    extra_cards = (
        '  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/test-esame/" style="color:#79c0ff;text-decoration:none;">Simulazione d\'Esame (120 Quesiti)</a></h3><p>Mettiti alla prova con il simulatore d\'esame ufficiale: 15 domande per capitolo, estrazione randomizzata di 16 quesiti (2 per modulo) e voto in centesimi (0–100).</p></div>\n'
        '  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/bibliografia/" style="color:#79c0ff;text-decoration:none;">Bibliografia Generale & Brevetti</a></h3><p>Tutte le 32 fonti accademiche, monografie, brevetti storici depositati e archivi audiovisivi del corso.</p></div>\n'
    )
    idx_txt = idx_txt.replace(
        '  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/videoteca/"',
        extra_cards + '  <div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;"><a href="/audiocorso/videoteca/"'
    )
    idx_path.write_text(idx_txt, encoding="utf-8")
    print("Updated index.mdx!")

old_footer_links = '<li><a href="/audiocorso/">Introduzione</a> · <a href="/audiocorso/programma/">Programma</a> · <a href="/audiocorso/simulatori/">Simulatori</a> · <a href="/audiocorso/discografia/">Playlist</a> · <a href="/audiocorso/videoteca/">Videoteca</a></li>'
new_footer_links = '<li><a href="/audiocorso/">Introduzione</a> · <a href="/audiocorso/programma/">Programma</a> · <a href="/audiocorso/simulatori/">Simulatori</a> · <a href="/audiocorso/discografia/">Playlist</a> · <a href="/audiocorso/videoteca/">Videoteca</a> · <a href="/audiocorso/bibliografia/">Bibliografia</a> · <a href="/audiocorso/test-esame/"><strong>Simulazione Esame</strong></a></li>'

for ch_file in sorted(CAPITOLI.glob("*.mdx")):
    txt = ch_file.read_text(encoding="utf-8")
    if old_footer_links in txt:
        txt = txt.replace(old_footer_links, new_footer_links)
        ch_file.write_text(txt, encoding="utf-8")
        (CHAPTERS_ROOT / ch_file.name).write_text(txt, encoding="utf-8")
        print(f"  Updated footer links in {ch_file.name}")

for dname in (".astro", "dist"):
    dp = WEB_BOOK / dname
    if dp.exists():
        shutil.rmtree(dp)