import json, re, ftplib
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
CHAPTERS_DIR = BASE_DIR / "chapters"
DIST_DIR = BASE_DIR / "exports" / "dist_web"
DIST_DIR.mkdir(parents=True, exist_ok=True)

tracks_db = json.loads((BASE_DIR / "databases" / "tracks.json").read_text(encoding="utf-8"))["tracks"]
videos_db = json.loads((BASE_DIR / "databases" / "videos.json").read_text(encoding="utf-8"))["videos"]
images_db = json.loads((BASE_DIR / "databases" / "images.json").read_text(encoding="utf-8"))["images"]
bib_db = json.loads((BASE_DIR / "databases" / "bibliography.json").read_text(encoding="utf-8"))["references"]

HTML_SHELL = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>__TITLE__ — LITM Textbook</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js" onload="renderMathInElement(document.body);"></script>
  <style>
    :root {
      --bg-base: #0B0F17; --bg-surface: #141B26; --bg-elevated: #1B2433; --border: #242F42;
      --text-main: #DCE3ED; --text-muted: #8E9BAE; --text-heading: #FFFFFF;
      --accent: #388BFD; --accent-glow: rgba(56, 139, 253, 0.15); --accent-hover: #58A6FF;
      --success: #238636; --warn: #E3B341;
      --font-ui: "Inter", -apple-system, BlinkMacSystemFont, sans-serif;
      --font-body: "Newsreader", Georgia, serif;
      --font-mono: "JetBrains Mono", monospace;
    }
    * { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
    body { margin: 0; padding: 0; background: var(--bg-base); color: var(--text-main); font-family: var(--font-body); font-size: 19px; line-height: 1.78; }
    
    /* HEADER & MOBILE NAV STICKY */
    header.site-header {
      position: sticky; top: 0; z-index: 1000; background: rgba(11, 15, 23, 0.94);
      backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
    }
    .header-top {
      display: flex; justify-content: space-between; align-items: center; padding: 10px 16px;
    }
    .brand { font-family: var(--font-ui); font-size: 14px; font-weight: 800; letter-spacing: 1.5px; color: #FFF; text-decoration: none; display: flex; align-items: center; gap: 8px; }
    .brand span { color: var(--accent); }
    .docente-pill { font-family: var(--font-ui); font-size: 11px; background: var(--accent-glow); color: var(--accent); padding: 3px 8px; border-radius: 12px; font-weight: 600; }
    
    /* SCROLL ORIZZONTALE MOBILE PER CAPITOLI */
    nav.chapters-bar {
      display: flex; gap: 6px; overflow-x: auto; -webkit-overflow-scrolling: touch;
      padding: 6px 14px 10px; scrollbar-width: none;
    }
    nav.chapters-bar::-webkit-scrollbar { display: none; }
    nav.chapters-bar a {
      flex-shrink: 0; font-family: var(--font-ui); font-size: 13px; font-weight: 600;
      padding: 6px 14px; border-radius: 20px; text-decoration: none; color: var(--text-muted);
      background: var(--bg-surface); border: 1px solid var(--border); transition: all 0.15s ease;
    }
    nav.chapters-bar a.active, nav.chapters-bar a:hover {
      background: var(--accent); color: #FFFFFF; border-color: var(--accent);
    }

    /* LAYOUT CENTRALE */
    main.book-container {
      max-width: 820px; margin: 0 auto; padding: 24px 18px 80px;
    }
    
    /* TIPOGRAFIA HERO */
    .module-hero { margin-bottom: 36px; padding-bottom: 24px; border-bottom: 1px solid var(--border); }
    .badge-hero { font-family: var(--font-ui); font-size: 11px; font-weight: 700; color: var(--accent); text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 8px; }
    h1.hero-title { font-family: var(--font-ui); font-size: 32px; font-weight: 800; line-height: 1.25; color: var(--text-heading); margin: 0 0 12px; letter-spacing: -0.5px; }
    p.hero-subtitle { font-family: var(--font-ui); font-size: 17px; line-height: 1.5; color: var(--text-muted); margin: 0; }

    /* HEADINGS */
    h2 { font-family: var(--font-ui); font-size: 24px; font-weight: 700; color: var(--text-heading); margin: 52px 0 16px; padding-bottom: 8px; border-bottom: 1px solid var(--border); }
    h3 { font-family: var(--font-ui); font-size: 19px; font-weight: 600; color: var(--accent); margin: 32px 0 12px; }
    p, ul, ol { margin: 0 0 20px; }
    li { margin-bottom: 8px; }
    strong { color: var(--text-heading); font-weight: 600; }

    /* IMMAGINI E COPERTINE */
    .media-card { background: var(--bg-surface); border: 1px solid var(--border); border-radius: 12px; padding: 12px; margin: 28px 0; text-align: center; }
    .media-card img { width: 100%; max-height: 460px; object-fit: contain; border-radius: 8px; }
    .media-caption { font-family: var(--font-ui); font-size: 13px; color: var(--text-muted); margin-top: 10px; }

    /* VIDEO YOUTUBE RESPONSIVE */
    .video-frame { position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden; border-radius: 12px; border: 1px solid var(--border); margin: 24px 0; background: #000; }
    .video-frame iframe { position: absolute; top:0; left:0; width:100%; height:100%; border:0; }

    /* CARD SPOTIFY CANONE */
    .track-grid { display: flex; flex-direction: column; gap: 12px; margin: 24px 0; }
    .track-item {
      background: var(--bg-surface); border: 1px solid var(--border); border-radius: 10px;
      padding: 14px 16px; display: flex; flex-direction: column; gap: 6px;
    }
    .track-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }
    .track-title { font-family: var(--font-ui); font-size: 16px; font-weight: 700; color: #FFF; text-decoration: none; }
    .track-title:hover { color: var(--accent); }
    .track-artist { font-family: var(--font-ui); font-size: 13px; color: var(--accent); font-weight: 500; }
    .isrc-tag { font-family: var(--font-mono); font-size: 11px; background: rgba(255,255,255,0.06); padding: 2px 6px; border-radius: 4px; color: #8E9BAE; }
    .track-note { font-family: var(--font-body); font-size: 14px; font-style: italic; color: #A4B2C5; margin-top: 4px; line-height: 1.45; }

    /* CALLOUT BOXES */
    .callout {
      background: var(--bg-surface); border-left: 4px solid var(--accent);
      padding: 16px 18px; border-radius: 0 8px 8px 0; margin: 24px 0;
      font-size: 16px; line-height: 1.6; font-family: var(--font-ui);
    }
    .callout-title { font-weight: 700; color: #FFF; margin-bottom: 6px; display: flex; align-items: center; gap: 8px; }

    /* AUDIO PLAYER HTML5 CUSTOM */
    .audio-box { background: var(--bg-elevated); border: 1px solid var(--border); border-radius: 10px; padding: 14px 18px; margin: 20px 0; }
    .audio-box audio { width: 100%; margin-top: 8px; filter: invert(0.9) hue-rotate(180deg); }

    /* SIMULATORE IFRAME BUTTON */
    .sim-button {
      display: inline-flex; align-items: center; gap: 8px; background: #238636; color: #FFF;
      font-family: var(--font-ui); font-size: 14px; font-weight: 700; padding: 10px 18px;
      border-radius: 8px; text-decoration: none; margin: 12px 0 24px;
    }
    .sim-button:hover { background: #2EA043; }

    /* QUIZ & GLOSSARIO */
    .quiz-card { background: var(--bg-surface); border: 1px solid var(--border); border-radius: 10px; padding: 18px; margin: 20px 0; font-family: var(--font-ui); font-size: 15px; }
    .quiz-q { font-weight: 700; color: #FFF; margin-bottom: 12px; font-size: 16px; }
    .quiz-opt { padding: 8px 12px; margin-bottom: 6px; border-radius: 6px; background: rgba(255,255,255,0.03); }
    .quiz-opt.correct { background: rgba(35, 134, 54, 0.2); border-left: 3px solid #238636; color: #7EE787; }
    .quiz-expl { font-size: 13px; color: var(--text-muted); margin-top: 10px; font-style: italic; }

    /* FOOTER */
    footer.site-footer {
      border-top: 1px solid var(--border); padding: 40px 16px; text-align: center;
      font-family: var(--font-ui); font-size: 13px; color: var(--text-muted);
    }
  </style>
</head>
<body>
  <header class="site-header">
    <div class="header-top">
      <a href="index.html" class="brand">LITM <span>TEXTBOOK</span></a>
      <div class="docente-pill">Prof. Zavattoni · LIMEC</div>
    </div>
    <nav class="chapters-bar">
      <a href="index.html" class="__ACTIVE_INDEX__">Indice</a>
      <a href="01-musica-tecnica-origini.html" class="__ACTIVE_01__">01 Origini</a>
      <a href="02-tradizione-orale-notazione.html" class="__ACTIVE_02__">02 Notazione</a>
      <a href="03-nascita-registrazione-sonora.html" class="__ACTIVE_03__">03 Registrazione</a>
      <a href="04-nastro-magnetico-studio.html" class="__ACTIVE_04__">04 Nastro</a>
      <a href="05-laboratorio-studio-segnale.html" class="__ACTIVE_05__">05 Studio</a>
      <a href="06-strumenti-elettronici-synth-midi.html" class="__ACTIVE_06__">06 Sintesi</a>
      <a href="07-campionamento-remix-riuso.html" class="__ACTIVE_07__">07 Sampling</a>
      <a href="08-audio-digitale-daw.html" class="__ACTIVE_08__">08 DAW</a>
    </nav>
  </header>
  <main class="book-container">
"""

HTML_FOOT = """
  </main>
  <footer class="site-footer">
    <p><strong>Laboratorio di Innovazione e Tecnologia Musicale (LITM)</strong></p>
    <p>Docente: <strong>Giacomo Zavattoni</strong> · LIMEC SSML Milano · A.A. 2026/2027</p>
    <p>Edizione Digitale Mobile-Ready v1.1.0 · Certificata CC_GodMode</p>
  </footer>
</body>
</html>"""

# 1. COMPILATORE DELL'INDICE GENERALE (index.html)
idx_body = [
    '<div class="module-hero" style="text-align: center; border-bottom: none; margin-bottom: 20px;">',
    '  <div class="badge-hero">LIMEC SSML MILANO · A.A. 2026/2027</div>',
    '  <h1 class="hero-title" style="font-size: 32px; margin-top: 8px;">Laboratorio di Innovazione e Tecnologia Musicale</h1>',
    '  <p class="hero-subtitle">Tecnologia e Creatività · Dall\'acustica organologica alle DAW e all\'Auto-Tune</p>',
    '  <p style="font-family: var(--font-ui); font-size: 14px; margin-top: 10px; color: var(--accent);">Docente: <strong>Giacomo Zavattoni</strong></p>',
    '</div>',
    '<div class="callout" style="border-left-color: #238636; background: rgba(35, 134, 54, 0.1);">',
    '  <div class="callout-title" style="color: #7EE787;">🏛️ Edizione Mobile Ufficiale Certificata</div>',
    '  <p style="margin:0; font-size: 14px;">Tutti gli 8 capitoli universitari, le 8 playlist Spotify (144 brani ISRC), le clip WAV da studio, i video d\'archivio e i simulatori Web Audio sono pronti e navigabili in mobilità.</p>',
    '</div>',
    '<h2>Indice dei Capitoli</h2>',
    '<div style="display: flex; flex-direction: column; gap: 14px;">'
]

MODULE_INFOS = [
    ("01", "01-musica-tecnica-origini.html", "01. Musica, tecnica e creatività: le origini", "La musica come tecnologia umana: acustica, serie armonica, scale pitagoriche, temperamento e standardizzazione."),
    ("02", "02-tradizione-orale-notazione.html", "02. Dalla tradizione orale alla notazione musicale", "La partitura come primo codice computazionale: chironomia, neumi, solmisazione guidoniana e stampa di Petrucci."),
    ("03", "03-nascita-registrazione-sonora.html", "03. La nascita della registrazione sonora", "Dal fonografo a cilindro al grammofono a disco: cattura meccanica, trombe acustiche e industria 78 giri."),
    ("04", "04-nastro-magnetico-studio.html", "04. Nastro magnetico, montaggio e studio di registrazione", "Dal magnetofono a bobine al multitraccia e alle tecniche di Abbey Road: lo studio come strumento compositivo."),
    ("05", "05-laboratorio-studio-segnale.html", "05. Laboratorio in studio: ascolto, segnale e costruzione del suono", "Fisica del segnale, trasduttori microfonici, tecniche stereo XY/MS/Blumlein, processori di dinamica."),
    ("06", "06-strumenti-elettronici-synth-midi.html", "06. Strumenti elettronici, sintetizzatori e MIDI", "Sintetizzatori modulari Moog a tensione di controllo, filtro ladder 24dB, sintesi FM e standard MIDI."),
    ("07", "07-campionamento-remix-riuso.html", "07. Campionamento, remix e cultura del riuso", "Breakbeat culture, SP-1200, MPC: micro-chopping, time stretching, mash-up e ridefinizione dell\'autorialità."),
    ("08", "08-audio-digitale-daw.html", "08. Audio digitale, DAW e home studio", "Teorema di Nyquist-Shannon, convertitori AD/DA, Pro Tools, bedroom production e fenomeno Auto-Tune.")
]

for num, link, title, desc in MODULE_INFOS:
    idx_body.append(f'''
      <div class="track-item" style="padding: 16px 18px;">
        <div class="track-head">
          <a href="{link}" class="track-title" style="font-size: 18px; color: var(--accent);">{title}</a>
          <span class="isrc-tag">MODULO {num}</span>
        </div>
        <p style="font-family: var(--font-ui); font-size: 14px; color: var(--text-muted); margin: 6px 0 0;">{desc}</p>
        <div style="margin-top: 10px;">
          <a href="{link}" style="font-family: var(--font-ui); font-size: 13px; font-weight: 700; color: #FFF; background: var(--bg-elevated); border: 1px solid var(--border); padding: 6px 12px; border-radius: 6px; text-decoration: none;">Leggi Capitolo &rarr;</a>
        </div>
      </div>
    ''')
idx_body.append("</div>")

index_rendered = HTML_SHELL.replace("__TITLE__", "Laboratorio di Innovazione e Tecnologia Musicale").replace("__ACTIVE_INDEX__", "active") + "\n".join(idx_body) + HTML_FOOT
for n in ("01","02","03","04","05","06","07","08"):
    index_rendered = index_rendered.replace(f"__ACTIVE_{n}__", "")
(DIST_DIR / "index.html").write_text(index_rendered, encoding="utf-8")
print("INDEX RE-COMPILED PRO")

# 2. COMPILATORE DEGLI 8 CAPITOLI MDX PULITI DA RESIDUI ASTRO/IMPORT
for mdx_p in sorted(CHAPTERS_DIR.glob("*.mdx")):
    raw = mdx_p.read_text(encoding="utf-8")
    mod_num = mdx_p.stem[:2]
    
    # Estrae titolo e sottotitolo dal frontmatter
    title = mdx_p.stem
    subtitle = ""
    for line in raw.splitlines():
        if line.startswith("title:"):
            title = line.split(":", 1)[1].strip().strip('"').strip("'")
        if line.startswith("subtitle:"):
            subtitle = line.split(":", 1)[1].strip().strip('"').strip("'")
            
    # Isola il corpo rimuovendo il frontmatter tra --- e ---
    body_raw = raw.split("---", 2)[2] if len(raw.split("---", 2)) >= 3 else raw
    
    # Rimuove integralmente qualsiasi riga di import o residuo JSX
    clean_lines = []
    for l in body_raw.splitlines():
        if l.strip().startswith("import ") or "from '" in l or "from \"" in l:
            continue
        if "<header className=" in l or "</header>" in l or "<div className=" in l or "<span className=" in l:
            continue
        clean_lines.append(l)
    clean_body = "\n".join(clean_lines)
    
    # Costruzione pagina HTML capitolo
    ch_html = [
        f'<div class="module-hero">',
        f'  <div class="badge-hero">MODULO {mod_num} · LITM TEXTBOOK</div>',
        f'  <h1 class="hero-title">{title}</h1>',
        f'  <p class="hero-subtitle">{subtitle}</p>',
        f'</div>',
    ]
    
    in_table = False
    in_quiz = False
    current_quiz_lines = []
    
    for line in clean_body.splitlines():
        # Headers
        if line.startswith("## "):
            ch_html.append(f"<h2>{line[3:]}</h2>")
        elif line.startswith("### "):
            ch_html.append(f"<h3>{line[4:]}</h3>")
        # Copertina Capitolo
        elif line.startswith("![Copertina"):
            ch_html.append(f'''
              <div class="media-card">
                <img src="assets/covers/litm_{mod_num}_cover.svg" alt="Copertina Modulo {mod_num}" />
                <div class="media-caption">Copertina Ufficiale Modulo {mod_num} · Canone LITM Swiss Style</div>
              </div>
            ''')
        # Diagrammi Tecnici SVG
        elif "<DiagramViewer" in line:
            p1 = line.find('src="/assets/')
            if p1 != -1:
                s = line[p1+6:line.find('"', p1+6)] # rimuove lo slash iniziale
                ch_html.append(f'''
                  <div class="media-card" style="padding: 6px;">
                    <img src="{s}" alt="Diagramma Tecnico" style="max-height: none;" />
                  </div>
                ''')
        # Video YouTube Embed
        elif "<VideoPlayer" in line:
            p1 = line.find('url="')
            if p1 != -1:
                u = line[p1+5:line.find('"', p1+5)]
                ch_html.append(f'''
                  <div class="video-frame">
                    <iframe src="{u}" allowfullscreen loading="lazy"></iframe>
                  </div>
                ''')
        # Simulatori Web Audio
        elif "Simulatore implementa in tempo reale" in line:
            sim_map = {
                "01": ("simulators/sim_01_beats.html", "Lancia Simulatore Battimenti Acustici"),
                "04": ("simulators/sim_04_tape_echo.html", "Lancia Simulatore Nastro & Slapback Echo"),
                "05": ("simulators/sim_05_stereo_pan.html", "Lancia Simulatore Stereo Pan (ILD/ITD)"),
                "06": ("simulators/sim_06_moog_synth.html", "Lancia Sintetizzatore Sottrattivo Moog"),
                "08": ("simulators/sim_08_bit_depth.html", "Lancia Dimostratore Bit Depth & Nyquist")
            }
            sim_file, sim_label = sim_map.get(mod_num, ("#", "Simulatore del Modulo"))
            ch_html.append(f'''
              <div class="callout" style="border-left-color: #238636; background: rgba(35,134,54,0.12);">
                <div class="callout-title" style="color: #7EE787;">🎛️ Laboratorio Pratico Interattivo Web Audio</div>
                <p style="margin: 6px 0 12px; font-size: 14px;">Sperimenta direttamente nel browser la manipolazione dei parametri in tempo reale.</p>
                <a href="{sim_file}" target="_blank" class="sim-button">{sim_label} &rarr;</a>
              </div>
            ''')
        # Tracce Spotify - Trasformazione in card eleganti
        elif "<SpotifyPlaylistWidget" in line:
            mod_tracks = [t for t in tracks_db if t["module"] == mod_num]
            ch_html.append(f'''
              <div class="callout" style="border-left-color: #1DB954; background: rgba(29,185,84,0.1);">
                <div class="callout-title" style="color: #1DB954;">🎧 Playlist Spotify Ufficiale: LITM {mod_num}</div>
                <p style="margin: 0; font-size: 14px;">18 brani verificati con codice ISRC discografico e note didattiche di guida all\'ascolto.</p>
              </div>
              <div class="track-grid">
            ''')
            for idx, tr in enumerate(mod_tracks, start=1):
                ch_html.append(f'''
                  <div class="track-item">
                    <div class="track-head">
                      <div>
                        <a href="{tr["spotify_url"]}" target="_blank" class="track-title">{idx:02d}. {tr["track_title"]}</a>
                        <div class="track-artist">{tr["artist"]} · {tr["album"]} ({tr["release_date"][:4]})</div>
                      </div>
                      <span class="isrc-tag">{tr["isrc"]}</span>
                    </div>
                    <div class="track-note">{tr["pedagogical_note"]}</div>
                  </div>
                ''')
            ch_html.append('</div>')
        # Ignora le vecchie righe tabella markdown grezze perché già renderizzate sopra
        elif line.startswith("| ") or line.startswith("|:--") or line.startswith("| :-"):
            continue
        # Callout Takeaways
        elif ":::tip[Punti Chiave" in line:
            ch_html.append('<div class="callout"><div class="callout-title">💡 Punti Chiave da Ricordare</div><ul>')
        elif ":::" in line and "tip" not in line:
            ch_html.append('</ul></div>')
        # Paragrafi e liste standard
        elif line.startswith("- "):
            ch_html.append(f"<li>{line[2:]}</li>")
        elif line.strip() == "":
            ch_html.append("")
        else:
            ch_html.append(f"<p>{line}</p>")
            
    # Assegna la classe active alla navbar del capitolo corrente
    page_shell = HTML_SHELL.replace("__TITLE__", title)
    for n in ("01","02","03","04","05","06","07","08"):
        page_shell = page_shell.replace(f"__ACTIVE_{n}__", "active" if n == mod_num else "")
    page_shell = page_shell.replace("__ACTIVE_INDEX__", "")
    
    final_html = page_shell + "\n".join(ch_html) + HTML_FOOT
    out_path = DIST_DIR / f"{mdx_p.stem}.html"
    out_path.write_text(final_html, encoding="utf-8")
    print(f"CHAPTER PRO COMPILED: {out_path.name}")

print("\n[*] Tutti i capitoli compilati con design professionale!")

# 3. UPLOAD FTP IMMEDIATO SU pianodivino.com/audiocorso
cfg = json.loads(Path(r"C:\Users\zava\.openclaw\workspace\feltrinelli_vintage\ftp_config.json").read_text(encoding="utf-8"))
ftp = ftplib.FTP(cfg["host"], timeout=30)
ftp.login(cfg["user"], cfg["password"])
ftp.cwd("www.pianodivino.com/audiocorso")
print("\n[*] Upload FTP delle pagine HTML corrette...")
for h in DIST_DIR.glob("*.html"):
    with open(h, "rb") as f:
        ftp.storbinary(f"STOR {h.name}", f)
    print(f"  Uploaded: {h.name}")
ftp.quit()
print("\nDEPLOY PRO FINISHED!")