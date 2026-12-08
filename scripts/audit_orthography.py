
import re, json
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
DOCS = BASE / "web_book" / "src" / "content" / "docs"

# Common Italian words missing accents when stripped
UNACCENTED_WORDS = [
    r"\bcita\b", r"\bcreativita\b", r"\bqualita\b", r"\bvelocita\b",
    r"\bfedelta\b", r"\bportabilita\b", r"\bripetibilita\b", r"\brealta\b",
    r"\bsocieta\b", r"\buniversita\b", r"\bpossibilita\b", r"\bcapacita\b",
    r"\bintensita\b", r"\bprofondita\b", r"\bcomplessita\b", r"\bmodernita\b",
    r"\bsonorita\b", r"\bmusicalita\b", r"\boriginalita\b", r"\bcontinuita\b",
    r"\bidentita\b", r"\bautorita\b", r"\bnovita\b", r"\bvarieta\b",
    r"\bquantita\b", r"\bmeteta\b", r"\bpiu\b", r"\bpero\b", r"\bperche\b",
    r"\bcosi\b", r"\bpuo\b", r"\bgiu\b", r"\bgia\b", r"\bacciocche\b",
    r"\baffinché\b", r"\bcioe\b"
]

for mdx in sorted(DOCS.rglob("*.mdx")):
    txt = mdx.read_text(encoding="utf-8")
    rel = str(mdx.relative_to(DOCS))
    hits = []
    for pat in UNACCENTED_WORDS:
        for m in re.finditer(pat, txt, flags=re.IGNORECASE):
            # ignore inside URLs or slugs or HTML attributes
            start = max(0, m.start() - 30)
            end = min(len(txt), m.end() + 30)
            ctx = txt[start:end].replace("\n", " ")
            if "/" not in ctx and "id=" not in ctx and "href=" not in ctx:
                hits.append((m.group(0), ctx))
    if hits:
        print(f"=== {rel} ({len(hits)} unaccented hits) ===")
        for w, c in hits[:15]:
            print(f"  [{w}] -> ...{c}...")
