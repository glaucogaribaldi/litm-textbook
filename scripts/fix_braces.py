from pathlib import Path
import re

docs = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")

for f in docs.rglob("*.mdx"):
    txt = f.read_text(encoding="utf-8")
    # Sostituiamo { m/s } con (m/s)
    cleaned = txt.replace("{ m/s}", " m/s")
    cleaned = cleaned.replace("{m/s}", " m/s")
    cleaned = cleaned.replace("{C}", "°C")
    cleaned = cleaned.replace("{u}", "µ")
    # Sostituiamo eventuali graffe nel testo normale
    cleaned = re.sub(r'\{\s*([^}]+)\s*\}', r'(\1)', cleaned)
    
    if cleaned != txt:
        f.write_text(cleaned, encoding="utf-8")
        print(f"Fixed braces in: {f.name}")

print("Parentesi graffe isolate sanificate in tutti i file .mdx!")
