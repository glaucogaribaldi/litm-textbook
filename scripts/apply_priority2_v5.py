import re
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
VIDEO_MDX = BASE / "web_book" / "src" / "content" / "docs" / "videoteca.mdx"
CSS_FILE = BASE / "web_book" / "src" / "styles" / "custom.css"

# 1. Convert all 68 YouTube iframes in videoteca.mdx into Lazy Facade click-to-play cards
vtxt = VIDEO_MDX.read_text(encoding="utf-8")
yt_re = re.compile(
    r'<div class="video-responsive">\s*<iframe\s+src="https://www\.youtube-nocookie\.com/embed/([A-Za-z0-9_-]{11})(?:\?[^"]*)?"\s+title="([^"]*)"[^>]*></iframe>\s*</div>',
    re.S
)

count = 0
def repl_facade(m):
    global count
    count += 1
    vid = m.group(1)
    title = m.group(2).replace('"', '&quot;')
    return (
        f'<div class="video-responsive litm-yt-facade" data-yt-id="{vid}" data-yt-title="{title}">'
        f'<button type="button" class="litm-yt-trigger" aria-label="Riproduci video YouTube: {title}">'
        f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="Anteprima video: {title}" loading="lazy" />'
        f'<span class="litm-yt-play" aria-hidden="true"></span>'
        f'<span class="litm-yt-badge">▶ CLICCA PER AVVIARE · YOUTUBE</span>'
        f'</button></div>'
    )

if 'litm-yt-facade' not in vtxt:
    vtxt_new = yt_re.sub(repl_facade, vtxt)
    assert count == 68, f"Expected 68 YouTube embeds in videoteca.mdx, replaced {count}"
    VIDEO_MDX.write_text(vtxt_new, encoding="utf-8")
    print(f"Converted {count} YouTube embeds in videoteca.mdx to Lazy Facade cards!")
else:
    fac_count = vtxt.count('litm-yt-facade')
    print(f"videoteca.mdx already uses Lazy Facade ({fac_count} cards)")

# 2. Append v5.0 CSS rules (reading progress bar, YouTube Lazy Facade, PDF download banner, @media print)
css_txt = CSS_FILE.read_text(encoding="utf-8")
v5_marker = "/* === LITM v5.0.0: Reading Progress, YouTube Lazy Facade, PDF Banner & Print Stylesheet === */"
v5_css = f"""

{v5_marker}
.litm-read-progress {{
  position: fixed;
  top: var(--sl-nav-height, 4.25rem);
  left: 0;
  right: 0;
  height: 3px;
  background: rgba(65, 71, 83, 0.35);
  z-index: 55;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.2s ease;
}}
.litm-read-progress.is-visible {{
  opacity: 1;
}}
.litm-read-progress-fill {{
  height: 100%;
  width: 0%;
  background: linear-gradient(90deg, #418fff 0%, #96ccff 100%);
  transition: width 0.08s linear;
}}

/* YouTube Lazy Facade Cards (Videoteca) */
.video-responsive.litm-yt-facade {{
  position: relative;
  padding-bottom: 56.25%;
  height: 0;
  overflow: hidden;
  border-radius: 12px;
  background: #0a0e14;
  border: 1px solid #414753;
}}
.litm-yt-trigger {{
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  padding: 0;
  border: 0;
  background: #0a0e14;
  cursor: pointer;
  display: block;
  overflow: hidden;
}}
.litm-yt-trigger img {{
  position: absolute;
  inset: 0;
  width: 100% !important;
  height: 100% !important;
  object-fit: cover;
  filter: brightness(0.84);
  transition: transform 0.25s ease, filter 0.25s ease;
  margin: 0 !important;
  border-radius: 0 !important;
}}
.litm-yt-trigger:hover img,
.litm-yt-trigger:focus-visible img {{
  transform: scale(1.03);
  filter: brightness(0.95);
}}
.litm-yt-play {{
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 68px;
  height: 48px;
  border-radius: 14px;
  background: rgba(16, 20, 26, 0.88);
  border: 1px solid #96ccff;
  box-shadow: 0 10px 28px rgba(0, 0, 0, 0.55);
  transition: background-color 0.18s ease, transform 0.18s ease;
}}
.litm-yt-play::after {{
  content: "";
  position: absolute;
  top: 50%;
  left: 53%;
  transform: translate(-50%, -50%);
  border-style: solid;
  border-width: 10px 0 10px 18px;
  border-color: transparent transparent transparent #96ccff;
}}
.litm-yt-trigger:hover .litm-yt-play {{
  background: #418fff;
  border-color: #aac7ff;
  transform: translate(-50%, -50%) scale(1.06);
}}
.litm-yt-trigger:hover .litm-yt-play::after {{
  border-color: transparent transparent transparent #001b3e;
}}
.litm-yt-badge {{
  position: absolute;
  left: 14px;
  bottom: 14px;
  padding: 5px 11px;
  border-radius: 6px;
  background: rgba(10, 14, 20, 0.85);
  border: 1px solid rgba(150, 204, 255, 0.35);
  font-family: 'Inter', sans-serif;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.06em;
  color: #96ccff;
}}

/* PDF Download Banner (Programma) */
.litm-pdf-banner {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 1.25rem;
  background: #1c2026;
  border: 1px solid #414753;
  border-left: 4px solid #f0c04d;
  border-radius: 14px;
  padding: 1.35rem 1.5rem;
  margin: 1.5rem 0 2rem;
}}
.litm-pdf-banner-info {{
  flex: 1 1 320px;
}}
.litm-pdf-banner-info h3 {{
  margin: 0.25rem 0 0.45rem !important;
  font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
  font-size: 1.2rem !important;
  color: #ffffff !important;
}}
.litm-pdf-banner-info p {{
  margin: 0 !important;
  font-size: 0.92rem !important;
  color: #c1c6d6 !important;
}}
.litm-pdf-btn {{
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.8rem 1.25rem;
  border-radius: 10px;
  background: #f0c04d;
  color: #10141a !important;
  font-family: 'Inter', sans-serif;
  font-size: 0.9rem;
  font-weight: 700;
  text-decoration: none !important;
  white-space: nowrap;
  transition: transform 0.15s ease, background-color 0.15s ease;
}}
.litm-pdf-btn:hover {{
  background: #ffd97d;
  color: #10141a !important;
  transform: translateY(-1px);
}}

/* Clean Academic Print Stylesheet (@media print) */
@media print {{
  header,
  .litm-nav-bar,
  .litm-read-progress,
  .litm-footer-wrapper,
  .litm-spotify-console,
  .litm-sim-iframe,
  iframe,
  .video-responsive,
  audio,
  .litm-pdf-banner,
  .daw-osc-card,
  .daw-resume-bar,
  .litm-mobile-drawer {{
    display: none !important;
  }}
  :root, html, body, .page, .main-frame, .main-pane, main, .sl-markdown-content {{
    background: #ffffff !important;
    color: #111827 !important;
    font-size: 11pt !important;
    line-height: 1.55 !important;
    max-width: 100% !important;
    margin: 0 !important;
    padding: 0 !important;
  }}
  .litm-chapter-banner.litm-stitch-hero {{
    border-bottom: 2px solid #1f2937 !important;
    padding-bottom: 12pt !important;
    margin-bottom: 16pt !important;
  }}
  h1, h2, h3, h4,
  .litm-chapter-main-title,
  .litm-tech-spec h4,
  .litm-glossary-card strong {{
    color: #0f172a !important;
    page-break-after: avoid;
    break-after: avoid;
  }}
  p, li, figcaption, .litm-chapter-lead {{
    color: #1f2937 !important;
  }}
  .litm-callout,
  .litm-tech-spec,
  .litm-diagram-card,
  .litm-listening-card,
  .litm-step-card,
  .litm-glossary-card,
  .litm-summary-box,
  .litm-figure {{
    background: #f8fafc !important;
    border: 1px solid #cbd5e1 !important;
    color: #111827 !important;
    box-shadow: none !important;
    page-break-inside: avoid;
    break-inside: avoid;
  }}
  .litm-sec-kicker, .litm-chapter-eyebrow, .litm-meta-chip, .litm-cue-time {{
    color: #1d4ed8 !important;
    background: #eff6ff !important;
    border-color: #bfdbfe !important;
  }}
  img {{
    max-height: 320px !important;
    page-break-inside: avoid;
  }}
  a {{
    color: #1d4ed8 !important;
    text-decoration: underline !important;
  }}
}}
"""

if v5_marker not in css_txt:
    CSS_FILE.write_text(css_txt + v5_css, encoding="utf-8")
    print("Appended v5.0 CSS (reading progress, YouTube Lazy Facade, PDF banner, @media print)!")
else:
    print("v5.0 CSS already present")
