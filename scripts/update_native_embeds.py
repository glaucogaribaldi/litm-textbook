import json, re, ftplib
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
CHAPTERS_DIR = BASE_DIR / "chapters"
DIST_DIR = BASE_DIR / "exports" / "dist_web"
tracks_db = json.loads((BASE_DIR / "databases" / "tracks.json").read_text(encoding="utf-8"))["tracks"]

print("[*] Aggiornamento dei capitoli con veri Player Embed nativi Spotify...")

for h in DIST_DIR.glob("0*.html"):
    mod_num = h.stem[:2]
    mod_tracks = [t for t in tracks_db if t["module"] == mod_num]
    content = h.read_text(encoding="utf-8")
    
    # Creiamo il blocco embed ricco con player Spotify interattivo per i primi brani e card con preview per tutti
    embed_blocks = []
    embed_blocks.append('<div class="callout" style="border-left-color: #1DB954; background: rgba(29,185,84,0.12); margin: 28px 0 16px;">')
    embed_blocks.append(f'  <div class="callout-title" style="color: #1DB954; font-size: 17px;">🎧 Canone d\'Ascolto Spotify Ufficiale: LITM {mod_num}</div>')
    embed_blocks.append('  <p style="margin: 0; font-size: 14px; color: #C9D1D9;">Ascolta direttamente i brani analizzati con i player incorporati o riproducili nella tua app Spotify.</p>')
    embed_blocks.append('</div>')
    
    # Player embed ufficiale per i primi 2 brani storici fondamentali del capitolo
    embed_blocks.append('<div style="margin: 20px 0; display: flex; flex-direction: column; gap: 14px;">')
    for tr in mod_tracks[:2]:
        embed_blocks.append(f'''
          <div style="border-radius: 12px; overflow: hidden; border: 1px solid var(--border); background: #000;">
            <iframe style="border-radius:12px" src="https://open.spotify.com/embed/track/{tr["spotify_id"]}?utm_source=generator&theme=0" width="100%" height="152" frameBorder="0" allowfullscreen="" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>
          </div>
        ''')
    embed_blocks.append('</div>')
    
    # Elenco completo delle 18 tracce con pulsante di ascolto diretto
    embed_blocks.append('<div class="track-grid">')
    for idx, tr in enumerate(mod_tracks, start=1):
        embed_blocks.append(f'''
          <div class="track-item">
            <div class="track-head">
              <div>
                <a href="{tr["spotify_url"]}" target="_blank" class="track-title">{idx:02d}. {tr["track_title"]}</a>
                <div class="track-artist">{tr["artist"]} · {tr["album"]} ({tr["release_date"][:4]})</div>
              </div>
              <a href="{tr["spotify_url"]}" target="_blank" style="background: #1DB954; color: #000; font-family: var(--font-ui); font-size: 11px; font-weight: 800; padding: 4px 10px; border-radius: 20px; text-decoration: none; display: inline-flex; align-items: center; gap: 4px;">▶ APRI IN SPOTIFY</a>
            </div>
            <div style="display: flex; gap: 10px; align-items: center; margin-top: 4px;">
              <span class="isrc-tag">ISRC: {tr["isrc"]}</span>
              <span style="font-family: var(--font-mono); font-size: 11px; color: var(--text-muted);">{tr["duration_formatted"]} min</span>
            </div>
            <div class="track-note">{tr["pedagogical_note"]}</div>
          </div>
        ''')
    embed_blocks.append('</div>')
    
    new_embed_html = "\n".join(embed_blocks)
    
    # Sostituiamo il vecchio blocco track-grid
    p_start = content.find('<div class="callout" style="border-left-color: #1DB954;')
    if p_start != -1:
        p_end = content.find('</div>\n<h2>14. Guida', p_start)
        if p_end != -1:
            content = content[:p_start] + new_embed_html + content[p_end+6:]
            h.write_text(content, encoding="utf-8")
            print(f"  Capitolo {mod_num} aggiornato con Player Embed nativi!")

# Carica i file aggiornati su FTP
print("\n[*] Upload su pianodivino.com/audiocorso via FTP...")
cfg = json.loads(Path(r"C:\Users\zava\.openclaw\workspace\feltrinelli_vintage\ftp_config.json").read_text(encoding="utf-8"))
ftp = ftplib.FTP(cfg["host"], timeout=30)
ftp.login(cfg["user"], cfg["password"])
ftp.cwd("www.pianodivino.com/audiocorso")
for h in DIST_DIR.glob("0*.html"):
    with open(h, "rb") as f:
        ftp.storbinary(f"STOR {h.name}", f)
    print(f"  Uploaded: {h.name}")
ftp.quit()
print("\nAGGIORNAMENTO COMPLETATO!")