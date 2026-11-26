import re
from pathlib import Path

DOCS_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs\capitoli")

for p in DOCS_DIR.glob("*.mdx"):
    txt = p.read_text(encoding="utf-8")
    # Isola frontmatter e body
    parts = txt.split("---", 2)
    if len(parts) >= 3:
        frontmatter = parts[1]
        body = parts[2]
        
        # Trova dove inizia ## 1. Apertura Visiva
        idx_start = body.find("## 1. Apertura Visiva")
        if idx_start != -1:
            clean_body = body[idx_start:]
        else:
            clean_body = body
            
        clean_txt = f"---{frontmatter}---\n\n{clean_body}"
        p.write_text(clean_txt, encoding="utf-8")
        print(f"Sanitized: {p.name}")

print("Tutti i capitoli MDX sanificati con successo!")