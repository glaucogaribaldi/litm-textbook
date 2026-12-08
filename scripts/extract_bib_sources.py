
import json, re
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
bib_db = json.loads((BASE / "databases" / "bibliography.json").read_text(encoding="utf-8"))
print("=== BIBLIOGRAPHY.JSON ===")
print(json.dumps(bib_db, indent=2, ensure_ascii=False)[:3000])

print("\n=== COURSE_INDEX.MD ===")
print((BASE / "sources" / "course_index.md").read_text(encoding="utf-8")[:2000])

print("\n=== OFFICIAL_SYLLABUS ===")
print((BASE / "sources" / "official_syllabus_limec_2026_2027.md").read_text(encoding="utf-8")[:2000])
