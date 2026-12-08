import json, re, shutil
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

for ch_file in sorted(CAPITOLI_DIR.glob("*.mdx")):
    mod_num = ch_file.stem[:2]
    txt = ch_file.read_text(encoding="utf-8")
    parts = txt.split("---", 2)
    fm = parts[1]
    body = parts[2]

    # Sostituisci deterministica tra <div class="litm-spotify-console"> e ## 7.
    i_start = body.find('<div class="litm-spotify-console">')
    i_sec7 = body.find("## 7.")
    if i_start != -1 and i_sec7 != -1 and i_start < i_sec7:
        body = body[:i_start] + build_clean_spotify_console(mod_num) + "\n\n" + body[i_sec7:]
        print(f"  [{mod_num}] Replaced Spotify console cleanly (removed ISRC details)!")
    else:
        print(f"  [{mod_num}] WARNING: i_start={i_start}, i_sec7={i_sec7}")

    new_txt = f"---{fm}---{body}"
    ch_file.write_text(new_txt, encoding="utf-8")
    (CHAPTERS_ROOT / ch_file.name).write_text(new_txt, encoding="utf-8")
    print(f"  [{mod_num}] Verified HAS_DETAILS={'Schede Discografiche' in new_txt} | HAS_FOOTER={'litm-bottom-reference' in new_txt}")

# Rimuovi cache .astro e dist
for dname in (".astro", "dist"):
    dp = BASE_DIR / "web_book" / dname
    if dp.exists():
        shutil.rmtree(dp)
        print(f"Purged {dname}")