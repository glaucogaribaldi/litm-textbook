
import re, json
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
DOCS = BASE / "web_book" / "src" / "content" / "docs"
SOURCES = BASE / "sources" / "raw_slides"

print("=== 1. INVENTORY OF ALL MDX FILES & WORD COUNTS ===")
for p in sorted(DOCS.rglob("*.mdx")):
    txt = p.read_text(encoding="utf-8")
    words = len(re.findall(r"\b\w+\b", txt))
    print(f"  {p.relative_to(DOCS)} -> {words} words")

print("\n=== 2. SCAN FOR TYPOS, ACCENT ERRORS, BROKEN TAGS, DOUBLE SPACES, OR COLLOQUIAL LEFTOVERS ===")
patterns = {
    "unaccented_e": r"\b(perche|poiche|affinché|benché|cioe|ne)\b",
    "unaccented_a_o_u": r"\b(creativita|qualita|velocita|fedelta|portabilita|ripetibilita|realta|societa|universita|possibilita|capacita|intensita|profondita|complessita|modernita|sonorita|musicalita|originalita|continuita|identita|autorita|novita|varieta|quantita|piu|pero|cosi|puo|giu|gia|traite)\b",
    "double_punctuation": r"[.,;:]{2,}(?!\.)",
    "html_entity_leak": r"&amp;|&quot;|&lt;|&gt;",
    "slide_or_exam_refs_in_chapters": r"\b(slide|diapositiv\w*|quiz)\b",
}

for p in sorted(DOCS.rglob("*.mdx")):
    txt = p.read_text(encoding="utf-8")
    rel = str(p.relative_to(DOCS))
    body = txt.split("---", 2)[-1]
    for pname, pat in patterns.items():
        if pname == "slide_or_exam_refs_in_chapters" and not rel.startswith("capitoli"):
            continue
        for m in re.finditer(pat, body, flags=re.IGNORECASE):
            w = m.group(0)
            if w.lower() == "ne" and w != "ne": continue
            # skip URLs/slugs
            s = max(0, m.start() - 35)
            e = min(len(body), m.end() + 35)
            ctx = body[s:e].replace("\n", " ")
            if "slide-media" in ctx or "/audiocorso/" in ctx or "href=" in ctx:
                continue
            print(f"  [{rel}] ({pname}: '{w}') -> ...{ctx}...")
