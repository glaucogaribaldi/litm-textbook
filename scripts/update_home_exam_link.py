import ftplib, json, subprocess, sys
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
WEB_BOOK = BASE / "web_book"
DOCS = WEB_BOOK / "src" / "content" / "docs"

new_index_mdx = """---
title: "Laboratorio di Innovazione e Tecnologia Musicale"
description: "Tecnologia e Creatività — Manuale del Laboratorio (Prof. Giacomo Zavattoni · LIMEC SSML Milano)"
template: splash
hero:
  tagline: "Come gli strumenti, le macchine e le idee hanno trasformato il modo di creare, registrare e ascoltare la musica. Manuale interattivo con 8 Playlist Spotify, Video, Audio, Simulatori e Simulazione d'Esame — LIMEC SSML Milano, A.A. 2026/2027."
  image:
    file: ../../assets/logo-litm.svg
  actions:
    - text: "Inizia dal Capitolo 01 (Le Origini)"
      link: /audiocorso/capitoli/01-musica-tecnica-origini/
      icon: right-arrow
      variant: primary
    - text: "Simulazione d'Esame (Test 16 Domande · 25 min)"
      link: /audiocorso/test-esame/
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

## Preparazione all'Esame, Ascolti e Laboratori

<div class="litm-tech-spec" style="margin:1.2rem 0 1.8rem 0;border-left:5px solid #2ea043;background:linear-gradient(135deg, rgba(20, 38, 30, 0.92) 0%, rgba(13, 20, 28, 0.98) 100%);">
  <h3 style="margin-top:0;"><a href="/audiocorso/test-esame/" style="color:#3fb950;text-decoration:none;">🎓 Simulazione d'Esame e Test di Preparazione (120 Quesiti · Timer 25 Minuti) →</a></h3>
  <p style="margin-bottom:0;">Esercitati con il simulatore ufficiale della prova scritta a risposta multipla: estrazione randomizzata di <strong>16 domande (2 per ciascuno degli 8 capitoli)</strong> da una banca dati di <strong>120 quesiti</strong>, 4 opzioni + <em>"Nessuna delle risposte precedenti"</em>, conto alla rovescia di <strong>25 minuti</strong>, voto in centesimi (<strong>0–100</strong>) e modalità allenamento per singolo capitolo.</p>
</div>

- **[🎓 Simulazione d'Esame e Test di Autovalutazione (16 Domande / 120 Quesiti)](/audiocorso/test-esame/):** Avvia una prova d'esame simulata da 25 minuti con correzione istantanea, voto da 0 a 100 e spiegazione didattica di ogni risposta.
- **[📚 Bibliografia Generale, Fonti e Brevetti Storici (32 Fonti)](/audiocorso/bibliografia/):** Consulta il testo di riferimento di Rick Rubin (*L'atto creativo*), le monografie accademiche, i brevetti storici depositati e la mappa delle fonti per ciascun capitolo.
- **[🎧 Le 8 Playlist Spotify del Corso (144 Brani)](/audiocorso/discografia/):** Ascolta direttamente in pagina tutte le playlist create per accompagnare gli otto capitoli.
- **[🎛️ Gli 8 Simulatori Sonori Interattivi](/audiocorso/simulatori/):** Sperimenta nel browser con battimenti, intonazione guidoniana, tromba acustica, eco a nastro, panning stereo, sintetizzatore Moog, campionatore 12-bit e quantizzazione digitale.
- **[📺 Videoteca d'Archivio del Laboratorio (68 Video)](/audiocorso/videoteca/):** Tutti i video storici, i restauri organologici e i documentari di studio raccolti in un'unica pagina.
- **[📋 Programma e Guida al Percorso LIMEC 2026/2027](/audiocorso/programma/):** Obiettivi formativi, struttura degli otto moduli e modalità d'esame.
"""

(DOCS / "index.mdx").write_text(new_index_mdx.strip() + "\n", encoding="utf-8")
print("Updated index.mdx!")

r1 = subprocess.run(["npm", "run", "build"], cwd=str(WEB_BOOK), capture_output=True, text=True, encoding="utf-8", errors="replace")
print("BUILD_RC:", r1.returncode)
if r1.returncode != 0:
    print(r1.stdout[-1000:], r1.stderr[-1000:])
    sys.exit(1)

ftp_cfg_path = Path("/home/pianodivino/.openclaw/workspace/feltrinelli_vintage/ftp_config.json")
cfg = json.loads(ftp_cfg_path.read_text(encoding="utf-8"))
ftp = ftplib.FTP(cfg["host"], timeout=30)
ftp.login(cfg["user"], cfg["password"])
ftp.cwd("/www.pianodivino.com/audiocorso")
with open(WEB_BOOK / "dist" / "index.html", "rb") as f:
    ftp.storbinary("STOR index.html", f)
ftp.quit()
print("UPLOADED_HOME_INDEX_HTML!")

# Update local git commit as well
subprocess.run(["git", "add", "web_book/src/content/docs/index.mdx"], cwd=str(BASE), check=True)
subprocess.run(["git", "commit", "-m", "Add prominent Exam Simulator and Bibliography links to Home Page\n\nCo-authored-by: glaucogaribaldi <107688891+glaucogaribaldi@users.noreply.github.com>"], cwd=str(BASE), check=True)
print("COMMITTED_HOME_PAGE_UPDATE!")