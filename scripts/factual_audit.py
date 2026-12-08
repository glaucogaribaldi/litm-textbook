
import re, json
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
DOCS = BASE / "web_book" / "src" / "content" / "docs"

# Let's inspect all numbers, dates, names, and technical terms in each chapter
for ch in sorted((DOCS / "capitoli").glob("*.mdx")):
    txt = ch.read_text(encoding="utf-8")
    body = txt.split("---", 2)[-1]
    # remove bottom reference block for inspection
    body_main = body.split('<div class="litm-bottom-reference">')[0]
    print(f"================ {ch.name} ================")
    # Find all 4-digit years and sentences around them
    for m in re.finditer(r"\b(1[0-9]{3}|20[0-2][0-9])\b", body_main):
        s = max(0, m.start() - 45)
        e = min(len(body_main), m.end() + 45)
        ctx = body_main[s:e].replace("\n", " ")
        # skip iframe/url lines
        if "http" in ctx or "iframe" in ctx: continue
        print(f"  [YEAR {m.group(1)}] ...{ctx}...")
