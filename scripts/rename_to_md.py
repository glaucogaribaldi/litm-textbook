import os
from pathlib import Path

DOCS_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs\capitoli")

for p in list(DOCS_DIR.glob("*.mdx")):
    txt = p.read_text(encoding="utf-8")
    txt = txt.replace(r"\mu", r"\text{u}")
    target = p.with_suffix(".md")
    p.unlink()
    target.write_text(txt, encoding="utf-8")
    print(f"Renamed to .md: {target.name}")

print("Convertiti tutti i capitoli in .md pulito!")
