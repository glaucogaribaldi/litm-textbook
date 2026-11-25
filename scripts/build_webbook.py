import json, os, re
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
CHAPTERS_DIR = BASE_DIR / "chapters"
DIST_DIR = BASE_DIR / "exports" / "dist_web"
DIST_DIR.mkdir(parents=True, exist_ok=True)

tracks_db = json.loads((BASE_DIR / "databases" / "tracks.json").read_text(encoding="utf-8"))["tracks"]
videos_db = json.loads((BASE_DIR / "databases" / "videos.json").read_text(encoding="utf-8"))["videos"]
images_db = json.loads((BASE_DIR / "databases" / "images.json").read_text(encoding="utf-8"))["images"]

# Template base HTML Swiss Style (Dark mode elegante, tipografia Grotesk, griglia pulita)
HTML_HEADER = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — LITM Textbook</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
  <style>
    :root {{
      --bg: #0d1117; --surface: #161b22; --border: #30363d; --text: #c9d1d9;
      --text-bright: #ffffff; --accent: #58a6ff; --accent-hover: #79c0ff;
      --code-bg: #0b0e14; --font-sans: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif;
    }}
    body {{ margin: 0; padding: 0; background: var(--bg); color: var(--text); font-family: var(--font-sans); line-height: 1.68; font-size: 16px; }}
    nav.top-nav {{ background: var(--surface); border-bottom: 1px solid var(--border); padding: 14px 24px; display: flex; justify-content: space-between; align-items: center; position: sticky; top: 0; z-index: 100; }}
    nav.top-nav a {{ color: var(--text); text-decoration: none; margin-right: 18px; font-weight: 500; font-size: 14px; }}
    nav.top-nav a:hover, nav.top-nav a.active {{ color: var(--accent); }}
    .container {{ max-width: 900px; margin: 40px auto; padding: 0 24px; }}
    h1, h2, h3, h4 {{ color: var(--text-bright); font-weight: 700; letter-spacing: -0.5px; }}
    h1 {{ font-size: 2.4rem; margin-bottom: 8px; }}
    h2 {{ font-size: 1.6rem; border-bottom: 1px solid var(--border); padding-bottom: 8px; margin-top: 48px; }}
    h3 {{ font-size: 1.25rem; margin-top: 28px; color: var(--accent); }}
    p, li {{ font-size: 16px; color: #a5b4c4; }}
    strong {{ color: var(--text-bright); }}
    table {{ width: 100%; border-collapse: collapse; margin: 24px 0; background: var(--surface); border-radius: 6px; overflow: hidden; }}
    th, td {{ padding: 12px 14px; text-align: left; border-bottom: 1px solid var(--border); font-size: 14px; }}
    th {{ background: #21262d; color: var(--text-bright); font-weight: 600; }}
    pre, code {{ background: var(--code-bg); color: #79c0ff; font-family: "SFMono-Regular", Consolas, monospace; border-radius: 4px; }}
    pre {{ padding: 16px; overflow-x: auto; border: 1px solid var(--border); }}
    code {{ padding: 2px 6px; font-size: 14px; }}
    .badge {{ display: inline-block; padding: 4px 10px; background: rgba(88,166,255,0.15); color: var(--accent); border-radius: 20px; font-size: 12px; font-weight: 700; letter-spacing: 1px; }}
    .card {{ background: var(--surface); border: 1px solid var(--border); border-radius: 8px; padding: 20px; margin: 20px 0; }}
    .hero-img {{ width: 100%; max-height: 480px; object-fit: contain; background: #000; border-radius: 8px; border: 1px solid var(--border); margin: 20px 0; }}
    .video-container {{ position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden; margin: 20px 0; border-radius: 8px; border: 1px solid var(--border); }}
    .video-container iframe {{ position: absolute; top:0; left: 0; width: 100%; height: 100%; border: 0; }}
    footer {{ border-top: 1px solid var(--border); margin-top: 80px; padding: 30px 0; text-align: center; font-size: 13px; color: #8b949e; }}
  </style>
</head>
<body>
  <nav class="top-nav">
    <div><strong><a href="index.html" style="color:#fff; font-size:16px;">LITM TEXTBOOK</a></strong></div>
    <div>
      <a href="01-musica-tecnica-origini.html">Cap 01</a>
      <a href="02-tradizione-orale-notazione.html">Cap 02</a>
      <a href="03-nascita-registrazione-sonora.html">Cap 03</a>
      <a href="04-nastro-magnetico-studio.html">Cap 04</a>
      <a href="05-laboratorio-studio-segnale.html">Cap 05</a>
      <a href="06-strumenti-elettronici-synth-midi.html">Cap 06</a>
      <a href="07-campionamento-remix-riuso.html">Cap 07</a>
      <a href="08-audio-digitale-daw.html">Cap 08</a>
    </div>
  </nav>
  <div class="container">
"""

HTML_FOOTER = """
    <footer>
      <p>Laboratorio di Innovazione e Tecnologia Musicale (LITM) — Tecnologia e Creatività</p>
      <p>Docente: <strong>Giacomo Zavattoni</strong> · LIMEC SSML Milano · A.A. 2026/2027</p>
      <p>Edizione Digitale Certificata v1.0.0 · Generato con OpenClaw CC_GodMode</p>
    </footer>
  </div>
</body>
</html>"""

# Costruzione dell'Indice Master (index.html)
index_html = HTML_HEADER.format(title="Laboratorio di Innovazione e Tecnologia Musicale") + """
  <div style="text-align: center; margin-bottom: 40px;">
    <span class="badge">MANUALE UNIVERSITARIO DIGITALE UFFICIALE</span>
    <h1 style="font-size: 2.8rem; margin: 16px 0;">Laboratorio di Innovazione e Tecnologia Musicale</h1>
    <p style="font-size: 1.25rem; color: #8b949e; max-width: 700px; margin: auto;">Tecnologia e Creatività · Dall'acustica organologica alla DAW e all'Auto-Tune</p>
    <p style="margin-top: 12px;"><strong>Docente: Giacomo Zavattoni</strong> · LIMEC SSML Milano · A.A. 2026/2027</p>
  </div>

  <div class="card" style="background: #111722; border-color: #1f6feb;">
    <h3 style="color: #58a6ff; margin-top: 0;">Benvenuto nel Textbook LITM (Release v1.0.0)</h3>
    <p>Questo manuale didattico interattivo raccoglie la trattazione accademica, le analisi storiche, le formule elettroacustiche, le dimostrazioni multimediali e i laboratori pratici Web Audio API degli 8 Moduli ufficiali del corso.</p>
    <div style="display: flex; gap: 12px; margin-top: 16px;">
      <a href="04-nastro-magnetico-studio.html" style="background: #238636; color: #fff; padding: 10px 18px; border-radius: 6px; text-decoration: none; font-weight: bold;">Esplora Capitolo Pilota (Cap. 04: Il Nastro)</a>
      <a href="#moduli" style="background: #21262d; color: #c9d1d9; padding: 10px 18px; border-radius: 6px; text-decoration: none; font-weight: bold;">Indice dei Moduli</a>
    </div>
  </div>

  <h2 id="moduli">Indice dei Capitoli</h2>
  <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
    <div class="card">
      <span class="badge">MODULO 01</span>
      <h3><a href="01-musica-tecnica-origini.html" style="color: #fff; text-decoration: none;">1. Musica, tecnica e creatività: le origini</a></h3>
      <p>La musica come tecnologia umana: acustica, serie armonica, scale pitagoriche, temperamento e standardizzazione degli strumenti.</p>
    </div>
    <div class="card">
      <span class="badge">MODULO 02</span>
      <h3><a href="02-tradizione-orale-notazione.html" style="color: #fff; text-decoration: none;">2. Dalla tradizione orale alla notazione musicale</a></h3>
      <p>La partitura come primo codice computazionale: chironomia, neumi sangallesi, solmisazione guidoniana e stampa di Petrucci.</p>
    </div>
    <div class="card">
      <span class="badge">MODULO 03</span>
      <h3><a href="03-nascita-registrazione-sonora.html" style="color: #fff; text-decoration: none;">3. La nascita della registrazione sonora</a></h3>
      <p>Dal fonografo a cilindro al grammofono a disco: cattura meccanica, trombe acustiche e nascita dell'industria fonografica.</p>
    </div>
    <div class="card">
      <span class="badge">MODULO 04</span>
      <h3><a href="04-nastro-magnetico-studio.html" style="color: #fff; text-decoration: none;">4. Nastro magnetico, montaggio e studio di registrazione</a></h3>
      <p>Dal magnetofono a bobine al multitraccia e alle tecniche di Abbey Road: lo studio di registrazione come strumento compositivo.</p>
    </div>
    <div class="card">
      <span class="badge">MODULO 05</span>
      <h3><a href="05-laboratorio-studio-segnale.html" style="color: #fff; text-decoration: none;">5. Laboratorio in studio: ascolto, segnale e suono</a></h3>
      <p>Fisica del segnale, trasduttori microfonici, tecniche stereofoniche, elaborazione della dinamica ed equalizzazione.</p>
    </div>
    <div class="card">
      <span class="badge">MODULO 06</span>
      <h3><a href="06-strumenti-elettronici-synth-midi.html" style="color: #fff; text-decoration: none;">6. Strumenti elettronici, sintetizzatori e MIDI</a></h3>
      <p>Dagli albori elettromeccanici al sintetizzatore modulare Moog a controllo di tensione, sintesi FM e standard MIDI.</p>
    </div>
    <div class="card">
      <span class="badge">MODULO 07</span>
      <h3><a href="07-campionamento-remix-riuso.html" style="color: #fff; text-decoration: none;">7. Campionamento, remix e cultura del riuso</a></h3>
      <p>Breakbeat culture, campionatori SP-1200 e MPC: micro-chopping, time stretching, mash-up e ridefinizione dell'autorialità.</p>
    </div>
    <div class="card">
      <span class="badge">MODULO 08</span>
      <h3><a href="08-audio-digitale-daw.html" style="color: #fff; text-decoration: none;">8. Audio digitale, DAW e home studio</a></h3>
      <p>Teorema di Nyquist-Shannon, convertitori AD/DA, montaggio su DAW, democratizzazione produttiva e fenomeno Auto-Tune.</p>
    </div>
  </div>
""" + HTML_FOOTER
(DIST_DIR / "index.html").write_text(index_html, encoding="utf-8")

# Conversione Markdown -> HTML per ciascun capitolo
for mdx_path in sorted(CHAPTERS_DIR.glob("*.mdx")):
    text = mdx_path.read_text(encoding="utf-8")
    # Rimuove frontmatter per il body HTML
    body_parts = text.split("---", 2)
    body = body_parts[2] if len(body_parts) >= 3 else text
    
    # Titolo dal testo
    title_m = re.search(r"title:\s*"([^"]+)"", text)
    ch_title = title_m.group(1) if title_m else mdx_path.stem
    
    # Semplice parser MD a blocchi HTML
    html_body = []
    for line in body.splitlines():
        if line.startswith("# "):
            html_body.append(f"<h1>{line[2:]}</h1>")
        elif line.startswith("## "):
            html_body.append(f"<h2>{line[3:]}</h2>")
        elif line.startswith("### "):
            html_body.append(f"<h3>{line[4:]}</h3>")
        elif line.startswith("- "):
            html_body.append(f"<li>{line[2:]}</li>")
        elif line.startswith("!["):
            # Immagine
            alt = line[2:line.find("]")]
            src = line[line.find("(")+1:line.find(")")]
            html_body.append(f'<div style="text-align:center;"><img src="{src}" alt="{alt}" class="hero-img" /></div>')
        elif "<VideoPlayer" in line:
            url_m = re.search(r'url="([^"]+)"', line)
            if url_m:
                u = url_m.group(1)
                html_body.append(f'<div class="video-container"><iframe src="{u}" allowfullscreen></iframe></div>')
        elif "<DiagramViewer" in line:
            src_m = re.search(r'src="([^"]+)"', line)
            if src_m:
                s = src_m.group(1)
                html_body.append(f'<div style="text-align:center; margin: 24px 0;"><img src="{s}" style="width:100%; border-radius:8px; border:1px solid #30363d;" /></div>')
        elif line.strip() == "":
            html_body.append("")
        else:
            html_body.append(f"<p>{line}</p>")
            
    full_page = HTML_HEADER.format(title=ch_title) + "\n".join(html_body) + HTML_FOOTER
    out_html = DIST_DIR / f"{mdx_path.stem}.html"
    out_html.write_text(full_page, encoding="utf-8")
    print(f"WEB PAGE GENERATED: {out_html.name}")

print("\nWEB BOOK DISTRIBUTABLE COMPILATO CON SUCCESSO IN exports/dist_web/")