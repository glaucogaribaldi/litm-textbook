from pathlib import Path
import re

docs = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")
for f in docs.rglob("*.mdx"):
    txt = f.read_text(encoding="utf-8")
    # Sostituiamo qualsiasi mu con \mu o \text{micro}
    cleaned = txt.replace(r"\mu", r"\text{micro}")
    cleaned = cleaned.replace(r"\u", r"\text{u}")
    if cleaned != txt:
        f.write_text(cleaned, encoding="utf-8")
        print(f"Fixed unicode escape in: {f.name}")

print("Tutti i potenziali escape unicode in MDX sono stati sanificati!")
