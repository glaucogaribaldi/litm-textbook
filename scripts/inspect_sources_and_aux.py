
import json, re
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
DOCS = BASE / "web_book" / "src" / "content" / "docs"
SOURCES = BASE / "sources"
DATABASES = BASE / "databases"

print("=== FILES IN SOURCES/ & DATABASES/ ===")
for d in (SOURCES, DATABASES):
    for p in sorted(d.rglob("*")):
        if p.is_file():
            print(" ", p.relative_to(BASE), p.stat().st_size, "B")

# Check auxiliary pages
for name in ("programma.mdx", "simulatori.mdx", "discografia.mdx", "videoteca.mdx", "bibliografia.mdx"):
    p = DOCS / name
    txt = p.read_text(encoding="utf-8")
    print(f"\n=== {name} (first 800 chars) ===")
    print(txt[:800])
