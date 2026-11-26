from pathlib import Path
import re

docs = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")

for f in docs.rglob("*.mdx"):
    txt = f.read_text(encoding="utf-8")
    
    # Ripristiniamo gli import con le graffe corrette { ... }
    txt = re.sub(r'import\s*\(([^)]+)\)\s*from', r'import { \1 } from', txt)
    
    f.write_text(txt, encoding="utf-8")
    print(f"Fixed import in: {f.name}")

print("Tutti gli import Starlight ripristinati correttamente!")
