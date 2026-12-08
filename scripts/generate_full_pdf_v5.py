import re
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
DIST = BASE / "web_book" / "dist"
PUBLIC = BASE / "web_book" / "public"
OUT_PDF = PUBLIC / "pdf" / "LITM_Manuale_Completo_v5.pdf"
OUT_PDF.parent.mkdir(parents=True, exist_ok=True)

CHAPTERS = [
    ("01", "01-musica-tecnica-origini", "Musica, tecnica e creatività: le origini"),
    ("02", "02-tradizione-orale-notazione", "Dalla tradizione orale alla notazione musicale"),
    ("03", "03-nascita-registrazione-sonora", "La nascita della registrazione sonora"),
    ("04", "04-nastro-magnetico-studio", "Nastro magnetico, montaggio e studio di registrazione"),
    ("05", "05-laboratorio-studio-segnale", "Laboratorio in studio: ascolto, segnale e costruzione del suono"),
    ("06", "06-strumenti-elettronici-synth-midi", "Strumenti elettronici, sintetizzatori e MIDI"),
    ("07", "07-campionamento-remix-riuso", "Campionamento, remix e cultura del riuso"),
    ("08", "08-audio-digitale-daw", "Audio digitale, DAW e home studio"),
]

def extract_markdown_content(html_path: Path) -> str:
    txt = html_path.read_text(encoding="utf-8")
    m = re.search(r'<div class="sl-markdown-content"[^>]*>(.*)<footer>', txt, re.S)
    if not m:
        m = re.search(r'<div class="sl-markdown-content"[^>]*>(.*)</main>', txt, re.S)
    assert m, f"Could not extract markdown content from {html_path}"
    body = m.group(1)
    # Remove trailing wrapper closing divs if footer wasn't directly adjacent
    body = re.sub(r'<div class="litm-footer-wrapper".*$', '', body, flags=re.S)
    # Remove Starlight heading anchor links (#)
    body = re.sub(r'<a class="sl-anchor-link"[^>]*>.*?</a>', '', body, flags=re.S)
    # Replace Spotify consoles with compact printable note
    body = re.sub(
        r'<div class="litm-spotify-console">.*?</div>\s*</div>\s*</div>',
        '<div class="pdf-media-note"><strong>🎧 Playlist Spotify Ufficiale del Capitolo (18 brani ISRC):</strong> Ascolta la playlist integrata online su <em>pianodivino.com/audiocorso/discografia/</em></div>',
        body,
        flags=re.S,
    )
    # Replace remaining iframes (YouTube / Simulators) cleanly
    body = re.sub(
        r'<div class="video-responsive"[^>]*>.*?</div>',
        '<div class="pdf-media-note"><strong>▶ Documento Video YouTube:</strong> Riproducibile nella versione web interattiva su <em>pianodivino.com/audiocorso/videoteca/</em></div>',
        body,
        flags=re.S,
    )
    body = re.sub(
        r'<iframe[^>]*src="[^"]*/simulators/([^"]+)"[^>]*>.*?</iframe>',
        r'<div class="pdf-media-note"><strong>🎛️ Laboratorio DSP Interattivo Web Audio API:</strong> Avvia il simulatore interattivo online su <em>pianodivino.com/audiocorso/simulators/\1</em></div>',
        body,
        flags=re.S,
    )
    body = re.sub(r'<iframe[^>]*>.*?</iframe>', '', body, flags=re.S)
    # Replace audio tags with note
    body = re.sub(
        r'<audio[^>]*>.*?</audio>',
        '<div class="pdf-media-note"><strong>🔊 Clip Audio di Laboratorio (.wav):</strong> Ascoltabile direttamente nel browser su <em>pianodivino.com/audiocorso/</em></div>',
        body,
        flags=re.S,
    )
    # Remove Material Symbols span glyphs that might show raw text ligatures offline
    body = re.sub(r'<span class="material-symbols-outlined[^"]*"[^>]*>[^<]*</span>', '', body)
    # Rewrite local asset URLs to absolute file:// paths for Playwright
    body = body.replace('src="/audiocorso/assets/', f'src="file://{PUBLIC}/assets/')
    body = body.replace('href="/audiocorso/', 'href="https://www.pianodivino.com/audiocorso/')
    return body

toc_items = "\n".join(
    f'<li><span class="toc-num">Capitolo {num}</span><span class="toc-title">{title}</span></li>'
    for num, _, title in CHAPTERS
)

sections_html = []
for num, slug, title in CHAPTERS:
    sec = extract_markdown_content(DIST / "capitoli" / slug / "index.html")
    sections_html.append(f'<section class="pdf-chapter">{sec}</section>')

bib_sec = extract_markdown_content(DIST / "bibliografia" / "index.html")
sections_html.append(f'<section class="pdf-chapter">{bib_sec}</section>')

full_html = f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8" />
<title>LITM — Tecnologia e Creatività (Manuale Universitario v5.0)</title>
<style>
  @page {{
    size: A4;
    margin: 18mm 17mm 20mm 17mm;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: 10.5pt;
    line-height: 1.56;
    color: #1a202c;
    margin: 0;
    padding: 0;
    background: #ffffff;
  }}
  h1, h2, h3, h4, .litm-chapter-eyebrow, .litm-sec-kicker, .litm-meta-chip, .toc-num, .pdf-cover-meta, .litm-cue-time, .litm-step-num, .litm-hw-year, .litm-diagram-head {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  }}
  /* Cover Page */
  .pdf-cover {{
    min-height: 252mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 18mm 10mm;
    border: 2px solid #0f172a;
    border-radius: 6px;
    page-break-after: always;
  }}
  .pdf-cover-top {{
    font-size: 9.5pt;
    font-weight: 700;
    letter-spacing: 0.14em;
    color: #1d4ed8;
    text-transform: uppercase;
    border-bottom: 1.5px solid #cbd5e1;
    padding-bottom: 10px;
  }}
  .pdf-cover-title {{
    font-size: 28pt;
    line-height: 1.15;
    font-weight: 800;
    color: #0f172a;
    margin: 26mm 0 10mm 0;
  }}
  .pdf-cover-sub {{
    font-size: 13.5pt;
    line-height: 1.5;
    font-style: italic;
    color: #334155;
    margin-bottom: 16mm;
  }}
  .pdf-cover-meta {{
    background: #f8fafc;
    border-left: 4px solid #1d4ed8;
    padding: 14px 18px;
    font-size: 10pt;
    line-height: 1.65;
    color: #1e293b;
  }}
  .pdf-cover-footer {{
    font-size: 9pt;
    color: #475569;
    border-top: 1px solid #cbd5e1;
    padding-top: 10px;
    display: flex;
    justify-content: space-between;
  }}
  /* TOC */
  .pdf-toc {{
    page-break-after: always;
    padding-top: 6mm;
  }}
  .pdf-toc h2 {{
    font-size: 18pt;
    color: #0f172a;
    border-bottom: 2px solid #1d4ed8;
    padding-bottom: 6px;
    margin-bottom: 16px;
  }}
  .pdf-toc ul {{
    list-style: none;
    padding: 0;
    margin: 0;
  }}
  .pdf-toc li {{
    display: flex;
    gap: 14px;
    padding: 10px 0;
    border-bottom: 1px solid #e2e8f0;
    font-size: 11pt;
  }}
  .toc-num {{
    font-weight: 800;
    color: #1d4ed8;
    min-width: 92px;
  }}
  .toc-title {{
    font-weight: 600;
    color: #0f172a;
  }}
  /* Chapters */
  .pdf-chapter {{
    page-break-before: always;
  }}
  .litm-chapter-banner.litm-stitch-hero {{
    border-bottom: 2px solid #0f172a;
    padding-bottom: 10pt;
    margin-bottom: 14pt;
  }}
  .litm-chapter-eyebrow, .litm-sec-kicker {{
    font-size: 8pt;
    font-weight: 800;
    letter-spacing: 0.1em;
    color: #1d4ed8;
    text-transform: uppercase;
    display: block;
    margin-bottom: 3pt;
  }}
  .litm-chapter-main-title {{
    font-size: 20pt;
    line-height: 1.18;
    font-weight: 800;
    color: #0f172a;
    margin: 2pt 0 6pt 0;
  }}
  .litm-chapter-lead {{
    font-size: 11pt;
    font-style: italic;
    color: #334155;
    margin: 0 0 8pt 0;
  }}
  .litm-hero-chips {{
    display: flex;
    flex-wrap: wrap;
    gap: 6pt;
  }}
  .litm-meta-chip {{
    font-size: 8pt;
    font-weight: 600;
    background: #eff6ff;
    color: #1e40af;
    border: 1px solid #bfdbfe;
    border-radius: 999px;
    padding: 2pt 7pt;
  }}
  h2 {{
    font-size: 13.5pt;
    color: #0f172a;
    margin: 14pt 0 6pt 0;
    padding-bottom: 3pt;
    border-bottom: 1px solid #cbd5e1;
    page-break-after: avoid;
  }}
  h3, h4 {{
    font-size: 11pt;
    color: #1e293b;
    margin: 10pt 0 4pt 0;
    page-break-after: avoid;
  }}
  p {{ margin: 0 0 7pt 0; text-align: justify; }}
  ul, ol {{ margin: 4pt 0 8pt 0; padding-left: 18pt; }}
  li {{ margin-bottom: 3pt; }}
  .litm-callout, .pdf-media-note, .litm-summary-box {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-left: 3.5px solid #1d4ed8;
    border-radius: 5px;
    padding: 8pt 10pt;
    margin: 8pt 0;
    font-size: 9.5pt;
    page-break-inside: avoid;
  }}
  .litm-figure, .litm-diagram-card {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 8pt;
    margin: 10pt 0;
    text-align: center;
    page-break-inside: avoid;
  }}
  .litm-diagram-head {{
    display: flex;
    justify-content: space-between;
    font-size: 8.5pt;
    font-weight: 700;
    color: #1d4ed8;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 4pt;
    margin-bottom: 6pt;
    text-align: left;
  }}
  .litm-figure img, .litm-diagram-card img {{
    max-width: 100%;
    max-height: 225px;
    width: auto;
    height: auto;
    display: block;
    margin: 0 auto;
    background: #0f172a;
    border-radius: 4px;
    padding: 4px;
  }}
  .litm-figure figcaption {{
    font-size: 8.5pt;
    color: #475569;
    margin-top: 5pt;
    font-style: italic;
  }}
  .litm-hardware-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8pt;
    margin: 8pt 0;
    page-break-inside: avoid;
  }}
  .litm-tech-spec {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-top: 3px solid #1d4ed8;
    border-radius: 5px;
    padding: 7pt 9pt;
    font-size: 9pt;
    page-break-inside: avoid;
    margin-bottom: 7pt;
  }}
  .litm-hw-year {{
    display: inline-block;
    font-size: 7.5pt;
    font-weight: 800;
    color: #1d4ed8;
    background: #eff6ff;
    padding: 1pt 5pt;
    border-radius: 4px;
    margin-bottom: 3pt;
  }}
  .litm-listening-list {{
    display: flex;
    flex-direction: column;
    gap: 7pt;
    margin: 8pt 0;
  }}
  .litm-listening-card {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    padding: 7pt 9pt;
    font-size: 9.2pt;
    page-break-inside: avoid;
  }}
  .litm-cue-row {{
    display: flex;
    gap: 7pt;
    margin: 3.5pt 0;
    align-items: baseline;
  }}
  .litm-cue-time {{
    font-size: 8pt;
    font-weight: 800;
    color: #1d4ed8;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-radius: 4px;
    padding: 1pt 5pt;
    white-space: nowrap;
  }}
  .litm-steps-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 7pt;
    margin: 8pt 0;
    page-break-inside: avoid;
  }}
  .litm-step-card, .litm-glossary-card {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    padding: 7pt 9pt;
    font-size: 9pt;
    page-break-inside: avoid;
  }}
  .litm-step-num {{
    display: block;
    font-size: 7.5pt;
    font-weight: 800;
    color: #1d4ed8;
    margin-bottom: 2pt;
  }}
  .litm-glossary-grid {{
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 7pt;
    margin: 8pt 0;
  }}
  a {{ color: #1d4ed8; text-decoration: none; }}
  code {{
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 8.5pt;
    background: #f1f5f9;
    padding: 1pt 3pt;
    border-radius: 3px;
  }}
</style>
</head>
<body>
  <section class="pdf-cover">
    <div class="pdf-cover-top">LIMEC SSML MILANO · ANNO ACCADEMICO 2026/2027 · EDIZIONE DEFINITIVA v5.0</div>
    <div>
      <h1 class="pdf-cover-title">Laboratorio di Innovazione e Tecnologia Musicale (LITM)</h1>
      <p class="pdf-cover-sub">Tecnologia e Creatività: dai flauti paleolitici alla registrazione, ai sintetizzatori, al campionamento e alle DAW contemporanee.</p>
      <div class="pdf-cover-meta">
        <strong>Docente:</strong> Prof. Giacomo Zavattoni<br/>
        <strong>Corso:</strong> II Anno · 30 Ore · LIMEC SSML Milano<br/>
        <strong>Edizione Web Interattiva (Simulatori DSP, Spotify, Videoteca, Esame):</strong><br/>
        https://www.pianodivino.com/audiocorso/
      </div>
    </div>
    <div class="pdf-cover-footer">
      <span>8 Capitoli · 16 Diagrammi · 24 Guide all'Ascolto · Bibliografia Completa</span>
      <span>Release v5.0.0 · 2026</span>
    </div>
  </section>

  <section class="pdf-toc">
    <h2>Indice del Volume</h2>
    <ul>
      {toc_items}
      <li><span class="toc-num">Appendice</span><span class="toc-title">Bibliografia Generale, Fonti e Brevetti Storici (32 Riferimenti)</span></li>
    </ul>
    <div class="pdf-media-note" style="margin-top:18pt;">
      <strong>Risorse Digitali Collegate:</strong> Tutti i simulatori Web Audio API, le 8 playlist ufficiali Spotify (144 brani ISRC), i 68 video d'archivio e il simulatore ufficiale della prova d'esame (120 quesiti) sono accessibili liberamente su <strong>https://www.pianodivino.com/audiocorso/</strong>.
    </div>
  </section>

  {''.join(sections_html)}
</body>
</html>"""

tmp_html = BASE / "reports" / "LITM_Manuale_Completo_v5_print.html"
tmp_html.write_text(full_html, encoding="utf-8")

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, executable_path="/usr/bin/google-chrome-stable")
    page = b.new_page()
    page.goto(f"file://{tmp_html}", wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(800)
    page.pdf(
        path=str(OUT_PDF),
        format="A4",
        print_background=True,
        display_header_footer=True,
        header_template='<div style="font-size:7.5pt;color:#64748b;width:100%;text-align:right;padding:0 17mm;font-family:sans-serif;">LITM — Tecnologia e Creatività · Prof. Giacomo Zavattoni (LIMEC SSML Milano)</div>',
        footer_template='<div style="font-size:8pt;color:#64748b;width:100%;display:flex;justify-content:space-between;padding:0 17mm;font-family:sans-serif;"><span>pianodivino.com/audiocorso</span><span>Pagina <span class="pageNumber"></span> di <span class="totalPages"></span></span></div>',
        margin={"top": "20mm", "bottom": "20mm", "left": "16mm", "right": "16mm"},
    )
    b.close()

print(f"GENERATED FULL PDF v5.0: {OUT_PDF} ({OUT_PDF.stat().st_size / 1024:.1f} KB)")
