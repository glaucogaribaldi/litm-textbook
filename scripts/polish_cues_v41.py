import ftplib, json, re, subprocess
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
WEB_BOOK = BASE / "web_book"
CAPITOLI = WEB_BOOK / "src" / "content" / "docs" / "capitoli"
CHAPTERS_ROOT = BASE / "chapters"

# Restore clean state of 05..08 from HEAD before applying clean regex
subprocess.run([
    "git", "checkout", "HEAD", "--",
    "web_book/src/content/docs/capitoli/05-laboratorio-studio-segnale.mdx",
    "web_book/src/content/docs/capitoli/06-strumenti-elettronici-synth-midi.mdx",
    "web_book/src/content/docs/capitoli/07-campionamento-remix-riuso.mdx",
    "web_book/src/content/docs/capitoli/08-audio-digitale-daw.mdx",
    "chapters/05-laboratorio-studio-segnale.mdx",
    "chapters/06-strumenti-elettronici-synth-midi.mdx",
    "chapters/07-campionamento-remix-riuso.mdx",
    "chapters/08-audio-digitale-daw.mdx",
], cwd=str(BASE), check=True)

pat_min = re.compile(
    r'<span class="litm-cue-time ([^"]+) tabular-nums">CUE</span>'
    r'<span class="litm-cue-desc"><strong>Minuto\s+(\d+:\d+(?:\s*[–-]\s*\d+:\d+)?):?</strong>\s*'
)
pat_range = re.compile(
    r'<span class="litm-cue-time ([^"]+) tabular-nums">(\d+:\d+)</span>'
    r'<span class="litm-cue-desc"><strong>(\d+:\d+)\s*\(([^)]+)\):?</strong>\s*'
)
pat_range2 = re.compile(
    r'<span class="litm-cue-time ([^"]+) tabular-nums">(\d+:\d+)</span>'
    r'<span class="litm-cue-desc">(\d+:\d+)\s*\(([^)]+)\):?\s*'
)

for p in sorted(CAPITOLI.glob("*.mdx")):
    t = p.read_text(encoding="utf-8")
    fixed = pat_min.sub(r'<span class="litm-cue-time \1 tabular-nums">\2</span><span class="litm-cue-desc">', t)
    fixed = pat_range.sub(r'<span class="litm-cue-time \1 tabular-nums">\2 – \3</span><span class="litm-cue-desc"><strong>\4:</strong> ', fixed)
    fixed = pat_range2.sub(r'<span class="litm-cue-time \1 tabular-nums">\2 – \3</span><span class="litm-cue-desc"><strong>\4:</strong> ', fixed)
    if fixed != t:
        p.write_text(fixed, encoding="utf-8")
        (CHAPTERS_ROOT / p.name).write_text(fixed, encoding="utf-8")
    cues = re.findall(r'<span class="litm-cue-time [^"]+">([^<]+)</span><span class="litm-cue-desc">(.{0,48})', fixed)
    bad = [c for c in cues if c[0] == "CUE"]
    print(f"  {p.name}: total_cues={len(cues)} bad_CUE={len(bad)} | first={cues[0] if cues else None}")

r = subprocess.run(["npm", "run", "build"], cwd=str(WEB_BOOK), capture_output=True, text=True)
print("BUILD_RC:", r.returncode)
if r.returncode != 0:
    print(r.stdout[-1200:], r.stderr[-1200:])
    raise SystemExit(1)

cfg = json.loads(Path("/home/pianodivino/.openclaw/workspace/feltrinelli_vintage/ftp_config.json").read_text(encoding="utf-8"))
ftp = ftplib.FTP(cfg["host"], timeout=30)
ftp.login(cfg["user"], cfg["password"])
for slug in (
    "05-laboratorio-studio-segnale",
    "06-strumenti-elettronici-synth-midi",
    "07-campionamento-remix-riuso",
    "08-audio-digitale-daw",
):
    ftp.cwd(f"/www.pianodivino.com/audiocorso/capitoli/{slug}")
    with open(WEB_BOOK / "dist" / "capitoli" / slug / "index.html", "rb") as f:
        ftp.storbinary("STOR index.html", f)
    print(f"  Uploaded polished chapter: {slug}")
ftp.quit()
print("POLISH_CUES_V41_DEPLOYED!")
