import shutil
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
WEB_BOOK = BASE_DIR / "web_book"
SRC_ASSETS = WEB_BOOK / "src" / "assets"
PUBLIC_DIR = WEB_BOOK / "public"
STYLES_DIR = WEB_BOOK / "src" / "styles"

SRC_ASSETS.mkdir(parents=True, exist_ok=True)
PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
STYLES_DIR.mkdir(parents=True, exist_ok=True)

# 1. Logo SVG
logo_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" width="40" height="40">
  <rect width="40" height="40" rx="8" fill="#1f6feb"/>
  <path d="M 10 28 L 10 12 L 14 12 L 14 24 L 20 24 L 20 28 Z" fill="#ffffff"/>
  <circle cx="28" cy="16" r="4" fill="#58a6ff"/>
  <line x1="28" y1="20" x2="28" y2="28" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>
</svg>"""
(SRC_ASSETS / "logo-litm.svg").write_text(logo_svg, encoding="utf-8")

# 2. Custom CSS per finitura accademica superiore
custom_css = """
:root {
  --sl-color-accent-low: #13233a;
  --sl-color-accent: #388bfd;
  --sl-color-accent-high: #79c0ff;
  --sl-font: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --sl-font-serif: "Newsreader", Charter, Georgia, serif;
}

/* Corpo del testo tipografico universitario */
.sl-markdown-content {
  font-family: var(--sl-font-serif);
  font-size: 1.15rem;
  line-height: 1.82;
  color: #c9d1d9;
}

.sl-markdown-content h1,
.sl-markdown-content h2,
.sl-markdown-content h3,
.sl-markdown-content h4 {
  font-family: var(--sl-font);
  letter-spacing: -0.02em;
  font-weight: 700;
}

/* Video e iframe responsive puliti */
.video-responsive {
  position: relative;
  padding-bottom: 56.25%;
  height: 0;
  overflow: hidden;
  border-radius: 12px;
  margin: 1.8rem 0;
  border: 1px solid var(--sl-color-gray-5);
  background: #000;
}
.video-responsive iframe {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  border: 0;
}

/* Player Spotify Embed curato */
.spotify-embed-card {
  border-radius: 14px;
  overflow: hidden;
  margin: 1.6rem 0;
  border: 1px solid rgba(29, 185, 84, 0.3);
  background: #000;
  box-shadow: 0 4px 20px rgba(0,0,0,0.4);
}

/* Card Traccia Canone didattico */
.track-academic-card {
  background: var(--sl-color-gray-6);
  border: 1px solid var(--sl-color-gray-5);
  border-radius: 10px;
  padding: 1rem 1.25rem;
  margin-bottom: 0.85rem;
  font-family: var(--sl-font);
}
.track-academic-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 0.75rem;
}
.track-academic-title {
  font-weight: 700;
  color: var(--sl-color-white);
  font-size: 1.05rem;
  text-decoration: none;
}
.track-academic-title:hover {
  color: var(--sl-color-accent-high);
}
.track-academic-artist {
  color: var(--sl-color-accent);
  font-size: 0.9rem;
  font-weight: 500;
  margin-top: 0.2rem;
}
.track-academic-note {
  font-family: var(--sl-font-serif);
  font-size: 0.95rem;
  color: #a5b4c4;
  margin-top: 0.5rem;
  line-height: 1.5;
  font-style: italic;
}
"""
(STYLES_DIR / "custom.css").write_text(custom_css, encoding="utf-8")

# 3. Copia asset statici in public/
assets_src = BASE_DIR / "assets"
assets_dst = PUBLIC_DIR / "assets"
if assets_dst.exists():
    shutil.rmtree(assets_dst)
shutil.copytree(assets_src, assets_dst)

sims_src = BASE_DIR / "simulators"
sims_dst = PUBLIC_DIR / "simulators"
if sims_dst.exists():
    shutil.rmtree(sims_dst)
shutil.copytree(sims_src, sims_dst)

pdf_src = BASE_DIR / "exports" / "pdf"
pdf_dst = PUBLIC_DIR / "pdf"
if pdf_dst.exists():
    shutil.rmtree(pdf_dst)
shutil.copytree(pdf_src, pdf_dst)

print("Starlight structure, styles and static assets synchronized in web_book!")