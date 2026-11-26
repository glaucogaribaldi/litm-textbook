import re
from pathlib import Path

DOCS_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")
CHAPTERS_ROOT = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\chapters")

for f in sorted(DOCS_DIR.rglob("*.mdx")):
    txt = f.read_text(encoding="utf-8")
    # Uniamo su una sola riga l'interno di ogni blocco <ul>...</ul>, <ol>...</ol>, <details...>...</details> e <div class="litm-...">...</div>
    def collapse_html_container(m):
        block = m.group(0)
        # Sostituisci i newline seguiti da spazi tra tag HTML con un singolo spazio
        collapsed = re.sub(r"\s*\n\s*", " ", block)
        return collapsed

    cleaned = re.sub(r"<ul[\s\S]*?</ul>", collapse_html_container, txt)
    cleaned = re.sub(r"<ol[\s\S]*?</ol>", collapse_html_container, cleaned)
    cleaned = re.sub(r"<details[\s\S]*?</details>", collapse_html_container, cleaned)
    cleaned = re.sub(r"<div class=\"litm-tech-spec\">[\s\S]*?</div>", collapse_html_container, cleaned)
    cleaned = re.sub(r"<div class=\"litm-callout[^\"]*\">[\s\S]*?</div>", collapse_html_container, cleaned)
    cleaned = re.sub(r"<div class=\"litm-summary-box\">[\s\S]*?</div>", collapse_html_container, cleaned)
    cleaned = re.sub(r"<div class=\"litm-math-block\">[\s\S]*?</div>", collapse_html_container, cleaned)

    if cleaned != txt:
        f.write_text(cleaned, encoding="utf-8")
        if (CHAPTERS_ROOT / f.name).exists():
            (CHAPTERS_ROOT / f.name).write_text(cleaned, encoding="utf-8")
        print(f"  Collapsed multiline HTML containers in {f.relative_to(DOCS_DIR)}")

print("ALL_MULTILINE_HTML_CONTAINERS_COLLAPSED!")