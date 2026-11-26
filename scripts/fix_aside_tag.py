from pathlib import Path
import re

docs = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")

for f in docs.rglob("*.mdx"):
    txt = f.read_text(encoding="utf-8")
    # Sostituiamo <Aside type="caution" title="Punti Chiave del Modulo XX] con <Aside type="caution" title="Punti Chiave del Modulo XX">
    cleaned = re.sub(r'<Aside\s+type="caution"\s+title="([^"\]]+)\]', r'<Aside type="caution" title="\1">', txt)
    if cleaned != txt:
        f.write_text(cleaned, encoding="utf-8")
        print(f"Fixed Aside tag in: {f.name}")

print("Tag Aside sanificati con successo!")
