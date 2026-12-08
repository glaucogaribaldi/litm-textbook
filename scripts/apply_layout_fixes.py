import json, re
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DATABASES_DIR = BASE_DIR / "databases"
DOCS_DIR = BASE_DIR / "web_book" / "src" / "content" / "docs"
CAPITOLI_DIR = DOCS_DIR / "capitoli"
CHAPTERS_ROOT = BASE_DIR / "chapters"

created_pls = {p["module"]: p for p in json.loads((DATABASES_DIR / "created_spotify_playlists.json").read_text(encoding="utf-8"))}
manifest_pls = {p["module"]: p for p in json.loads((DATABASES_DIR / "spotify_playlists_manifest.json").read_text(encoding="utf-8"))}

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

def build_clean_spotify_console(mod_num):
    pl_info = created_pls[mod_num]
    man_info = manifest_pls[mod_num]
    pl_id = pl_info["playlist_id"]
    pl_url = pl_info["playlist_url"]
    pl_name = pl_info["playlist_name"]
    dur_min = man_info["total_duration_minutes"]

    # Nessuna sezione Schede Discografiche / ISRC! Solo la card pulita con header e player Spotify ufficiale height=352 (l'altezza nativa standard di Spotify per la playlist con lista brani senza barre bianche!)
    return (
        f'<div class="litm-spotify-console">'
        f'<div class="litm-spotify-header">'
        f'<div>'
        f'<span class="litm-spotify-badge">● SPOTIFY OFFICIAL COURSE PLAYLIST · 18 BRANI</span>'
        f'<div class="litm-spotify-title">{pl_name}</div>'
        f'<p class="litm-spotify-meta">Curatela: Prof. Giacomo Zavattoni · Durata complessiva: {dur_min} min · ID: <code>{pl_id}</code></p>'
        f'</div>'
        f'<a href="{pl_url}" target="_blank" rel="noopener noreferrer" class="litm-spotify-open-btn">APRI PLAYLIST IN SPOTIFY ↗</a>'
        f'</div>'
        f'<div class="litm-spotify-master-iframe">'
        f'<iframe style="border-radius:12px; display:block; width:100%; height:352px; border:0; background:#121212;" src="https://open.spotify.com/embed/playlist/{pl_id}?utm_source=generator&theme=0" width="100%" height="352" frameBorder="0" allowfullscreen="" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy" title="{pl_name}"></iframe>'
        f'</div>'
        f'</div>'
    )

def slugify_heading(h_text):
    # Starlight/github-slugger style
    s = h_text.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE)
    s = re.sub(r"[\s_]+", "-", s)
    return s.strip("-")

def build_bottom_navigation_footer(mod_num, body_text):
    # Estrae le sezioni ## (On this page) dal capitolo corrente
    headings = []
    for line in body_text.splitlines():
        if line.startswith("## ") and "Indice del Capitolo & Navigazione" not in line:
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
        '<h4>In questa pagina (Sommario del Capitolo)</h4>'
        f'<ol class="litm-bottom-list">{toc_items}</ol>'
        '</div>'
        '<div class="litm-bottom-ref-col">'
        '<h4>Manuale Universitario — Indice & Risorse</h4>'
        f'<ul class="litm-bottom-list">{chap_items}'
        '<li><a href="/audiocorso/">Introduzione & Piano dell\'Opera</a> · <a href="/audiocorso/programma/">Programma</a> · <a href="/audiocorso/simulatori/">Simulatori</a> · <a href="/audiocorso/discografia/">Playlist</a> · <a href="/audiocorso/videoteca/">Videoteca</a></li>'
        '</ul>'
        '</div>'
        '</div>'
        '</div>'
    )

# Aggiorniamo tutti gli 8 capitoli
for ch_file in sorted(CAPITOLI_DIR.glob("*.mdx")):
    mod_num = ch_file.stem[:2]
    txt = ch_file.read_text(encoding="utf-8")

    # 1. Aggiungiamo tableOfContents: false nel frontmatter YAML per togliere la colonna destra "On this page"
    parts = txt.split("---", 2)
    fm = parts[1]
    body = parts[2]
    if "tableOfContents:" not in fm:
        fm = fm.rstrip() + "\ntableOfContents: false\n"

    # 2. Sostituiamo l'intero blocco <div class="litm-spotify-console">...</div> (incluso <details>...</details>) con la versione pulita senza Schede Discografiche e senza barra bianca!
    clean_console = build_clean_spotify_console(mod_num)
    body = re.sub(r'<div class="litm-spotify-console">[\s\S]*?</details>\s*</div>', lambda m: clean_console, body)
    body = re.sub(r'<div class="litm-spotify-console">[\s\S]*?</div>\s*</div>\s*</div>', lambda m: clean_console, body)

    # 3. Rimuoviamo eventuale vecchio footer di navigazione e aggiungiamo il nuovo box ridotto in fondo al capitolo (stile bibliografia)
    body = re.sub(r'\n*---\n*<div class="litm-bottom-reference">[\s\S]*?', "", body)
    footer_html = build_bottom_navigation_footer(mod_num, body)
    new_txt = f"---{fm}---{body.rstrip()}{footer_html}\n"

    ch_file.write_text(new_txt, encoding="utf-8")
    (CHAPTERS_ROOT / ch_file.name).write_text(new_txt, encoding="utf-8")
    print(f"  [{mod_num}] Updated playlist console & bottom reference in {ch_file.name}")

# Aggiorniamo anche discografia.mdx rimuovendo tutte le Schede Discografiche / ISRC
disco_out = [
    "---",
    'title: "Le 8 Playlist Spotify del Corso"',
    'description: "Tutte le playlist ufficiali LITM 01 .. LITM 08 con player incorporato"',
    "tableOfContents: false",
    "---",
    ""
]
for m in ("01","02","03","04","05","06","07","08"):
    pl_name = created_pls[m]["playlist_name"]
    disco_out.append(f"## {pl_name}\n")
    disco_out.append(build_clean_spotify_console(m))
    disco_out.append("\n")

(DOCS_DIR / "discografia.mdx").write_text("\n".join(disco_out), encoding="utf-8")
print("DISCOGRAFIA.MDX PULITA SENZA SCHEDE ISRC!")