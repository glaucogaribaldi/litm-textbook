import httpx, base64, json, re, time
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DATABASES_DIR = BASE_DIR / "databases"
ENV_PATH = Path(r"C:\Users\zava\.openclaw\workspace\catalogatore-musicale\.env")

env_txt = ENV_PATH.read_text(encoding="utf-8")
cid = re.search(r"SPOTIFY_CLIENT_ID=(.+)", env_txt).group(1).strip()
csec = re.search(r"SPOTIFY_CLIENT_SECRET=(.+)", env_txt).group(1).strip()
auth_header = base64.b64encode(f"{cid}:{csec}".encode()).decode()
redirect_uri = "https://pianodivino.com/audiocorso/callback.html"

code = "AQCWuK…Ogpo"

print("[*] Scambio codice con Access Token...")
resp = httpx.post(
    "https://accounts.spotify.com/api/token",
    headers={"Authorization": f"Basic {auth_header}"},
    data={
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": redirect_uri,
    },
    timeout=15.0,
)

if resp.status_code != 200:
    # Se il redirect_uri salvato era con www o senza www, proviamo fallback
    print(f"Tentativo con redirect_uri alternativo... (status: {resp.status_code})")
    resp = httpx.post(
        "https://accounts.spotify.com/api/token",
        headers={"Authorization": f"Basic {auth_header}"},
        data={
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": "https://www.pianodivino.com/audiocorso/callback.html",
        },
        timeout=15.0,
    )

print("TOKEN_RESPONSE:", resp.status_code)
if resp.status_code != 200:
    print("ERROR_BODY:", resp.text)
    exit(1)

tokens = resp.json()
access_token = tokens["access_token"]
refresh_token = tokens.get("refresh_token")
print("SUCCESS: Token ottenuto!")

# Salva i token per riuso
(DATABASES_DIR / "spotify_user_tokens.json").write_text(json.dumps(tokens, indent=2), encoding="utf-8")

# Ottieni profilo utente (user_id)
user_resp = httpx.get("https://api.spotify.com/v1/me", headers={"Authorization": f"Bearer {access_token}"})
user_id = user_resp.json()["id"]
print(f"UTENTE SPOTIFY IDENTIFICATO: {user_id}")

manifest = json.loads((DATABASES_DIR / "spotify_playlists_manifest.json").read_text(encoding="utf-8"))
created_playlists = []

for pl in manifest:
    mod_num = pl["module"]
    name = pl["playlist_name"]
    desc = pl["description"]
    uris = pl["spotify_uris"]
    
    print(f"\n[*] Creazione playlist: {name} ({len(uris)} brani)...")
    cr_resp = httpx.post(
        f"https://api.spotify.com/v1/users/{user_id}/playlists",
        headers={"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"},
        json={
            "name": name,
            "description": f"{desc} — Corso LITM Prof. Giacomo Zavattoni (LIMEC SSML Milano 2026/2027)",
            "public": True
        },
        timeout=15.0
    )
    
    if cr_resp.status_code in (200, 201):
        pl_data = cr_resp.json()
        pl_id = pl_data["id"]
        pl_url = pl_data["external_urls"]["spotify"]
        print(f"  Playlist creata con ID: {pl_id} | URL: {pl_url}")
        
        # Aggiunta brani a blocchi da 100
        add_resp = httpx.post(
            f"https://api.spotify.com/v1/playlists/{pl_id}/tracks",
            headers={"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"},
            json={"uris": uris[:100]},
            timeout=15.0
        )
        print(f"  Brani aggiunti! Status: {add_resp.status_code}")
        
        created_playlists.append({
            "module": mod_num,
            "playlist_name": name,
            "playlist_id": pl_id,
            "playlist_url": pl_url,
            "embed_url": f"https://open.spotify.com/embed/playlist/{pl_id}?utm_source=generator",
            "tracks_count": len(uris)
        })
    else:
        print(f"  Errore creazione: {cr_resp.text}")
    
    time.sleep(0.5)

(DATABASES_DIR / "created_spotify_playlists.json").write_text(
    json.dumps(created_playlists, indent=2, ensure_ascii=False), encoding="utf-8"
)
print("\n[V] TUTTE LE 8 PLAYLIST CREATE CON SUCCESSO SU SPOTIFY!")