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

REPLACEMENTS = [
    # H2 Principali
    ("## 1. L'Idea Chiave: Il Problema Creativo", "## 1. Il Problema Creativo"),
    ("## 3. Come Funziona (Spiegato Semplice)", "## 3. Principi e Strumenti"),
    ("## 4. Casi Studio: Quando la Tecnica Diventa Stile", "## 4. Casi Studio: Dalla Tecnica allo Stile"),
    ("## 5. Ascolto Guidato: 3 Brani al Microscopio", "## 5. Guida all'Ascolto"),
    ("## 7. Prova Tu: Il Simulatore Interattivo", "## 7. Laboratorio Interattivo"),
    ("## 8. Da Ricordare & Parole Chiave", "## 8. Sintesi e Glossario"),
    # H3 / H4 Colloquiali
    ("### Mini-Glossario delle Parole Chiave", "### Glossario Essenziale"),
    ("### Mini-Glossario", "### Glossario Essenziale"),
    ("### Cosa provare subito:", "### Percorso di Sperimentazione"),
    ("**Cosa provare subito:**", "**Percorso di Sperimentazione:**"),
    ("<h4>I 5 Punti Chiave</h4>", "<h4>Punti Chiave del Capitolo</h4>"),
    ("### 1. Frequenza di campionamento (Le fotografie al secondo)", "### 1. Frequenza di campionamento"),
    ("### 2. Risoluzione in bit (La nitidezza del volume)", "### 2. Risoluzione in bit (Bit Depth)"),
    ("### Dagli armadi per milionari ai campionatori da camera: SP-1200 e Akai MPC", "### Dai grandi sistemi digitali ai campionatori da studio: E-mu SP-1200 e Akai MPC"),
    ("### Il trucco dei 12-bit e dei 45 giri", "### Campionamento a 12-bit e trasposizione su vinile"),
    ("<strong>Cos'è:</strong>", "<strong>Architettura:</strong>"),
    ("<strong>Perché ha cambiato la musica:</strong>", "<strong>Impatto musicale:</strong>"),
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

    # Rimuovi il vecchio footer per rigenerarlo con i nuovi titoli sobri
    body = re.sub(r'\n*---\n*<div class="litm-bottom-reference">[\s\S]*?', "", body)

    for old_s, new_s in REPLACEMENTS:
        body = body.replace(old_s, new_s)

    footer_html = build_bottom_navigation_footer(mod_num, body)
    new_txt = f"---{fm}---{body.rstrip()}{footer_html}\n"
    ch_file.write_text(new_txt, encoding="utf-8")
    (CHAPTERS_ROOT / ch_file.name).write_text(new_txt, encoding="utf-8")
    print(f"  [{mod_num}] Updated headings & bottom TOC in {ch_file.name}")

# Puliamo anche programma.mdx da "spiegato in modo semplice e concreto"
prog_p = DOCS_DIR / "programma.mdx"
ptxt = prog_p.read_text(encoding="utf-8")
ptxt = ptxt.replace("come funziona la nuova tecnologia spiegato in modo semplice e concreto.", "principi di funzionamento, strumenti e innovazioni introdotte dalla nuova tecnologia.")
prog_p.write_text(ptxt, encoding="utf-8")

# Puliamo cache .astro e dist e facciamo build + deploy FTP
for dname in (".astro", "dist"):
    dp = BASE_DIR / "web_book" / dname
    if dp.exists():
        shutil.rmtree(dp)

r = subprocess.run([sys.executable, "-X", "utf8", str(BASE_DIR / "scripts" / "run_build_and_deploy_v31.py")], capture_output=True, text=True, encoding="utf-8", errors="replace")
print(r.stdout[-600:])