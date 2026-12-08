import re, shutil, subprocess, sys
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
CAPITOLI_DIR = BASE_DIR / "web_book" / "src" / "content" / "docs" / "capitoli"
CHAPTERS_ROOT = BASE_DIR / "chapters"

for ch_file in sorted(CAPITOLI_DIR.glob("*.mdx")):
    txt = ch_file.read_text(encoding="utf-8")
    # Rimuovi qualsiasi residuo <div class="litm-bottom-ref-grid">... fino a prima di \n\n---\n\n<div class="litm-bottom-reference">
    cleaned = re.sub(r'<div class="litm-bottom-ref-grid">[\s\S]*?(?=\n\n---\n\n<div class="litm-bottom-reference">)', "", txt)
    ch_file.write_text(cleaned, encoding="utf-8")
    (CHAPTERS_ROOT / ch_file.name).write_text(cleaned, encoding="utf-8")
    print(f"  Cleaned residual footer in {ch_file.name}")

r = subprocess.run([sys.executable, "-X", "utf8", str(BASE_DIR / "scripts" / "run_build_and_deploy_v31.py")], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("RC:", r.returncode)
print(r.stdout[-600:])
if r.returncode != 0:
    print(r.stderr[-600:])