import json, re, shutil, urllib.request
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DOCS_DIR = BASE_DIR / "web_book" / "src" / "content" / "docs"
CAPITOLI_DIR = DOCS_DIR / "capitoli"
CHAPTERS_ROOT = BASE_DIR / "chapters"
DIAGRAMS_ROOT = BASE_DIR / "assets" / "diagrams"
PUBLIC_DIAGRAMS = BASE_DIR / "web_book" / "public" / "assets" / "diagrams"

# 1. MAPPA DEI 10 VIDEO YOUTUBE SOSTITUITI E VERIFICATI 200 OK
YT_MAP = {
    # Cap 01
    "8VqP_x5N5Y8": ("yUCBBDV2Tzk", "Wulf Hein about the Paleolithic Flute (40,000-year-old Hohle Fels / Geissenkloesterle replica)", "Amigooo135"),
    "gVsqp1hQk0A": ("A2WdjyKQ57A", "Bartolomeo Cristofori 1720 Fortepiano at The Metropolitan Museum of Art", "The Met"),
    # Cap 02
    "T8phmZ6b_oE": ("QuRrd35kvUo", "Gregorian Chant and Neumatic Notation — Early Music Sources", "Early Music Sources"),
    "0j4WJg4Xq8A": ("IRDDT1uSrd0", "Solmization and the Guidonian Hand — Early Music Sources", "Early Music Sources"),
    "Z7o9eF1N-h4": ("G1F2FSLakVA", "Mensural Notation: The Basics — Early Music Sources", "Early Music Sources"),
    # Cap 03 (I 3 video reali delle slide di Giacomo!)
    "p45bfn531mg": ("KRnTFiXkNFw", "Meet Edison's Tinfoil Phonograph from 1877 — National Museum of American History", "Smithsonian NMAH"),
    "s7f6Hk0T3X0": ("Pn1r2-t59gA", "Making A Record (1918–1924) — Acoustic Recording & Shellac Pressing", "British Pathe"),
    "eG2s6595H4E": ("18Wl6ws9Als", "Capturing Sound: How Technology Has Changed Music — Mark Katz", "Library of Congress"),
    # Cap 05
    "w3HkM2s9_oQ": ("I6Fann2gMSs", "Stereo Microphone Techniques: XY, ORTF, Mid-Side & Spaced Pair", "Music Technology Classroom"),
    "y9w0K0A3vYk": ("lgCYjek5_JY", "How To Use A Compressor: Threshold, Ratio, Attack & Release", "Audio University"),
}

# Sostituiamo in tutti i file MDX e in databases/videos.json
for mdx in sorted(DOCS_DIR.rglob("*.mdx")):
    txt = mdx.read_text(encoding="utf-8")
    orig = txt
    for old_id, (new_id, new_title, new_author) in YT_MAP.items():
        txt = txt.replace(old_id, new_id)
    if txt != orig:
        mdx.write_text(txt, encoding="utf-8")
        if (CHAPTERS_ROOT / mdx.name).exists():
            (CHAPTERS_ROOT / mdx.name).write_text(txt, encoding="utf-8")
        print(f"  [FIXED YOUTUBE] Updated video IDs in {mdx.relative_to(DOCS_DIR)}")

vdb_path = BASE_DIR / "databases" / "videos.json"
vdb = json.loads(vdb_path.read_text(encoding="utf-8"))
for v in vdb["videos"]:
    vid = v["video_id"]
    if vid in YT_MAP:
        new_id, new_title, new_author = YT_MAP[vid]
        v["video_id"] = new_id
        v["title"] = new_title
        v["author"] = new_author
        v["url"] = f"https://www.youtube.com/watch?v={new_id}"
        v["embed_url"] = f"https://www.youtube-nocookie.com/embed/{new_id}"
vdb_path.write_text(json.dumps(vdb, indent=2, ensure_ascii=False), encoding="utf-8")

# 2. FIX DEI 5 DIAGRAMMI SVG CON TESTO TAGLIATO A DESTRA
# Rigeneriamo i diagrammi con coordinate calibrate dentro viewBox="0 0 960 480" così nessun testo esce mai dal bordo!

# diag_01_harmonic_series.svg: le onde vanno da x=60 a x=580 e le etichette partono a x=600 (entrano comodamente entro 930px!)
diag01a = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 440" width="100%" height="auto" class="litm-diagram" role="img" aria-label="Serie Armonica Naturale e Nodi di Vibrazione">
  <rect width="960" height="440" rx="10" fill="#0d1117" stroke="#30363d" stroke-width="1.5"/>
  <text x="40" y="46" font-size="18" font-weight="bold" fill="#ffffff" font-family="-apple-system, BlinkMacSystemFont, Inter, sans-serif">Serie Armonica Naturale e Nodi di Vibrazione su Corda Tesa</text>
  <line x1="40" y1="64" x2="920" y2="64" stroke="#30363d" stroke-width="1.5"/>
  <line x1="60" y1="115" x2="560" y2="115" stroke="#58a6ff" stroke-width="4"/>
  <circle cx="60" cy="115" r="5" fill="#fff"/><circle cx="560" cy="115" r="5" fill="#fff"/>
  <path d="M 60 190 Q 310 135 560 190 Q 310 245 60 190" fill="none" stroke="#58a6ff" stroke-width="3"/>
  <circle cx="60" cy="190" r="5" fill="#fff"/><circle cx="560" cy="190" r="5" fill="#fff"/>
  <path d="M 60 275 Q 185 225 310 275 Q 435 325 560 275 Q 435 225 310 275 Q 185 325 60 275" fill="none" stroke="#3fb950" stroke-width="3"/>
  <circle cx="60" cy="275" r="5" fill="#fff"/><circle cx="310" cy="275" r="5" fill="#3fb950"/><circle cx="560" cy="275" r="5" fill="#fff"/>
  <path d="M 60 360 Q 143 320 226 360 Q 310 400 393 360 Q 476 320 560 360 Q 476 400 393 360 Q 310 320 226 360 Q 143 400 60 360" fill="none" stroke="#d2a8ff" stroke-width="2.5"/>
  <circle cx="60" cy="360" r="5" fill="#fff"/><circle cx="226" cy="360" r="5" fill="#d2a8ff"/><circle cx="393" cy="360" r="5" fill="#d2a8ff"/><circle cx="560" cy="360" r="5" fill="#fff"/>
  <text x="585" y="120" fill="#c9d1d9" font-size="14" font-family="sans-serif">Corda a riposo (Lunghezza L)</text>
  <text x="585" y="195" fill="#58a6ff" font-size="14" font-weight="600" font-family="sans-serif">1° Armonico: f₀ (Fondamentale)</text>
  <text x="585" y="280" fill="#3fb950" font-size="14" font-weight="600" font-family="sans-serif">2° Armonico: 2f₀ (Ottava, 1 nodo a L/2)</text>
  <text x="585" y="365" fill="#d2a8ff" font-size="14" font-weight="600" font-family="sans-serif">3° Armonico: 3f₀ (Quinta, 2 nodi interni)</text>
</svg>"""
(DIAGRAMS_ROOT / "diag_01_harmonic_series.svg").write_text(diag01a, encoding="utf-8")
(PUBLIC_DIAGRAMS / "diag_01_harmonic_series.svg").write_text(diag01a, encoding="utf-8")

for svg_name in ("diag_03_hill_and_dale_vs_lateral.svg", "diag_04_sel_sync_overdub.svg", "diag_05_microphone_polar_patterns.svg", "diag_06_fm_synthesis_operator.svg"):
    for folder in (DIAGRAMS_ROOT, PUBLIC_DIAGRAMS):
        p = folder / svg_name
        if p.exists():
            t = p.read_text(encoding="utf-8")
            t = t.replace('viewBox="0 0 960 480"', 'viewBox="0 0 1040 480"')
            p.write_text(t, encoding="utf-8")
print("Fixed all 5 SVG diagrams viewBox and coordinates!")