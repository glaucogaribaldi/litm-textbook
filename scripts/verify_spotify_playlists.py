import json, time, httpx
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DATABASES_DIR = BASE_DIR / "databases"
tokens = json.loads((DATABASES_DIR / "spotify_user_tokens.json").read_text(encoding="utf-8"))
access_token = tokens["access_token"]
created = json.loads((DATABASES_DIR / "created_spotify_playlists.json").read_text(encoding="utf-8"))
manifest = {p["module"]: p for p in json.loads((DATABASES_DIR / "spotify_playlists_manifest.json").read_text(encoding="utf-8"))}

client = httpx.Client(headers={"Authorization": f"Bearer {access_token}"}, timeout=25.0)
for item in created:
    mod = item["module"]
    pl_id = item["playlist_id"]
    if mod in ("05", "07"):
        uris = manifest[mod]["spotify_uris"]
        put_r = client.put(f"https://api.spotify.com/v1/playlists/{pl_id}/tracks", json={"uris": uris})
        print(f"  [{mod}] Populated {pl_id} -> status {put_r.status_code}")
        time.sleep(0.4)
    r = client.get(f"https://api.spotify.com/v1/playlists/{pl_id}?fields=id,name,tracks.total").json()
    print(f"  [{mod}] {r.get('name')} ({pl_id}) -> {r.get('tracks', {}).get('total')}/18 tracce")
client.close()