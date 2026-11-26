from pathlib import Path

DOCS_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")

for f in list(DOCS_DIR.rglob("*.mdx")):
    txt = f.read_text(encoding="utf-8")
    # Rimuovi eventuali righe import { ... } residue in index/programma/videoteca/bibliografia
    clean_lines = []
    for l in txt.splitlines():
        if l.strip().startswith("import ") and "@astrojs/starlight/components" in l:
            continue
        clean_lines.append(l)
    txt_clean = "\n".join(clean_lines)
    # Sostituisci eventuali componenti <Aside ...>...</Aside> nei vecchi aux con <div class="litm-callout">
    import re
    txt_clean = re.sub(r"<Aside[^>]*title=\"([^\"]+)\"[^>]*>", r'<div class="litm-callout"><strong>\1:</strong><br/>', txt_clean)
    txt_clean = txt_clean.replace("</Aside>", "</div>")
    txt_clean = txt_clean.replace("<CardGrid stagger>", '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1rem;margin:1.5rem 0;">')
    txt_clean = txt_clean.replace("</CardGrid>", "</div>")
    txt_clean = re.sub(r"<Card\s+title=\"([^\"]+)\"[^>]*>", r'<div class="litm-tech-spec" style="margin:0;"><h3 style="margin-top:0;">\1</h3>', txt_clean)
    txt_clean = txt_clean.replace("</Card>", "</div>")

    md_path = f.with_suffix(".md")
    f.unlink()
    md_path.write_text(txt_clean, encoding="utf-8")
    print(f"  Converted to pure .md: {md_path.relative_to(DOCS_DIR)}")

print("ALL_DOCS_CONVERTED_TO_CLEAN_MD!")