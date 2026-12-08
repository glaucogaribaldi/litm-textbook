import subprocess, sys
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
STYLES_FILE = BASE_DIR / "web_book" / "src" / "styles" / "custom.css"

css = STYLES_FILE.read_text(encoding="utf-8")
# Sostituisci color: #f0f6fc !important su h2 con var(--sl-color-white) !important (che in Starlight si inverte automaticamente tra Dark e Light mode!)
css = css.replace("color: #f0f6fc !important;", "color: var(--sl-color-white) !important;")
css += """\n/* Supporto automatico Dark & Light mode per h2, h3 e testo */
:root[data-theme="light"] .sl-markdown-content {
  color: #1f2328 !important;
}
:root[data-theme="light"] .sl-markdown-content h2 {
  color: #0d1117 !important;
  border-bottom-color: rgba(13, 17, 23, 0.15) !important;
}
:root[data-theme="light"] .sl-markdown-content h3 {
  color: #0969da !important;
}
"""
STYLES_FILE.write_text(css, encoding="utf-8")

r = subprocess.run([sys.executable, "-X", "utf8", str(BASE_DIR / "scripts" / "deploy_v32.py")], capture_output=True, text=True, encoding="utf-8", errors="replace")
print(r.stdout[-600:])