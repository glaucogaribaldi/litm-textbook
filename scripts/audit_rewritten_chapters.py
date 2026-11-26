import re
from pathlib import Path

DOCS_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")
total_words = 0
for f in sorted((DOCS_DIR / "capitoli").glob("*.mdx")):
    txt = f.read_text(encoding="utf-8")
    parts = txt.split("---", 2)
    body = parts[2] if len(parts) >= 3 else txt
    # Rimuovi eventuali graffe residue o autolink <http...>
    cleaned_body = re.sub(r"<(https?://[^>]+)>", r"[\1](\1)", body)
    cleaned_body = cleaned_body.replace("{", "(").replace("}", ")")
    if cleaned_body != body:
        txt = f"---{parts[1]}---{cleaned_body}"
        f.write_text(txt, encoding="utf-8")
    words = len(cleaned_body.split())
    total_words += words
    has_playlist = "open.spotify.com/embed/playlist/" in cleaned_body
    secs = len([l for l in cleaned_body.splitlines() if l.startswith("## ")])
    print(f"  {f.name}: {words:,} parole | {secs} sezioni | MasterPlaylist={has_playlist}")
print(f"TOTALE PAROLE MANUALE (8 CAPITOLI): {total_words:,} parole")