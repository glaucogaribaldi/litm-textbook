import json, re
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DATABASES_DIR = BASE_DIR / "databases"
DOCS_DIR = BASE_DIR / "web_book" / "src" / "content" / "docs"
CAPITOLI_DIR = DOCS_DIR / "capitoli"
CHAPTERS_ROOT = BASE_DIR / "chapters"

created_pls = {p["module"]: p for p in json.loads((DATABASES_DIR / "created_spotify_playlists.json").read_text(encoding="utf-8"))}
manifest_pls = {p["module"]: p for p in json.loads((DATABASES_DIR / "spotify_playlists_manifest.json").read_text(encoding="utf-8"))}

def build_spotify_console_html(mod_num):
    pl_info = created_pls[mod_num]
    man_info = manifest_pls[mod_num]
    pl_id = pl_info["playlist_id"]
    pl_url = pl_info["playlist_url"]
    pl_name = pl_info["playlist_name"]
    dur_min = man_info["total_duration_minutes"]
    tracks = man_info["tracks"]

    rows_html = []
    for idx, tr in enumerate(tracks, start=1):
        cover = tr.get("album_cover_url") or f"/audiocorso/assets/covers/litm_{mod_num}_cover.svg"
        year = (tr.get("release_date") or "")[:4]
        isrc = tr.get("isrc") or "N/D"
        dur = tr.get("duration_formatted") or ""
        t_url = tr.get("spotify_url") or pl_url
        t_title = (tr.get("track_title") or "").replace('"', "&quot;")
        t_artist = (tr.get("artist") or "").replace('"', "&quot;")
        t_album = (tr.get("album") or "").replace('"', "&quot;")
        t_note = (tr.get("pedagogical_note") or "").replace('"', "&quot;")

        rows_html.append(f"""  <div class="litm-track-row">
    <img src="{cover}" alt="{t_album}" class="litm-track-cover" loading="lazy" />
    <div class="litm-track-main">
      <div class="litm-track-title-line">
        <span class="litm-track-num">{idx:02d}</span>
        <a href="{t_url}" target="_blank" rel="noopener noreferrer" class="litm-track-name">{t_title}</a>
      </div>
      <div class="litm-track-sub">{t_artist} · <em>{t_album}</em> ({year})</div>
      <div class="litm-track-note">{t_note}</div>
    </div>
    <div class="litm-track-badges">
      <span class="litm-isrc-pill">ISRC {isrc}</span>
      <span class="litm-dur-pill">{dur}</span>
    </div>
  </div>""")

    tracks_joined = "\n".join(rows_html)
    return f"""<div class="litm-spotify-console">
  <div class="litm-spotify-header">
    <div>
      <span class="litm-spotify-badge">● Spotify Official Course Playlist · 18 Brani</span>
      <div class="litm-spotify-title">{pl_name}</div>
      <p class="litm-spotify-meta">Curatela: Prof. Giacomo Zavattoni · Durata complessiva: {dur_min} min · ID: <code>{pl_id}</code></p>
    </div>
    <a href="{pl_url}" target="_blank" rel="noopener noreferrer" class="litm-spotify-open-btn">APRI PLAYLIST IN SPOTIFY ↗</a>
  </div>
  <div class="litm-spotify-master-iframe">
    <iframe style="border-radius:12px; display:block;" src="https://open.spotify.com/embed/playlist/{pl_id}?utm_source=generator&theme=0" width="100%" height="500" frameBorder="0" allowfullscreen="" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy" title="{pl_name}"></iframe>
  </div>
  <details open style="margin-top: 0.75rem;">
    <summary style="cursor: pointer; font-weight: 700; color: #79c0ff; font-size: 0.95rem; margin-bottom: 0.75rem;">Schede Discografiche, Codici ISRC & Note Critiche d'Ascolto (18 Tracce)</summary>
    <div class="litm-tracklist-grid">
{tracks_joined}
    </div>
  </details>
</div>"""

# Aggiorniamo subito discografia.mdx con gli 8 Master Playlist Players!
disco_out = [
    "---",
    'title: "Discografia Ufficiale & Playlist Spotify (144 Brani)"',
    'description: "Le 8 Playlist Spotify ufficiali del corso con player interattivo integrato, copertine album, codici ISRC e note critiche d\'ascolto"',
    "---",
    "",
    '<div class="litm-callout litm-callout-tip"><strong>Canone Discografico Ufficiale LITM (144 Opere):</strong> Tutte le 8 playlist del corso sono pubblicate su Spotify con player multi-traccia incorporato qui sotto e catalogate con codice internazionale ISRC.</div>',
    ""
]
for m in ("01","02","03","04","05","06","07","08"):
    pl_name = created_pls[m]["playlist_name"]
    disco_out.append(f"## {pl_name}\n")
    disco_out.append(build_spotify_console_html(m))
    disco_out.append("\n---\n")

(DOCS_DIR / "discografia.mdx").write_text("\n".join(disco_out), encoding="utf-8")
print("DISCOGRAFIA.MDX AGGIORNATA CON GLI 8 MASTER PLAYLIST PLAYERS!")

if __name__ == "__main__":
    for ch_file in sorted(CAPITOLI_DIR.glob("*.mdx")):
        mod_num = ch_file.stem[:2]
        txt = ch_file.read_text(encoding="utf-8")
        console_html = build_spotify_console_html(mod_num)
        if f"<!-- SPOTIFY_PLAYLIST_PLAYER_MOD_{mod_num} -->" in txt:
            txt = txt.replace(f"<!-- SPOTIFY_PLAYLIST_PLAYER_MOD_{mod_num} -->", console_html)
            ch_file.write_text(txt, encoding="utf-8")
            (CHAPTERS_ROOT / ch_file.name).write_text(txt, encoding="utf-8")
            print(f"  [{mod_num}] Injected Master Spotify Console via placeholder in {ch_file.name}")