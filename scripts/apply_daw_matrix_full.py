import re
import shutil
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
WEB_BOOK = BASE / "web_book"
DOCS = WEB_BOOK / "src" / "content" / "docs"
PUBLIC_SIMS = WEB_BOOK / "public" / "simulators"
ROOT_SIMS = BASE / "simulators"

# 1. Add uniform Ableton & Tactile DAW editorial banners to auxiliary pages that don't have one yet
AUX_BANNERS = {
    "programma.mdx": (
        "PROGRAMMA UFFICIALE LIMEC SSML · A.A. 2026/2027",
        "Il Percorso del Laboratorio",
        "Struttura didattica degli otto moduli, obiettivi formativi, testo trasversale di Rick Rubin e modalità della prova d'esame."
    ),
    "simulatori.mdx": (
        "LABORATORIO ELETTROACUSTICO VIRTUALE · 8 BANCHI DSP",
        "Simulatori Interattivi Web Audio API",
        "Otto moduli DSP interattivi eseguibili in tempo reale nel browser per sperimentare acustica, sintesi, nastro magnetico, campionamento e audio digitale."
    ),
    "discografia.mdx": (
        "ANTOLOGIA DISCOGRAFICA UFFICIALE · 144 BRANI CERTIFICATI ISRC",
        "Le 8 Playlist Ufficiali Spotify del Corso",
        "Tutte le playlist ufficiali LITM 01–LITM 08 curate dal Prof. Giacomo Zavattoni con player Spotify integrato e accesso diretto."
    ),
    "videoteca.mdx": (
        "ARCHIVIO AUDIOVISIVO CERTIFICATO · 68 DOCUMENTI VERIFICATI",
        "Videoteca d'Archivio del Laboratorio",
        "Dimostrazioni storiche, restauri organologici del Metropolitan Museum e dello Smithsonian, sessioni in studio e lezioni d'archivio."
    ),
}

for fname, (eyebrow, title, lead) in AUX_BANNERS.items():
    p = DOCS / fname
    txt = p.read_text(encoding="utf-8")
    if 'class="litm-chapter-banner"' not in txt:
        parts = txt.split("---", 2)
        fm, body = parts[1], parts[2].lstrip()
        banner = (
            '<div class="litm-chapter-banner">\n'
            '<div class="litm-chapter-banner-text">\n'
            f'<span class="litm-chapter-eyebrow">{eyebrow}</span>\n'
            f'<h1 class="litm-chapter-main-title">{title}</h1>\n'
            f'<p class="litm-chapter-lead">{lead}</p>\n'
            '</div>\n'
            '</div>\n\n'
        )
        p.write_text(f"---{fm}---\n\n{banner}{body}", encoding="utf-8")
        print(f"  [BANNER ADDED] {fname}")

# 2. Harmonize CSS of all 8 Web Audio API simulators (sim_01..sim_08) while preserving 100% of HTML structure & JS DSP logic
SIM_UNIFIED_STYLE = """  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap" rel="stylesheet" />
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      padding: 20px;
      font-family: "Inter", -apple-system, BlinkMacSystemFont, sans-serif;
      background: #10141a;
      color: #dfe2eb;
      line-height: 1.55;
    }
    .card, .panel, .container {
      background: #1c2026 !important;
      border: 1px solid #414753 !important;
      border-top: 3px solid #418fff !important;
      border-radius: 14px !important;
      padding: 22px 24px !important;
      max-width: 760px !important;
      margin: 0 auto !important;
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.35);
    }
    h1, h2, h3 {
      font-family: "Plus Jakarta Sans", "Inter", sans-serif !important;
      color: #ffffff !important;
      margin-top: 0 !important;
      letter-spacing: -0.015em;
    }
    p, label {
      color: #c1c6d6 !important;
      font-size: 14.5px;
    }
    .val, .value, span[id*="Val"], span[id*="val"], output {
      color: #96ccff !important;
      font-weight: 700 !important;
      font-variant-numeric: tabular-nums;
    }
    input[type="range"] {
      width: 100%;
      accent-color: #418fff;
      cursor: pointer;
      margin: 8px 0 14px 0;
    }
    button {
      font-family: "Inter", sans-serif !important;
      background: #418fff !important;
      color: #001b3e !important;
      border: 1px solid #418fff !important;
      padding: 10px 18px !important;
      border-radius: 10px !important;
      cursor: pointer !important;
      font-weight: 700 !important;
      font-size: 14px !important;
      transition: all 0.15s ease;
    }
    button:hover {
      background: #aac7ff !important;
      border-color: #aac7ff !important;
    }
    button.pad, .pad-btn, .note-btn, .key-btn {
      background: #262a31 !important;
      color: #dfe2eb !important;
      border: 1px solid #414753 !important;
    }
    button.pad:hover, .pad-btn:hover, .note-btn:hover, .key-btn:hover,
    button.pad.active, .pad-btn.active {
      background: rgba(65, 143, 255, 0.24) !important;
      border-color: #96ccff !important;
      color: #ffffff !important;
    }
    canvas {
      background: #0a0e14 !important;
      border: 1px solid #414753 !important;
      border-radius: 10px !important;
      max-width: 100%;
    }
  </style>"""

for sim_p in sorted(PUBLIC_SIMS.glob("sim_0*.html")):
    txt = sim_p.read_text(encoding="utf-8")
    # Remove any previous injected Google fonts block to keep idempotent
    txt = re.sub(r'\s*<link[^>]*fonts\.googleapis\.com[^>]*>\s*', "\n", txt)
    txt = re.sub(r'\s*<link[^>]*fonts\.gstatic\.com[^>]*>\s*', "\n", txt)
    if "/* DAW_MATRIX_OVERRIDES */" not in txt:
        override_block = SIM_UNIFIED_STYLE.replace("<style>", "<style>\n    /* DAW_MATRIX_OVERRIDES */")
        txt = txt.replace("</head>", override_block + "\n</head>")
        sim_p.write_text(txt, encoding="utf-8")
        (ROOT_SIMS / sim_p.name).write_text(txt, encoding="utf-8")
        print(f"  [SIM HARMONIZED] {sim_p.name}")

# 3. Also load Plus Jakarta Sans + Inter in sim_exam.html and polish primary button colors to match Stitch
exam_p = PUBLIC_SIMS / "sim_exam.html"
etxt = exam_p.read_text(encoding="utf-8")
if "Plus+Jakarta+Sans" not in etxt:
    fonts_link = (
        '  <link rel="preconnect" href="https://fonts.googleapis.com" />\n'
        '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />\n'
        '  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@700;800&display=swap" rel="stylesheet" />\n'
    )
    etxt = etxt.replace("<style>", fonts_link + "  <style>")
    etxt = etxt.replace(
        'font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, sans-serif;',
        'font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;'
    )
    etxt = etxt.replace(
        "button.btn-primary {\n      background: var(--accent);\n      color: #ffffff;\n    }",
        "button.btn-primary {\n      background: #418fff;\n      color: #001b3e;\n    }"
    )
    etxt = etxt.replace(
        "button.btn-primary:hover {\n      background: #58a6ff;\n    }",
        "button.btn-primary:hover {\n      background: #aac7ff;\n    }"
    )
    exam_p.write_text(etxt, encoding="utf-8")
    (ROOT_SIMS / "sim_exam.html").write_text(etxt, encoding="utf-8")
    print("  [SIM HARMONIZED] sim_exam.html")

# Purge .astro and dist caches so Astro compiles fresh
for dname in (".astro", "dist"):
    dp = WEB_BOOK / dname
    if dp.exists():
        shutil.rmtree(dp)
        print(f"  [PURGED] web_book/{dname}")
