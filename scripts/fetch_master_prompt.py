import json
from pathlib import Path
from google.oauth2 import service_account
from googleapiclient.discovery import build

DOC_ID = "1y3Ikervse76LBviHeakCWtOwHDlw8NGaw9NwLPDCPoE"
SA_KEY_PATH = Path(r"C:\Users\zava\.openclaw\workspace\gsheet_sa_key.json")
TARGET_FILE = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\PROMPT_ORIGINALE_MEMORIA.md")

creds = service_account.Credentials.from_service_account_file(str(SA_KEY_PATH), scopes=["https://www.googleapis.com/auth/documents.readonly"])
service = build("docs", "v1", credentials=creds)
doc = service.documents().get(documentId=DOC_ID).execute()

lines = []
for element in doc.get("body", {}).get("content", []):
    if "paragraph" in element:
        p_text = "".join(el.get("textRun", {}).get("content", "") for el in element["paragraph"].get("elements", []))
        lines.append(p_text)

full_text = "".join(lines)
TARGET_FILE.write_text(full_text, encoding="utf-8")
print("PROMPT_FETCHED_BYTES:", len(full_text))
print("FIRST_500_CHARS:")
print(full_text[:500])