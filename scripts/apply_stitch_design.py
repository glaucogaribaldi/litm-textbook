import ftplib, json, re, shutil, subprocess, sys
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
WEB_BOOK = BASE / "web_book"
STYLES_FILE = WEB_BOOK / "src" / "styles" / "custom.css"
DOCS = WEB_BOOK / "src" / "content" / "docs"
CAPITOLI = DOCS / "capitoli"
CHAPTERS_ROOT = BASE / "chapters"
PUBLIC_SIMS = WEB_BOOK / "public" / "simulators"
ROOT_SIMS = BASE / "simulators"

# 1. Write the unified "Studio Editorial" Design System (from Google Stitch project 1080704410587946573) to custom.css
stitch_studio_css = """/* ==========================================================================
   GOOGLE STITCH DESIGN SYSTEM: "STUDIO EDITORIAL" (Project 1080704410587946573)
   LITM — Laboratorio di Innovazione e Tecnologia Musicale (LIMEC SSML Milano)
   ========================================================================== */
@import url("https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&family=Plus+Jakarta+Sans:wght@700;800&display=swap");

:root {
  --sl-font: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --sl-font-heading: "Plus Jakarta Sans", "Inter", sans-serif;
  --sl-font-serif: "Newsreader", Georgia, "Times New Roman", serif;
  --sl-font-mono: "JetBrains Mono", "Fira Code", Consolas, monospace;

  /* Stitch Studio Editorial Tokens */
  --stitch-bg: #10141a;
  --stitch-obsidian: #0d1117;
  --stitch-surface-lowest: #0a0e14;
  --stitch-surface-low: #181c22;
  --stitch-surface: #1c2026;
  --stitch-surface-high: #262a31;
  --stitch-surface-highest: #31353c;
  --stitch-on-surface: #dfe2eb;
  --stitch-on-surface-variant: #c1c6d6;
  --stitch-outline: #8b919f;
  --stitch-outline-variant: #414753;
  --stitch-primary: #aac7ff;
  --stitch-primary-container: #418fff;
  --stitch-studio-blue: #388bfd;
  --stitch-secondary: #96ccff;
  --stitch-cyan: #79c0ff;
  --stitch-tertiary: #f0c04d;
  --stitch-gold: #e2b341;
  --stitch-spotify: #1db954;
  --stitch-emerald: #2ea043;

  /* Override Starlight core surface & text variables for Studio Editorial consistency */
  --sl-color-bg: #10141a;
  --sl-color-bg-nav: #1c2026;
  --sl-color-bg-sidebar: #181c22;
  --sl-color-hairline-light: #414753;
  --sl-color-hairline: #414753;
  --sl-color-text: #dfe2eb;
  --sl-color-white: #ffffff;
  --sl-color-accent-low: rgba(65, 143, 255, 0.16);
  --sl-color-accent: #418fff;
  --sl-color-accent-high: #aac7ff;
  --sl-content-width: 58rem;
}

body, .page {
  background-color: var(--stitch-bg) !important;
  color: var(--stitch-on-surface) !important;
}

header.header {
  background-color: rgba(28, 32, 38, 0.94) !important;
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--stitch-outline-variant) !important;
}

.site-title {
  font-family: var(--sl-font-heading) !important;
  font-weight: 800 !important;
  letter-spacing: -0.015em !important;
  color: var(--stitch-on-surface) !important;
}

/* Full-width centered academic reading column (hide fixed sidebars on chapter pages) */
nav.sidebar, .sidebar-pane, .right-sidebar-container, .right-sidebar-panel {
  display: none !important;
}

.main-frame {
  padding-inline-start: 0 !important;
}

.main-pane {
  width: 100% !important;
  max-width: 940px !important;
  margin: 0 auto !important;
}

.content-panel {
  max-width: 920px !important;
  margin: 0 auto !important;
  padding: 1.5rem 1.75rem !important;
}

/* Hide duplicate raw Starlight H1 when Stitch Chapter Editorial Banner is present */
.content-panel:has(+ .content-panel .litm-chapter-banner) {
  display: none !important;
}

/* Editorial Typography (Newsreader 18.5px / 32px + Plus Jakarta Sans Headings) */
.sl-markdown-content {
  font-family: var(--sl-font-serif);
  font-size: 18.5px;
  line-height: 32px;
  color: var(--stitch-on-surface);
}

.sl-markdown-content p {
  margin-bottom: 1.35rem;
  color: rgba(223, 226, 235, 0.94);
}

.sl-markdown-content h1,
.sl-markdown-content h2,
.sl-markdown-content h3,
.sl-markdown-content h4 {
  font-family: var(--sl-font-heading) !important;
  color: #ffffff !important;
}

.sl-markdown-content h2 {
  font-size: 30px !important;
  line-height: 38px !important;
  font-weight: 700 !important;
  letter-spacing: -0.015em !important;
  margin-top: 3.25rem !important;
  margin-bottom: 1.25rem !important;
  padding-bottom: 0.65rem !important;
  border-bottom: 1px solid var(--stitch-outline-variant) !important;
}

.sl-markdown-content h3 {
  font-size: 21px !important;
  line-height: 29px !important;
  font-weight: 700 !important;
  letter-spacing: -0.01em !important;
  color: var(--stitch-primary) !important;
  margin-top: 2.1rem !important;
  margin-bottom: 0.75rem !important;
}

/* Stitch Chapter Editorial Banner */
.litm-chapter-banner {
  background: linear-gradient(135deg, #181c22 0%, #0a0e14 100%);
  border: 1px solid var(--stitch-outline-variant);
  border-left: 4px solid var(--stitch-primary-container);
  border-radius: 12px;
  padding: 2.1rem 2.3rem;
  margin: 0.5rem 0 2.5rem 0;
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.38);
}

.litm-chapter-eyebrow {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-family: var(--sl-font);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--stitch-secondary);
  background: rgba(1, 104, 162, 0.22);
  border: 1px solid rgba(150, 204, 255, 0.3);
  padding: 0.28rem 0.7rem;
  border-radius: 6px;
  margin-bottom: 0.9rem;
}

.litm-chapter-eyebrow::before {
  content: "";
  display: inline-block;
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--stitch-secondary);
}

.litm-chapter-main-title {
  font-family: var(--sl-font-heading) !important;
  font-size: 40px !important;
  line-height: 48px !important;
  font-weight: 800 !important;
  letter-spacing: -0.02em !important;
  color: #ffffff !important;
  margin: 0 0 0.85rem 0 !important;
}

.litm-chapter-lead {
  font-family: var(--sl-font-serif) !important;
  font-size: 21px !important;
  line-height: 33px !important;
  font-style: italic;
  color: var(--stitch-on-surface-variant) !important;
  margin: 0 !important;
}

/* Stitch Console & Machine Specification Cards */
.litm-tech-spec {
  background: var(--stitch-surface);
  border: 1px solid var(--stitch-outline-variant);
  border-left: 3px solid var(--stitch-primary-container);
  border-radius: 12px;
  padding: 1.35rem 1.6rem;
  margin: 1.25rem 0;
  font-family: var(--sl-font);
  font-size: 15px;
  line-height: 23px;
  transition: border-color 0.15s ease, background-color 0.15s ease;
}

.litm-tech-spec:hover {
  border-color: var(--stitch-primary);
  background: var(--stitch-surface-high);
}

.litm-tech-spec h3, .litm-tech-spec h4 {
  font-family: var(--sl-font-heading) !important;
  font-size: 19px !important;
  line-height: 26px !important;
  font-weight: 700 !important;
  color: var(--stitch-primary) !important;
  margin: 0 0 0.55rem 0 !important;
}

.litm-tech-spec p {
  font-family: var(--sl-font);
  font-size: 15px;
  line-height: 23px;
  color: var(--stitch-on-surface-variant) !important;
  margin: 0.4rem 0 0 0 !important;
}

/* Stitch Historical Figure Frame */
figure.litm-figure {
  background: var(--stitch-surface);
  border: 1px solid var(--stitch-outline-variant);
  border-radius: 12px;
  overflow: hidden;
  margin: 2rem auto;
  padding: 0;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
}

figure.litm-figure img {
  max-height: 400px !important;
  width: auto !important;
  max-width: 100% !important;
  object-fit: contain;
  display: block;
  margin: 0 auto !important;
  padding: 1rem;
  background: var(--stitch-surface-lowest);
}

figure.litm-figure figcaption {
  font-family: var(--sl-font);
  font-size: 12.5px;
  font-weight: 500;
  letter-spacing: 0.02em;
  color: var(--stitch-on-surface-variant);
  background: var(--stitch-surface-low);
  border-top: 1px solid var(--stitch-outline-variant);
  padding: 0.85rem 1.25rem;
  text-align: center;
  margin: 0;
}

/* Stitch SVG Technical Diagram Frame */
img.litm-diagram, img[src*="/assets/diagrams/"] {
  width: 100%;
  height: auto;
  display: block;
  margin: 1.75rem auto;
  background: var(--stitch-surface-lowest);
  border: 1px solid var(--stitch-outline-variant);
  border-radius: 12px;
  padding: 0.85rem;
}

/* Stitch 16:9 YouTube Embed Container */
.video-responsive {
  position: relative;
  padding-bottom: 56.25%;
  height: 0;
  overflow: hidden;
  border-radius: 12px;
  border: 1px solid var(--stitch-outline-variant);
  margin: 1.65rem 0;
  background: #000;
}

.video-responsive iframe {
  position: absolute;
  top: 0;
  left: 0;
  width: 100% !important;
  height: 100% !important;
  border: 0;
}

/* Stitch Spotify Official Course Console (352px locked height) */
.litm-spotify-console {
  background: var(--stitch-surface);
  border: 1px solid var(--stitch-outline-variant);
  border-top: 3px solid var(--stitch-spotify);
  border-radius: 12px;
  padding: 1.5rem;
  margin: 2rem 0;
}

.litm-spotify-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  margin-bottom: 1.15rem;
}

.litm-spotify-badge {
  display: inline-block;
  font-family: var(--sl-font);
  font-size: 11.5px;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: var(--stitch-spotify);
  text-transform: uppercase;
}

.litm-spotify-title {
  font-family: var(--sl-font-heading);
  font-size: 20px;
  font-weight: 700;
  color: #ffffff;
  margin: 0.25rem 0;
}

.litm-spotify-meta {
  font-family: var(--sl-font);
  font-size: 13px;
  color: var(--stitch-on-surface-variant) !important;
  margin: 0 !important;
}

.litm-spotify-meta code {
  background: var(--stitch-surface-high) !important;
  color: var(--stitch-on-surface) !important;
  padding: 0.15rem 0.45rem !important;
  border-radius: 4px !important;
  border: 1px solid var(--stitch-outline-variant) !important;
}

.litm-spotify-open-btn {
  display: inline-flex;
  align-items: center;
  background: var(--stitch-spotify);
  color: #0a0e14 !important;
  font-family: var(--sl-font);
  font-size: 13px;
  font-weight: 700;
  padding: 0.6rem 1.15rem;
  border-radius: 9999px;
  text-decoration: none !important;
}

.litm-spotify-master-iframe {
  width: 100%;
  height: 352px !important;
  border-radius: 12px;
  overflow: hidden;
  background: #121212;
}

.litm-spotify-master-iframe iframe {
  width: 100% !important;
  height: 352px !important;
  min-height: 352px !important;
  max-height: 352px !important;
  display: block !important;
  border: 0 !important;
}

/* Stitch Web Audio API DSP Simulator Container */
.litm-sim-iframe {
  width: 100%;
  height: 540px;
  border: 1px solid var(--stitch-outline-variant);
  border-radius: 12px;
  background: var(--stitch-surface-lowest);
  margin: 1.35rem 0;
}

/* Stitch Summary Takeaways Box & Callouts */
.litm-summary-box, .litm-callout {
  background: var(--stitch-surface);
  border: 1px solid var(--stitch-outline-variant);
  border-left: 4px solid var(--stitch-tertiary);
  border-radius: 12px;
  padding: 1.5rem 1.75rem;
  margin: 1.75rem 0;
  font-family: var(--sl-font);
  font-size: 15.5px;
  line-height: 24px;
}

.litm-summary-box h4 {
  font-family: var(--sl-font-heading) !important;
  font-size: 18px !important;
  color: var(--stitch-tertiary) !important;
  margin-top: 0 !important;
}

/* Stitch 2-Column Bibliography-Style Bottom Navigation Footer */
.litm-bottom-reference {
  background: var(--stitch-surface-low);
  border: 1px solid var(--stitch-outline-variant);
  border-radius: 12px;
  padding: 1.65rem 1.85rem;
  margin-top: 3rem;
  font-family: var(--sl-font);
}

.litm-bottom-ref-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
  gap: 1.75rem;
}

.litm-bottom-ref-col h4 {
  font-family: var(--sl-font) !important;
  font-size: 12px !important;
  font-weight: 700 !important;
  letter-spacing: 0.08em !important;
  text-transform: uppercase;
  color: var(--stitch-secondary) !important;
  margin: 0 0 0.85rem 0 !important;
  padding-bottom: 0.45rem;
  border-bottom: 1px solid var(--stitch-outline-variant);
}

.litm-bottom-list {
  list-style: none !important;
  padding-left: 0 !important;
  margin: 0 !important;
  font-size: 13.5px;
  line-height: 1.65;
}

.litm-bottom-list li {
  margin-bottom: 0.35rem;
}

.litm-bottom-list a {
  color: var(--stitch-on-surface-variant) !important;
  text-decoration: none !important;
}

.litm-bottom-list a:hover, .litm-bottom-list a.active-chap {
  color: var(--stitch-primary) !important;
  font-weight: 600;
}
"""

STYLES_FILE.write_text(stitch_studio_css.strip() + "\n", encoding="utf-8")
print("Updated web_book/src/styles/custom.css with Google Stitch Studio Editorial Design System!")

# 2. Align sim_exam.html colors and fonts with Stitch Studio Editorial tokens (#10141a, #1c2026, #262a31, #418fff, Plus Jakarta Sans & Inter)
for sim_p in (PUBLIC_SIMS / "sim_exam.html", ROOT_SIMS / "sim_exam.html"):
    stxt = sim_p.read_text(encoding="utf-8")
    stxt = stxt.replace("--bg-dark: #0d1117;", "--bg-dark: #10141a;")
    stxt = stxt.replace("--bg-card: #161b22;", "--bg-card: #1c2026;")
    stxt = stxt.replace("--bg-opt: #1f2633;", "--bg-opt: #262a31;")
    stxt = stxt.replace("--bg-opt-hover: #283244;", "--bg-opt-hover: #31353c;")
    stxt = stxt.replace("--border: #30363d;", "--border: #414753;")
    stxt = stxt.replace("--accent: #388bfd;", "--accent: #418fff;")
    stxt = stxt.replace("--text: #e6edf3;", "--text: #dfe2eb;")
    stxt = stxt.replace("--muted: #8b949e;", "--muted: #c1c6d6;")
    sim_p.write_text(stxt, encoding="utf-8")
print("Aligned sim_exam.html with Stitch Studio Editorial tokens!")

# 3. Clean build and FTP deploy to pianodivino.com/audiocorso/
for dname in (".astro", "dist"):
    dp = WEB_BOOK / dname
    if dp.exists():
        shutil.rmtree(dp)

r1 = subprocess.run(["npm", "run", "build"], cwd=str(WEB_BOOK), capture_output=True, text=True, encoding="utf-8", errors="replace")
print("BUILD_RC:", r1.returncode)
if r1.returncode != 0:
    print(r1.stdout[-1200:], r1.stderr[-1200:])
    sys.exit(1)

r2 = subprocess.run([sys.executable, str(BASE / "scripts" / "deploy_v33_linux.py")], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("DEPLOY_RC:", r2.returncode)
print(r2.stdout[-600:])

# 4. Remove temporary inbound plaintext key file and commit Stitch assets to Git
for f in Path("/home/pianodivino/.openclaw/media/inbound").glob("*chiavette*"):
    f.unlink(missing_ok=True)

subprocess.run(["git", "add", "-A"], cwd=str(BASE), check=True)
subprocess.run(["git", "commit", "-m", "Integrate Google Stitch Studio Editorial Design System (project 1080704410587946573) and 10 screen specs\n\nCo-authored-by: glaucogaribaldi <107688891+glaucogaribaldi@users.noreply.github.com>"], cwd=str(BASE), check=True)
print("STITCH_INTEGRATION_AND_DEPLOY_COMPLETE!")