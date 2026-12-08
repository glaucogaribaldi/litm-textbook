import re
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
CAPITOLI_DIR = BASE_DIR / "web_book" / "src" / "content" / "docs" / "capitoli"
CHAPTERS_ROOT = BASE_DIR / "chapters"
STYLES_FILE = BASE_DIR / "web_book" / "src" / "styles" / "custom.css"

for ch_file in sorted(CAPITOLI_DIR.glob("*.mdx")):
    txt = ch_file.read_text(encoding="utf-8")
    txt = txt.replace('<ol class="litm-bottom-list">', '<ul class="litm-bottom-list" style="list-style:none;padding-left:0!important;">')
    txt = txt.replace('</ol></div><div class="litm-bottom-ref-col">', '</ul></div><div class="litm-bottom-ref-col">')
    ch_file.write_text(txt, encoding="utf-8")
    (CHAPTERS_ROOT / ch_file.name).write_text(txt, encoding="utf-8")

css = STYLES_FILE.read_text(encoding="utf-8")
css += """\n.litm-spotify-meta code {
  background: rgba(255, 255, 255, 0.1) !important;
  color: #c9d1d9 !important;
  padding: 0.15rem 0.45rem !important;
  border-radius: 4px !important;
  border: 1px solid rgba(255, 255, 255, 0.12) !important;
}
"""
STYLES_FILE.write_text(css, encoding="utf-8")
print("Polished bottom TOC list and Spotify ID code badge!")