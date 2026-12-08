import re
from pathlib import Path

DOCS_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")
for p in sorted(DOCS_DIR.rglob("*.mdx")):
    txt = p.read_text(encoding="utf-8")
    h_lines = [l for l in txt.splitlines() if l.startswith("#") or "litm-bottom-reference" in l or "Spiegato" in l or "spiegat" in l]
    print(f"=== {p.relative_to(DOCS_DIR)} ===")
    for hl in h_lines:
        print(" ", hl[:160])