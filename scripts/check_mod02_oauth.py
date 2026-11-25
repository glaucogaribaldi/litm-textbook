import json
import requests

tok_file = r"C:\Users\zava\.openclaw\workspace\google_suite\token.json"
cs_file = r"C:\Users\zava\.openclaw\workspace\google_suite\client_secret.json"

tok = json.load(open(tok_file, encoding="utf-8"))
cs_raw = json.load(open(cs_file, encoding="utf-8"))
cs = cs_raw.get("installed") or cs_raw.get("web") or cs_raw

resp = requests.post(
    "https://oauth2.googleapis.com/token",
    data={
        "grant_type": "refresh_token",
        "refresh_token": tok.get("refresh_token"),
        "client_id": tok.get("client_id") or cs.get("client_id"),
        "client_secret": tok.get("client_secret") or cs.get("client_secret"),
    },
    timeout=20,
)
print("TOKEN_STATUS:", resp.status_code)
if resp.status_code == 200:
    at = resp.json()["access_token"]
    hdrs = {"Authorization": f"Bearer {at}"}
    pid2 = "1wj0je6DdL16GnD1XF-PuqeWQWBikatAsbbPi5oGCCPM"
    r_meta = requests.get(
        f"https://www.googleapis.com/drive/v3/files/{pid2}?fields=id,name,mimeType,owners",
        headers=hdrs,
        timeout=20,
    )
    print("MOD02_META:", r_meta.status_code, r_meta.text[:300])

    # Also check Slides API v1 with OAuth project!
    r_sl = requests.get(
        f"https://slides.googleapis.com/v1/presentations/{pid2}",
        headers=hdrs,
        timeout=30,
    )
    print("MOD02_SLIDES_API:", r_sl.status_code, r_sl.text[:300])
else:
    print("ERR:", resp.text[:300])
