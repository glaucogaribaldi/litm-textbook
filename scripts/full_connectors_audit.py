import json, re, urllib.request, urllib.error
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DOCS_DIR = BASE_DIR / "web_book" / "src" / "content" / "docs"
PUBLIC_DIR = BASE_DIR / "web_book" / "public"

yt_ids = {}
img_refs = []
sim_refs = []
audio_refs = []

for mdx in sorted(DOCS_DIR.rglob("*.mdx")):
    rel = str(mdx.relative_to(DOCS_DIR))
    txt = mdx.read_text(encoding="utf-8")
    for m in re.finditer(r"youtube(?:-nocookie)?\.com/embed/([a-zA-Z0-9_-]{11})", txt):
        vid = m.group(1)
        yt_ids.setdefault(vid, []).append(rel)
    for m in re.finditer(r"(?:src=\"|\()(/audiocorso/assets/[^\"\)\s]+)", txt):
        img_refs.append((rel, m.group(1)))
    for m in re.finditer(r"src=\"(/audiocorso/simulators/[^\"]+)\"", txt):
        sim_refs.append((rel, m.group(1)))

print(f"=== 1. AUDIT VIDEO YOUTUBE ({len(yt_ids)} ID unici) ===")
bad_yt = []
ok_yt = []
for vid, files in sorted(yt_ids.items()):
    url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            data = json.loads(r.read().decode("utf-8"))
            ok_yt.append((vid, data.get("title", "")[:45], files))
    except Exception as e:
        bad_yt.append((vid, str(e), files))
        print(f"  [BAD YOUTUBE] {vid} in {files} -> {e}")

print(f"YouTube OK: {len(ok_yt)} | YouTube NON DISPONIBILI: {len(bad_yt)}")

print(f"\n=== 2. AUDIT IMMAGINI, AUDIO & SIMULATORI ({len(img_refs)} asset refs, {len(sim_refs)} sim refs) ===")
missing_assets = []
for rel, ref in img_refs + sim_refs:
    local_rel = ref.replace("/audiocorso/", "")
    p = PUBLIC_DIR / local_rel
    if not p.exists():
        missing_assets.append((rel, ref))
        print(f"  [MISSING ASSET] {ref} in {rel}")
print(f"Missing local assets: {len(missing_assets)}")

print("\n=== 3. AUDIT DIAGRAMMI SVG (Testi a rischio taglio / overflow) ===")
for svg_p in sorted((PUBLIC_DIR / "assets" / "diagrams").glob("*.svg")):
    stxt = svg_p.read_text(encoding="utf-8")
    vb = re.search(r"viewBox=\"([^\"]+)\"", stxt)
    max_x = 0
    overflow_texts = []
    for tm in re.finditer(r"<text[^>]*x=\"(\d+)\"[^>]*>([^<]+)</text>", stxt):
        x = int(tm.group(1))
        t = tm.group(2)
        est_end = x + len(t) * 8
        if est_end > 940:
            overflow_texts.append((x, t, est_end))
    if overflow_texts:
        print(f"  [SVG OVERFLOW] {svg_p.name} (viewBox={vb.group(1) if vb else '?'}) -> {overflow_texts}")