from pathlib import Path
docs = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")
for md in list(docs.rglob("*.md")):
    mdx = md.with_suffix(".mdx")
    mdx.write_text(md.read_text(encoding="utf-8"), encoding="utf-8")
print("Creati sia .md che .mdx per massima compatibilità!")
