from pathlib import Path
p = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs\index.mdx")
txt = p.read_text(encoding="utf-8")
txt = txt.replace("- text: Inizia dal Capitolo 01 (Le Origini)", '- text: "Inizia dal Capitolo 01 (Le Origini)"')
txt = txt.replace("- text: Esplora il Capitolo Pilota (Cap. 04: Il Nastro)", '- text: "Esplora il Capitolo Pilota (Cap. 04: Il Nastro)"')
p.write_text(txt, encoding="utf-8")
print("Fixed YAML quotes in index.mdx")
