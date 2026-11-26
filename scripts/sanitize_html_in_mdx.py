import re
from pathlib import Path

DOCS_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")
CHAPTERS_ROOT = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\chapters")

for f in sorted(DOCS_DIR.rglob("*.mdx")):
    txt = f.read_text(encoding="utf-8")
    orig = txt
    # 1. Converti **bold** dentro tag HTML (<li>, <p>, <summary>, <div>) in <strong>bold</strong>
    def fix_html_line(line):
        s = line.strip()
        if any(tag in s for tag in ("<li", "</li>", "<div", "</div>", "<p>", "</p>", "<summary", "</summary>", "<td", "<th")):
            line = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", line)
            line = re.sub(r"(?<![\*\w])\*([^*\n]+)\*(?![\*\w])", r"<em>\1</em>", line)
            line = re.sub(r"`([^`]+)`", r"<code>\1</code>", line)
        return line

    lines = [fix_html_line(l) for l in txt.splitlines()]
    txt = "\n".join(lines)

    if txt != orig:
        f.write_text(txt, encoding="utf-8")
        if (CHAPTERS_ROOT / f.name).exists():
            (CHAPTERS_ROOT / f.name).write_text(txt, encoding="utf-8")
        print(f"  Sanitized HTML/MD mix in {f.name}")

print("HTML/MDX SANITIZATION COMPLETE!")