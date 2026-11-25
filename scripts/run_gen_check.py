import json
from pathlib import Path
BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
CHAPTERS_DIR = BASE_DIR / "chapters"
DATABASES_DIR = BASE_DIR / "databases"
CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
tracks_db = json.loads((DATABASES_DIR / "tracks.json").read_text(encoding="utf-8"))["tracks"]
print("TRACKS_COUNT:", len(tracks_db))