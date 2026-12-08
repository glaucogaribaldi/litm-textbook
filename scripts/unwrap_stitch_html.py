import json
from pathlib import Path

STITCH_DIR = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK/sources/stitch_1080704410587946573")
for p in sorted(STITCH_DIR.glob("*.html")):
    raw = p.read_text(encoding="utf-8")
    if raw.lstrip().startswith("{"):
        d = json.loads(raw)
        html_str = d.get("dataString", raw)
        p.write_text(html_str, encoding="utf-8")
        print(f"Unwrapped {p.name} -> {len(html_str)} chars")
    else:
        print(f"Already raw HTML: {p.name} ({len(raw)} chars)")