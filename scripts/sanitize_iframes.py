from pathlib import Path
import html, re

docs = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")
for f in docs.rglob("*.mdx"):
    txt = f.read_text(encoding="utf-8")
    
    # Sostituiamo virgolette interne negli attributi title
    def clean_title(m):
        full = m.group(0)
        prefix = m.group(1) # es: <iframe src="..." title="
        inner = m.group(2)  # testo del titolo
        suffix = m.group(3) # " allowfullscreen...
        inner_clean = inner.replace('"', '&quot;').replace("'", "&#39;")
        return f'{prefix}{inner_clean}{suffix}'
    
    cleaned = re.sub(r'(<iframe[^>]*title=")(.*?)("(?=\s+allowfullscreen|\s+loading))', clean_title, txt)
    if cleaned != txt:
        f.write_text(cleaned, encoding="utf-8")
        print(f"Fixed unescaped quotes in iframe: {f.name}")

print("Sanificazione attributi iframe completata!")
