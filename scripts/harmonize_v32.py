import ftplib, json, re, shutil
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DOCS_DIR = BASE_DIR / "web_book" / "src" / "content" / "docs"
CAPITOLI_DIR = DOCS_DIR / "capitoli"
CHAPTERS_ROOT = BASE_DIR / "chapters"
STYLES_FILE = BASE_DIR / "web_book" / "src" / "styles" / "custom.css"

for ch_file in sorted(CAPITOLI_DIR.glob("*.mdx")):
    mod_num = ch_file.stem[:2]
    txt = ch_file.read_text(encoding="utf-8")
    parts = txt.split("---", 2)
    fm = parts[1]
    body = parts[2]

    # Estrai title e description dal frontmatter per costruire l'Header Editoriale di Capitolo
    m_title = re.search(r'title:\s*"([^"]+)"', fm)
    m_desc = re.search(r'description:\s*"([^"]+)"', fm)
    full_title = m_title.group(1) if m_title else ch_file.stem
    # Separa "Capitolo XX — Titolo" in "CAPITOLO XX" e "Titolo"
    if "—" in full_title:
        cap_label, clean_title = [x.strip() for x in full_title.split("—", 1)]
    else:
        cap_label, clean_title = f"Capitolo {mod_num}", full_title
    desc_text = m_desc.group(1) if m_desc else ""

    # Rimuovi eventuale vecchio header editoriale e il vecchio quadrato gigante litm_XX_cover.svg sotto ## 1.
    body = re.sub(r'<div class="litm-chapter-banner">[\s\S]*?</div>\s*</div>\s*', "", body)
    body = re.sub(r'<div style="text-align: center; margin: [0-9.]+rem 0;"><img src="/audiocorso/assets/covers/litm_\d+_cover\.svg"[^>]*/></div>\s*', "", body)

    # Converti tutte le immagini markdown ![Didascalia](/audiocorso/assets/slide-media/...) in <figure class="litm-figure"><img .../><figcaption>Didascalia</figcaption></figure>
    def md_img_to_figure(m):
        alt = m.group(1).strip().replace('"', "&quot;")
        src = m.group(2).strip()
        return f'<figure class="litm-figure"><img src="{src}" alt="{alt}" loading="lazy" /><figcaption>{alt}</figcaption></figure>'

    body = re.sub(r"!\[([^\]]+)\]\((/audiocorso/assets/slide-media/[^\)]+)\)", md_img_to_figure, body)

    # Crea il nuovo Banner Editoriale di Apertura Capitolo (sobrio, universitario, con numero capitolo, titolo, sottotitolo e miniatura discreta)
    banner_html = (
        f'<div class="litm-chapter-banner">'
        f'<div class="litm-chapter-banner-text">'
        f'<span class="litm-chapter-eyebrow">{cap_label.upper()} · LABORATORIO LITM</span>'
        f'<h1 class="litm-chapter-main-title">{clean_title}</h1>'
        f'<p class="litm-chapter-lead">{desc_text}</p>'
        f'</div>'
        f'</div>\n\n'
    )

    new_txt = f"---{fm}---\n\n{banner_html}{body.lstrip()}"
    ch_file.write_text(new_txt, encoding="utf-8")
    (CHAPTERS_ROOT / ch_file.name).write_text(new_txt, encoding="utf-8")
    print(f"  [{mod_num}] Harmonized chapter banner & image figures in {ch_file.name}")

# Aggiorniamo custom.css per:
# - Nascondere il vecchio H1 automatico di Starlight (.content-panel:first-of-type h1#_top) così appare solo il nostro elegante Banner Editoriale di Capitolo!
# - Stilizzare le nuove figure (.litm-figure) e le intestazioni di sezione (h2, h3)
css = STYLES_FILE.read_text(encoding="utf-8")
harmonized_css = """
/* ==========================================================================
   HARMONIZED CHAPTER HEADER & FIGURE STYLING v3.2.0
   ========================================================================== */

/* Nascondi il titolo standard grezzo di Starlight quando è presente il nostro banner di capitolo */
.content-panel:has(+ .content-panel .litm-chapter-banner) {
  display: none !important;
}

.litm-chapter-banner {
  background: linear-gradient(135deg, rgba(20, 29, 43, 0.95) 0%, rgba(13, 18, 28, 0.98) 100%);
  border: 1px solid rgba(121, 192, 255, 0.22);
  border-left: 5px solid #388bfd;
  border-radius: 14px;
  padding: 1.85rem 2.1rem;
  margin: 0.5rem 0 2.5rem 0;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
}

.litm-chapter-eyebrow {
  display: inline-block;
  font-family: var(--sl-font);
  font-size: 0.76rem;
  font-weight: 800;
  letter-spacing: 0.1em;
  color: #58a6ff;
  text-transform: uppercase;
  margin-bottom: 0.45rem;
}

.litm-chapter-main-title {
  font-family: var(--sl-font) !important;
  font-size: 2.1rem !important;
  font-weight: 800 !important;
  line-height: 1.22 !important;
  color: #ffffff !important;
  margin: 0 0 0.65rem 0 !important;
  letter-spacing: -0.025em !important;
}

.litm-chapter-lead {
  font-family: var(--sl-font-serif) !important;
  font-size: 1.15rem !important;
  font-style: italic;
  line-height: 1.55 !important;
  color: #a5b4c4 !important;
  margin: 0 !important;
}

/* Intestazioni di sezione (H2) più pulite ed editoriali */
.sl-markdown-content h2 {
  font-family: var(--sl-font) !important;
  font-size: 1.48rem !important;
  font-weight: 700 !important;
  color: #f0f6fc !important;
  margin-top: 2.8rem !important;
  margin-bottom: 1.1rem !important;
  padding-bottom: 0.5rem !important;
  border-bottom: 1px solid rgba(121, 192, 255, 0.18) !important;
}

/* Cornici uniformi per tutte le immagini storiche con didascalia */
figure.litm-figure {
  background: rgba(17, 23, 34, 0.85);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  padding: 1rem;
  margin: 1.85rem auto;
  text-align: center;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3);
}

figure.litm-figure img {
  max-height: 400px !important;
  width: auto !important;
  max-width: 100% !important;
  object-fit: contain;
  border-radius: 8px;
  margin: 0 auto !important;
  display: block;
}

figure.litm-figure figcaption {
  font-family: var(--sl-font);
  font-size: 0.84rem;
  color: #8b949e;
  margin-top: 0.75rem;
  line-height: 1.45;
}
"""

if "HARMONIZED CHAPTER HEADER" not in css:
    STYLES_FILE.write_text(css + "\n" + harmonized_css, encoding="utf-8")
    print("Added v3.2.0 harmonized header & figure CSS!")

# Puliamo cache .astro e dist
for dname in (".astro", "dist"):
    dp = BASE_DIR / "web_book" / dname
    if dp.exists():
        shutil.rmtree(dp)