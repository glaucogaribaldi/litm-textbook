import json, re
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
CHAPTERS_DIR = BASE_DIR / "chapters"
DOCS_DIR = BASE_DIR / "web_book" / "src" / "content" / "docs"
CAPITOLI_DIR = DOCS_DIR / "capitoli"
CAPITOLI_DIR.mkdir(parents=True, exist_ok=True)

tracks_db = json.loads((BASE_DIR / "databases" / "tracks.json").read_text(encoding="utf-8"))["tracks"]
videos_db = json.loads((BASE_DIR / "databases" / "videos.json").read_text(encoding="utf-8"))["videos"]
images_db = json.loads((BASE_DIR / "databases" / "images.json").read_text(encoding="utf-8"))["images"]
bib_db = json.loads((BASE_DIR / "databases" / "bibliography.json").read_text(encoding="utf-8"))["references"]

print("[*] Conversione capitoli MDX in formato Astro Starlight Academic...")

for mdx_p in sorted(CHAPTERS_DIR.glob("*.mdx")):
    raw = mdx_p.read_text(encoding="utf-8")
    mod_num = mdx_p.stem[:2]
    
    # Estrazione frontmatter
    title = mdx_p.stem
    subtitle = ""
    for line in raw.splitlines():
        if line.startswith("title:"):
            title = line.split(":", 1)[1].strip().strip('"').strip("'")
        if line.startswith("subtitle:"):
            subtitle = line.split(":", 1)[1].strip().strip('"').strip("'")
            
    body_raw = raw.split("---", 2)[2] if len(raw.split("---", 2)) >= 3 else raw
    
    # Pulizia righe
    clean_body = []
    for l in body_raw.splitlines():
        if l.strip().startswith("import ") or "from '" in l or "from \"" in l:
            continue
        if "<header className=" in l or "</header>" in l or "<div className=" in l or "<span className=" in l:
            continue
        clean_body.append(l)
        
    body_str = "\n".join(clean_body)
    
    # Sostituzioni multimediali per Starlight
    # 1. Copertina SVG
    body_str = re.sub(
        r'!\[Copertina[^\]]*\]\([^\)]*\)',
        f'<div style="text-align: center; margin: 2rem 0;"><img src="/audiocorso/assets/covers/litm_{mod_num}_cover.svg" alt="Copertina Modulo {mod_num}" style="max-height: 440px; border-radius: 12px; box-shadow: 0 8px 30px rgba(0,0,0,0.5); border: 1px solid var(--sl-color-gray-5); margin: auto;" /></div>',
        body_str
    )
    
    # 2. Diagrammi Tecnici SVG
    def rep_diag(m):
        src = m.group(1).replace("/assets/", "/audiocorso/assets/")
        return f'<div style="margin: 2rem 0; text-align: center;"><img src="{src}" alt="Diagramma Tecnico" style="width: 100%; border-radius: 10px; border: 1px solid var(--sl-color-gray-5); background: var(--sl-color-black);" /></div>'
    body_str = re.sub(r'<DiagramViewer\s+src="([^"]+)"[^>]*/>', rep_diag, body_str)
    
    # 3. Video YouTube Embeddati
    def rep_vid(m):
        u = m.group(1)
        return f'<div class="video-responsive"><iframe src="{u}" title="Video Didattico d\'Archivio" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>'
    body_str = re.sub(r'<VideoPlayer\s+url="([^"]+)"[^>]*/>', rep_vid, body_str)
    
    # 4. Playlist Spotify con Embed Player nativo per la traccia pilota + card per tutte le 18 tracce
    mod_tracks = [t for t in tracks_db if t["module"] == mod_num]
    pilot_track = mod_tracks[0] if mod_tracks else None
    second_track = mod_tracks[1] if len(mod_tracks) > 1 else None
    
    spotify_html = []
    spotify_html.append('import { Aside, Card, Tabs, TabItem } from "@astrojs/starlight/components";\n')
    spotify_html.append('<Aside type="tip" title="Canone Ufficiale d\'Ascolto LITM">')
    spotify_html.append(f'18 composizioni fondamentali verificate con codice ISRC discografico internazionale, metadati d\'archivio e motivazione tecnica dell\'opera.\n</Aside>\n')
    
    if pilot_track:
        spotify_html.append('### Player d\'Ascolto Diretto (Brano Guida del Capitolo)\n')
        spotify_html.append(f'''
<div class="spotify-embed-card">
  <iframe style="border-radius:12px" src="https://open.spotify.com/embed/track/{pilot_track["spotify_id"]}?utm_source=generator&theme=0" width="100%" height="152" frameBorder="0" allowfullscreen="" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>
</div>
''')
    if second_track:
        spotify_html.append(f'''
<div class="spotify-embed-card">
  <iframe style="border-radius:12px" src="https://open.spotify.com/embed/track/{second_track["spotify_id"]}?utm_source=generator&theme=0" width="100%" height="152" frameBorder="0" allowfullscreen="" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>
</div>
''')
    
    spotify_html.append('### Catalogo Critico delle 18 Tracce del Modulo\n')
    for idx, tr in enumerate(mod_tracks, start=1):
        spotify_html.append(f'''
<div class="track-academic-card">
  <div class="track-academic-head">
    <div>
      <a href="{tr["spotify_url"]}" target="_blank" rel="noopener noreferrer" class="track-academic-title">{idx:02d}. {tr["track_title"]}</a>
      <div class="track-academic-artist">{tr["artist"]} · <em>{tr["album"]}</em> ({tr["release_date"][:4]})</div>
    </div>
    <a href="{tr["spotify_url"]}" target="_blank" rel="noopener noreferrer" style="background: #1DB954; color: #000; font-size: 0.72rem; font-weight: 800; padding: 4px 10px; border-radius: 20px; text-decoration: none; white-space: nowrap;">ASCOLTA SU SPOTIFY ↗</a>
  </div>
  <div style="font-size: 0.78rem; font-family: monospace; color: var(--sl-color-gray-3); margin-top: 0.35rem;">ISRC: <code>{tr["isrc"]}</code> · Durata: {tr["duration_formatted"]} min</div>
  <div class="track-academic-note">{tr["pedagogical_note"]}</div>
</div>
''')
    
    spotify_rendered = "\n".join(spotify_html)
    body_str = re.sub(r'<SpotifyPlaylistWidget[^>]*/>', lambda m: spotify_rendered, body_str)
    
    # 5. Takeaways Asides
    body_str = body_str.replace(":::tip[Punti Chiave del Modulo", '<Aside type="caution" title="Punti Chiave del Modulo')
    body_str = body_str.replace(":::", "</Aside>")
    
    # Frontmatter Starlight
    starlight_mdx = f'''---
title: "{title}"
description: "{subtitle}"
sidebar:
  order: {int(mod_num)}
  badge:
    text: "MOD {mod_num}"
    variant: "note"
---

{body_str}
'''
    
    target_file = CAPITOLI_DIR / f"{mdx_p.stem}.mdx"
    target_file.write_text(starlight_mdx, encoding="utf-8")
    print(f"Starlight Chapter Created: {target_file.name}")

print("\n[*] Tutti gli 8 capitoli convertiti per Astro Starlight!")