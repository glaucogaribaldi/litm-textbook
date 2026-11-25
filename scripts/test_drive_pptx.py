import io, json, zipfile
from google.oauth2 import service_account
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

for m, pid in slides:
    try:
        meta = drive_sa.files().get(fileId=pid, fields="id,name,mimeType").execute()
        pptx_bytes = drive_sa.files().export(
            fileId=pid,
            mimeType="application/vnd.openxmlformats-officedocument.presentationml.presentation"
        ).execute()
        zf = zipfile.ZipFile(io.BytesIO(pptx_bytes))
        slide_files = [n for n in zf.namelist() if n.startswith("ppt/slides/slide") and n.endswith(".xml")]
        notes_files = [n for n in zf.namelist() if n.startswith("ppt/notesSlides/notesSlide") and n.endswith(".xml")]
        media_files = [n for n in zf.namelist() if n.startswith("ppt/media/")]
        print(f"Mod {m}: OK '{meta.get('name')}' -> {len(pptx_bytes)//1024} KB | slides={len(slide_files)} | notes={len(notes_files)} | media={len(media_files)}")
    except Exception as e:
        print(f"Mod {m}: ERR -> {str(e)[:180]}")
