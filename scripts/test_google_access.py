import json
from google.oauth2 import service_account
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

slides = [
    ("01", "1aWyKWcRjN2uIl4NiGTpAe_cRbZ2-umdOMN3YxolRuOw"),
    ("02", "1wj0je6DdL16GnD1XF-PuqeWQWBikatAsbbPi5oGCCPM"),
    ("03", "1bOp2lurUa70liU7g8gx1ACIu3yTSurtoqb82bofZEWo"),
    ("04", "1aBxzvyfbAKJExaRd0fhROM8STCM7E3Wj7PDdtYCT05E"),
    ("05", "1YXhFjYQxN_N8Nx8QWSY2fviHmziVMZkU45s1lwRdGow"),
    ("06", "1Ut4b0wg0YkxG57CJXmwQjCqx39-fi7atJ8ZJd_8OxZw"),
    ("07", "1qER-qhE5AaHoHlWnovpxc6JngsQLJldSBBlJ8rYGtfc"),
    ("08", "1HrJLDGzWLeOgoqvQpn4jiIM_gmcXlfATlj8BXUVzQFM"),
]

sa_path = r"C:\Users\zava\.openclaw\workspace\gsheet_sa_key.json"
sc = service_account.Credentials.from_service_account_file(
    sa_path, scopes=["https://www.googleapis.com/auth/drive.readonly"]
)
drive_sa = build("drive", "v3", credentials=sc)

print("--- TESTING SA DRIVE ACCESS ---")
for m, pid in slides:
    try:
        meta = drive_sa.files().get(fileId=pid, fields="id,name,mimeType,owners").execute()
        print(f"SA Mod {m}: OK -> {meta.get('name')}")
    except Exception as e:
        print(f"SA Mod {m}: ERR -> {str(e)[:140]}")

tok = json.load(open(r"C:\Users\zava\.openclaw\workspace\google_suite\token.json", encoding="utf-8"))
cs = json.load(open(r"C:\Users\zava\.openclaw\workspace\google_suite\client_secret.json", encoding="utf-8"))
cs_inner = cs.get("installed") or cs.get("web") or cs
print("\nTOKEN KEYS:", list(tok.keys()), "CS PROJECT:", cs_inner.get("project_id"))

creds = Credentials(
    token=tok.get("token") or tok.get("access_token"),
    refresh_token=tok.get("refresh_token"),
    token_uri=tok.get("token_uri") or cs_inner.get("token_uri") or "https://oauth2.googleapis.com/token",
    client_id=tok.get("client_id") or cs_inner.get("client_id"),
    client_secret=tok.get("client_secret") or cs_inner.get("client_secret"),
    scopes=tok.get("scopes"),
)
try:
    if not creds.valid and creds.refresh_token:
        ***))
    print("OAUTH VALID:", creds.valid)
    drive_oa = build("drive", "v3", credentials=creds)
    slides_oa = build("slides", "v1", credentials=creds)
    print("--- TESTING OAUTH SLIDES & DRIVE ACCESS ---")
    for m, pid in slides:
        try:
            p = slides_oa.presentations().get(presentationId=pid).execute()
            print(f"OAUTH SLIDES API Mod {m}: OK -> {p.get('title')} ({len(p.get('slides', []))} slides)")
        except Exception as e:
            try:
                meta = drive_oa.files().get(fileId=pid, fields="id,name").execute()
                print(f"OAUTH DRIVE Mod {m}: OK -> {meta.get('name')} | Slides API err: {str(e)[:90]}")
            except Exception as e2:
                print(f"OAUTH Mod {m}: BOTH ERR -> {str(e2)[:140]}")
except Exception as eo:
    print("OAUTH REFRESH ERR:", eo)
