import asyncio, base64, json, re, time, urllib.parse
from pathlib import Path
import httpx
from playwright.async_api import async_playwright

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DATABASES_DIR = BASE_DIR / "databases"
ENV_PATH = Path(r"C:\Users\zava\.openclaw\workspace\catalogatore-musicale\.env")

async def get_fresh_code():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://127.0.0.1:18800")
        ctx = browser.contexts[0]
        page = await ctx.new_page()
        auth_url = "https://accounts.spotify.com/authorize?response_type=code&client_id=7e485eb4a59a4b2fba6df8f709cddbb0&scope=playlist-modify-public%20playlist-modify-private%20ugc-image-upload&redirect_uri=https%3A%2F%2Fpianodivino.com%2Faudiocorso%2Fcallback.html"
        await page.goto(auth_url, wait_until="domcontentloaded", timeout=20000)
        await page.wait_for_timeout(1500)
        url = page.url
        await page.close()
        parsed = urllib.parse.urlparse(url)
        qs = urllib.parse.parse_qs(parsed.query)
        return qs.get("code", [None])[0]

def main():
    code = asyncio.run(get_fresh_code())
    if not code:
        raise RuntimeError("Nessun code ottenuto da CDP")
    print("CODE_CAPTURED_LEN:", len(code))

    env_txt = ENV_PATH.read_text(encoding="utf-8")
    cid = re.search(r"SPOTIFY_CLIENT_ID=(.+)", env_txt).group(1).strip()
    csec = re.search(r"SPOTIFY_CLIENT_SECRET=(.+)", env_txt).group(1).strip()
    auth_header = base64.b64encode(f"{cid}:{csec}".encode()).decode()
    redirect_uri = "https://pianodivino.com/audiocorso/callback.html"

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
    print("TOKEN_STATUS:", resp.status_code)
    if resp.status_code != 200:
        print("ERR:", resp.text)
        return
    tokens = resp.json()
    (DATABASES_DIR / "spotify_user_tokens.json").write_text(json.dumps(tokens, indent=2), encoding="utf-8")
    access_token = tokens["access_token"]

    me = httpx.get("https://api.spotify.com/v1/me", headers={"Authorization": f"Bearer {access_token}"}).json()
    user_id = me["id"]
    print("SPOTIFY_USER:", user_id, me.get("display_name"))

    # Controlliamo se esistono già playlist LITM per non duplicarle
    existing_pls = {}
    r_pls = httpx.get("https://api.spotify.com/v1/me/playlists?limit=50", headers={"Authorization": f"Bearer {access_token}"}).json()
    for item in r_pls.get("items", []):
        if item and item.get("name", "").startswith("LITM 0"):
            existing_pls[item["name"][:7]] = item

    manifest = json.loads((DATABASES_DIR / "spotify_playlists_manifest.json").read_text(encoding="utf-8"))
    created_playlists = []

    for pl in manifest:
        mod_num = pl["module"]
        prefix = f"LITM {mod_num}"
        name = pl["playlist_name"]
        desc = f"{pl['description']} — Corso LITM Prof. Giacomo Zavattoni (LIMEC SSML Milano 2026/2027)"
        uris = pl["spotify_uris"]

        if prefix in existing_pls:
            pl_id = existing_pls[prefix]["id"]
            pl_url = existing_pls[prefix]["external_urls"]["spotify"]
            print(f"  [{mod_num}] Esistente: {pl_id} -> Aggiornamento tracce...")
            httpx.put(
                f"https://api.spotify.com/v1/playlists/{pl_id}/tracks",
                headers={"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"},
                json={"uris": uris[:100]},
                timeout=15.0
            )
        else:
            cr_resp = httpx.post(
                f"https://api.spotify.com/v1/users/{user_id}/playlists",
                headers={"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"},
                json={"name": name, "description": desc, "public": True},
                timeout=15.0
            )
            pl_data = cr_resp.json()
            pl_id = pl_data["id"]
            pl_url = pl_data["external_urls"]["spotify"]
            print(f"  [{mod_num}] Creata nuova playlist: {pl_id} | {pl_url}")
            add_r = httpx.post(
                f"https://api.spotify.com/v1/playlists/{pl_id}/tracks",
                headers={"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"},
                json={"uris": uris[:100]},
                timeout=15.0
            )
            print(f"  [{mod_num}] Aggiunte {len(uris)} tracce -> status {add_r.status_code}")

        created_playlists.append({
            "module": mod_num,
            "playlist_name": name,
            "playlist_id": pl_id,
            "playlist_url": pl_url,
            "embed_url": f"https://open.spotify.com/embed/playlist/{pl_id}?utm_source=generator&theme=0",
            "tracks_count": len(uris)
        })
        time.sleep(0.3)

    (DATABASES_DIR / "created_spotify_playlists.json").write_text(
        json.dumps(created_playlists, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("ALL_8_SPOTIFY_PLAYLISTS_READY!")

if __name__ == "__main__":
    main()