import json, subprocess, urllib.request
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
vdb = json.loads((BASE_DIR / "databases" / "videos.json").read_text(encoding="utf-8"))["videos"]

print("=== VIDEO IN DATABASES/VIDEOS.JSON PER MOD 01, 02, 03, 05 ===")
for v in vdb:
    if v["module"] in ("01", "02", "03", "05"):
        print(f"  MOD {v['module']} | {v['video_id']} | {v['title']}")

# Cerchiamo con yt-dlp e verifichiamo via oEmbed 200 OK i 7 video reali per Mod 01, Mod 02, Mod 05
searches = {
    "8VqP_x5N5Y8": ("01", "Wulf Hein prehistoric bone flute Hohle Fels"),
    "gVsqp1hQk0A": ("01", "Bartolomeo Cristofori piano 1720 Metropolitan Museum"),
    "T8phmZ6b_oE": ("02", "Early Music Sources Gregorian Chant neumes"),
    "0j4WJg4Xq8A": ("02", "Early Music Sources Guidonian Hand hexachord"),
    "Z7o9eF1N-h4": ("02", "Early Music Sources Mensural notation"),
    "w3HkM2s9_oQ": ("05", "Stereo microphone techniques XY ORTF Mid Side"),
    "y9w0K0A3vYk": ("05", "Audio compressor tutorial threshold ratio attack release")
}

replacements = {}
for bad_id, (mod, q) in searches.items():
    p = subprocess.run(["yt-dlp", "--flat-playlist", "--dump-json", f"ytsearch5:{q}"], capture_output=True, text=True, encoding="utf-8")
    for line in p.stdout.splitlines():
        d = json.loads(line)
        vid = d["id"]
        url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=8) as r:
                od = json.loads(r.read().decode("utf-8"))
                replacements[bad_id] = {"new_id": vid, "title": od["title"], "author": od["author_name"], "module": mod}
                print(f"  [FOUND REPLACEMENT] {bad_id} (Mod {mod}) -> {vid} | {od['title']} ({od['author_name']})")
                break
        except Exception:
            pass

(BASE_DIR / "sources" / "youtube_verified_replacements.json").write_text(json.dumps(replacements, indent=2, ensure_ascii=False), encoding="utf-8")