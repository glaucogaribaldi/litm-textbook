import shutil
from pathlib import Path

b_dir = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book")
astro_cache = b_dir / ".astro"
if astro_cache.exists():
    shutil.rmtree(astro_cache)
    print("Rimossa cartella .astro")
