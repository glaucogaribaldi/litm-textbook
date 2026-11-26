from pathlib import Path
import re

docs = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")

for f in docs.rglob("*.mdx"):
    txt = f.read_text(encoding="utf-8")
    
    # Sostituiamo <https://...> con [Link](https://...)
    cleaned = re.sub(r'<(https?://[^>]+)>', r'[Accedi al link](\1)', txt)
    
    # Sostituiamo eventuali altri caratteri < o > vaganti che non siano tag html validi
    cleaned = re.sub(r'\s<\s', ' &lt; ', cleaned)
    cleaned = re.sub(r'\s>\s', ' &gt; ', cleaned)
    
    if cleaned != txt:
        f.write_text(cleaned, encoding="utf-8")
        print(f"Fixed autolinks in: {f.name}")

print("Tutti i link <http...> sanificati in Markdown valido!")
