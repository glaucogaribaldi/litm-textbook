import json, re, urllib.request
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
STITCH_DIR = BASE / "sources" / "stitch_1080704410587946573"
api_key = Path("/home/pianodivino/.openclaw/credentials/stitch-api.key").read_text(encoding="utf-8").strip()

screens_data = json.loads((STITCH_DIR / "screens.json").read_text(encoding="utf-8"))
screens = screens_data.get("screens", [])
print(f"Found {len(screens)} screens in project 1080704410587946573")

for idx, s in enumerate(screens, start=1):
    sid = s["name"].split("/")[-1]
    title = s.get("title", sid)
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", title).strip("_").lower()
    html_url = s.get("htmlCode", {}).get("downloadUrl")
    img_url = s.get("screenshot", {}).get("downloadUrl")
    if html_url:
        req = urllib.request.Request(html_url, headers={"User-Agent": "Mozilla/5.0", "X-Goog-Api-Key": api_key})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                html_bytes = r.read()
        except Exception:
            with urllib.request.urlopen(html_url, timeout=20) as r:
                html_bytes = r.read()
        hp = STITCH_DIR / f"{idx:02d}_{slug}.html"
        hp.write_text(html_bytes.decode("utf-8", errors="replace"), encoding="utf-8")
        print(f"  [HTML] Saved {hp.name} ({len(html_bytes)} B)")
    if img_url:
        try:
            with urllib.request.urlopen(img_url, timeout=20) as r:
                img_bytes = r.read()
            ip = STITCH_DIR / f"{idx:02d}_{slug}.png"
            ip.write_bytes(img_bytes)
            print(f"  [PNG]  Saved {ip.name} ({len(img_bytes)} B)")
        except Exception as e:
            print(f"  [PNG ERR] {slug}: {e}")