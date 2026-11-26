import re
from pathlib import Path

DOCS_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")
CHAPTERS_ROOT = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\chapters")

def clean_mdx_text(txt):
    parts = txt.split("---", 2)
    if len(parts) < 3:
        return txt
    fm = parts[1]
    body = parts[2]

    # 1. Nessuna graffa { o } nel body
    body = body.replace("{", "(").replace("}", ")")

    # 2. Nessun autolink <http...>
    body = re.sub(r"<(https?://[^>]+)>", r"[\1](\1)", body)

    # 3. Nei blocchi HTML (<ul>...</ul>, <ol>...</ol>, <div class="litm-...">...</div>, <details...>...</details>)
    # assicuriamoci che non ci siano asterischi markdown ** o * che confondono il parser JSX di MDX e che ogni <li> sia su singola riga o chiuso correttamente!
    def fix_ul_block(m):
        block = m.group(0)
        # Converti **...** in <strong>...</strong>
        block = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", block)
        # Converti *...* in <em>...</em>
        block = re.sub(r"(?<![\*\w])\*([^*\n]+)\*(?![\*\w])", r"<em>\1</em>", block)
        # Converti `...` in <code>...</code>
        block = re.sub(r"`([^`]+)`", r"<code>\1</code>", block)
        # Rimuovi righe vuote dentro <ul>...</ul> o <details>...</details> che in MDX chiudono il contesto HTML e aprono un <p>!
        lines = [l for l in block.splitlines() if l.strip() != ""]
        return "\n".join(lines)

    body = re.sub(r"<ul[\s\S]*?</ul>", fix_ul_block, body)
    body = re.sub(r"<ol[\s\S]*?</ol>", fix_ul_block, body)
    body = re.sub(r"<details[\s\S]*?</details>", fix_ul_block, body)
    body = re.sub(r"<div class=\"litm-[^\"]+\">[\s\S]*?</div>", fix_ul_block, body)

    return f"---{fm}---\n{body}"

for f in list(DOCS_DIR.rglob("*.md")):
    txt = f.read_text(encoding="utf-8")
    cleaned = clean_mdx_text(txt)
    mdx_p = f.with_suffix(".mdx")
    f.unlink()
    mdx_p.write_text(cleaned, encoding="utf-8")
    if (CHAPTERS_ROOT / mdx_p.name).exists():
        (CHAPTERS_ROOT / mdx_p.name).write_text(cleaned, encoding="utf-8")
    print(f"  Restored & cleaned MDX: {mdx_p.relative_to(DOCS_DIR)}")

print("ALL_MDX_FILES_CLEANED!")