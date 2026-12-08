import re, shutil, subprocess, sys
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DOCS_DIR = BASE_DIR / "web_book" / "src" / "content" / "docs"
CAPITOLI_DIR = DOCS_DIR / "capitoli"
CHAPTERS_ROOT = BASE_DIR / "chapters"

CHAPTER_LINKS = [
    ("01", "Capitolo 01 — Musica, tecnica e creatività: le origini", "/audiocorso/capitoli/01-musica-tecnica-origini/"),
    ("02", "Capitolo 02 — Dalla tradizione orale alla notazione musicale", "/audiocorso/capitoli/02-tradizione-orale-notazione/"),
    ("03", "Capitolo 03 — La nascita della registrazione sonora", "/audiocorso/capitoli/03-nascita-registrazione-sonora/"),
    ("04", "Capitolo 04 — Nastro magnetico, montaggio e studio di registrazione", "/audiocorso/capitoli/04-nastro-magnetico-studio/"),
    ("05", "Capitolo 05 — Laboratorio in studio: ascolto, segnale e costruzione del suono", "/audiocorso/capitoli/05-laboratorio-studio-segnale/"),
    ("06", "Capitolo 06 — Strumenti elettronici, sintetizzatori e MIDI", "/audiocorso/capitoli/06-strumenti-elettronici-synth-midi/"),
    ("07", "Capitolo 07 — Campionamento, remix e cultura del riuso", "/audiocorso/capitoli/07-campionamento-remix-riuso/"),
    ("08", "Capitolo 08 — Audio digitale, DAW e home studio", "/audiocorso/capitoli/08-audio-digitale-daw/"),
]

def slugify_heading(h_text):
    s = h_text.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE)
    s = re.sub(r"[\s_]+", "-", s)
    return s.strip("-")

def build_bottom_navigation_footer(mod_num, body_text):
    headings = []
    for line in body_text.splitlines():
        if line.startswith("## "):
            h = line[3:].strip()
            headings.append((h, f"#{slugify_heading(h)}"))
    toc_items = "".join([f'<li><a href="{href}">{label}</a></li>' for label, href in headings])
    chap_items = "".join([
        f'<li><a href="{url}" class="{"active-chap" if num == mod_num else ""}">{title}</a></li>'
        for num, title, url in CHAPTER_LINKS
    ])
    return (
        '\n\n---\n\n'
        '<div class="litm-bottom-reference">'
        '<div class="litm-bottom-ref-grid">'
        '<div class="litm-bottom-ref-col">'
        '<h4>Sommario del Capitolo</h4>'
        f'<ul class="litm-bottom-list" style="list-style:none;padding-left:0!important;">{toc_items}</ul>'
        '</div>'
        '<div class="litm-bottom-ref-col">'
        '<h4>Indice del Volume & Risorse</h4>'
        f'<ul class="litm-bottom-list">{chap_items}'
        '<li><a href="/audiocorso/">Introduzione</a> · <a href="/audiocorso/programma/">Programma</a> · <a href="/audiocorso/simulatori/">Simulatori</a> · <a href="/audiocorso/discografia/">Playlist</a> · <a href="/audiocorso/videoteca/">Videoteca</a></li>'
        '</ul>'
        '</div>'
        '</div>'
        '</div>'
    )

for ch_file in sorted(CAPITOLI_DIR.glob("*.mdx")):
    mod_num = ch_file.stem[:2]
    txt = ch_file.read_text(encoding="utf-8")
    parts = txt.split("---", 2)
    fm, body = parts[1], parts[2]

    # Tronca esattamente prima di qualsiasi <div class="litm-bottom-reference"> o </ol></div> residuo
    if '<div class="litm-bottom-reference">' in body:
        body = body.split('<div class="litm-bottom-reference">')[0]
    if '</ol></div>' in body:
        body = body.split('</ol></div>')[0]
    body = re.sub(r"(\n\s*---\s*)+$", "", body.rstrip())

    footer_html = build_bottom_navigation_footer(mod_num, body)
    new_txt = f"---{fm}---{body}{footer_html}\n"
    ch_file.write_text(new_txt, encoding="utf-8")
    (CHAPTERS_ROOT / ch_file.name).write_text(new_txt, encoding="utf-8")
    print(f"  [{mod_num}] Cleanly rebuilt footer in {ch_file.name}")

for dname in (".astro", "dist"):
    dp = BASE_DIR / "web_book" / dname
    if dp.exists():
        shutil.rmtree(dp)

r = subprocess.run([sys.executable, "-X", "utf8", str(BASE_DIR / "scripts" / "run_build_and_deploy_v31.py")], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("RC:", r.returncode)
print(r.stdout[-600:])
if r.returncode != 0:
    print(r.stderr[-600:])