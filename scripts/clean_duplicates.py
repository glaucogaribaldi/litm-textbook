from pathlib import Path
docs = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")
for md in list(docs.rglob("*.md")):
    md.unlink()
print("Rimossi i .md, rimasti solo i .mdx puliti!")
