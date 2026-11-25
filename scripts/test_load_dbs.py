import json
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
CHAPTERS_DIR = BASE_DIR / "chapters"
DATABASES_DIR = BASE_DIR / "databases"
CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)

tracks_db = json.loads((DATABASES_DIR / "tracks.json").read_text(encoding="utf-8"))["tracks"]
videos_db = json.loads((DATABASES_DIR / "videos.json").read_text(encoding="utf-8"))["videos"]
images_db = json.loads((DATABASES_DIR / "images.json").read_text(encoding="utf-8"))["images"]
bib_db = json.loads((DATABASES_DIR / "bibliography.json").read_text(encoding="utf-8"))["references"]

print("LOADED_DBS:", len(tracks_db), len(videos_db), len(images_db), len(bib_db))
