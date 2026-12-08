import json, subprocess, urllib.request
from pathlib import Path
from google.oauth2 import service_account
from googleapiclient.discovery import build

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
WS_ROOT = Path("/home/pianodivino/.openclaw/workspace")
sa_path = WS_ROOT / "gsheet_sa_key.json"

# 1. Build structured HTML/Text for the 120 Exam Questions
db = json.loads((BASE / "databases" / "exam_questions.json").read_text(encoding="utf-8"))
CHAPTER_TITLES = {
    "01": "CAPITOLO 01 — Musica, tecnica e creatività: le origini",
    "02": "CAPITOLO 02 — Dalla tradizione orale alla notazione musicale",
    "03": "CAPITOLO 03 — La nascita della registrazione sonora",
    "04": "CAPITOLO 04 — Nastro magnetico, montaggio e studio di registrazione",
    "05": "CAPITOLO 05 — Laboratorio in studio: ascolto, segnale e costruzione del suono",
    "06": "CAPITOLO 06 — Strumenti elettronici, sintetizzatori e MIDI",
    "07": "CAPITOLO 07 — Campionamento, remix e cultura del riuso",
    "08": "CAPITOLO 08 — Audio digitale, DAW e home studio"
}
LETTERS = ["A", "B", "C", "D", "E"]

md_lines = [
    "# BANCA DATI ESAME UFFICIALE LITM — 120 QUESITI CERTIFICATI (15 PER CAPITOLO)",
    "**Corso:** Laboratorio di Innovazione e Tecnologia Musicale (LITM) — Tecnologia e Creatività",
    "**Docente:** Prof. Giacomo Zavattoni · LIMEC SSML Milano (A.A. 2026/2027)",
    "**Regole d'Esame:** Estrazione randomizzata di **16 domande** (2 per ciascuno degli 8 capitoli) · **Timer:** 25 minuti · **Voto:** da 0 a 100 (6,25 punti per risposta esatta, soglia di superamento 60/100) · **5 Opzioni per domanda** (A, B, C, D randomizzate + E fissa *Nessuna delle risposte precedenti*).",
    ""
]

html_lines = [
    "<html><head><meta charset='utf-8'></head><body style='font-family:Arial,sans-serif;line-height:1.5;'>",
    "<h1>BANCA DATI ESAME UFFICIALE LITM — 120 QUESITI CERTIFICATI (15 PER CAPITOLO)</h1>",
    "<p><b>Corso:</b> Laboratorio di Innovazione e Tecnologia Musicale (LITM) — Tecnologia e Creatività<br>",
    "<b>Docente:</b> Prof. Giacomo Zavattoni · LIMEC SSML Milano (A.A. 2026/2027)<br>",
    "<b>Regolamento:</b> Estrazione randomizzata di <b>16 domande</b> (2 per ciascuno degli 8 capitoli) · <b>Timer:</b> 25 minuti · <b>Voto:</b> scala 0–100 (6,25 punti per risposta esatta, sufficienza 60/100).</p><hr>"
]

by_chap = {}
for q in db["questions"]:
    by_chap.setdefault(q["chapter"], []).append(q)

global_num = 1
for ch in sorted(by_chap.keys()):
    md_lines.append(f"## {CHAPTER_TITLES[ch]} (15 Domande)")
    md_lines.append("")
    html_lines.append(f"<h2>{CHAPTER_TITLES[ch]} (15 Domande)</h2>")
    for idx, q in enumerate(by_chap[ch], start=1):
        corr_idx = q["correct"]
        corr_letter = LETTERS[corr_idx]
        corr_text = q["options"][corr_idx]
        md_lines.append(f"### {global_num}. [{q['id'].upper()}] (Cap. {ch} · Quesito {idx}/15) {q['question']}")
        html_lines.append(f"<h3>{global_num}. [{q['id'].upper()}] (Cap. {ch} · Quesito {idx}/15) {q['question']}</h3><ul>")
        for o_i, opt in enumerate(q["options"]):
            let_str = LETTERS[o_i]
            if o_i == corr_idx:
                md_lines.append(f"- **{let_str}) {opt}  ✅ [RISPOSTA ESATTA]**")
                html_lines.append(f"<li><b style='color:#1a7f37;'>{let_str}) {opt} — [RISPOSTA ESATTA]</b></li>")
            else:
                md_lines.append(f"- {let_str}) {opt}")
                html_lines.append(f"<li>{let_str}) {opt}</li>")
        html_lines.append("</ul>")
        md_lines.append(f"- **Risposta corretta:** **{corr_letter}) {corr_text}**")
        md_lines.append(f"- *Spiegazione didattica:* {q['explanation']}")
        md_lines.append("")
        html_lines.append(f"<p><b>Risposta corretta:</b> <span style='color:#1a7f37;font-weight:bold;'>{corr_letter}) {corr_text}</span><br><i>Spiegazione didattica:</i> {q['explanation']}</p><hr>")
        global_num += 1

html_lines.append("</body></html>")
(BASE / "BANCA_DATI_ESAME_120_DOMANDE.md").write_text("\n".join(md_lines), encoding="utf-8")
html_path = BASE / "BANCA_DATI_ESAME_120_DOMANDE.html"
html_path.write_text("\n".join(html_lines), encoding="utf-8")
print("Saved BANCA_DATI_ESAME_120_DOMANDE.md and .html!")

# Try creating/uploading a Google Doc via Drive API using HTML import to Google Docs mimeType
creds = service_account.Credentials.from_service_account_file(
    str(sa_path),
    scopes=["https://www.googleapis.com/auth/drive", "https://www.googleapis.com/auth/documents"]
)
drive = build("drive", "v3", credentials=creds)
from googleapiclient.http import MediaFileUpload

doc_id = None
try:
    file_metadata = {
        "name": "LITM — Banca Dati Esame Ufficiale (120 Domande e Risposte Esatte - Prof. Giacomo Zavattoni)",
        "mimeType": "application/vnd.google-apps.document"
    }
    media = MediaFileUpload(str(html_path), mimetype="text/html", resumable=True)
    gfile = drive.files().create(body=file_metadata, media_body=media, fields="id,webViewLink").execute()
    doc_id = gfile["id"]
    print("CREATED_NEW_GDOC:", doc_id, gfile.get("webViewLink"))
except Exception as e:
    print("CREATE_NEW_GDOC_ERR:", e)
    # Check permissions on existing doc 1y3Ikervse76LBviHeakCWtOwHDlw8NGaw9NwLPDCPoE
    info = drive.files().get(fileId="1y3Ikervse76LBviHeakCWtOwHDlw8NGaw9NwLPDCPoE", fields="id,name,owners,permissions,capabilities").execute()
    print("EXISTING_DOC_INFO:", json.dumps(info, indent=2))

if doc_id:
    # Share with zavattoni.giacomo@gmail.com and totallyinnovationsrl@gmail.com and anyone with link as writer
    for email in ("zavattoni.giacomo@gmail.com", "totallyinnovationsrl@gmail.com"):
        try:
            drive.permissions().create(
                fileId=doc_id,
                body={"type": "user", "role": "writer", "emailAddress": email},
                sendNotificationEmail=False
            ).execute()
            print("Shared writer with:", email)
        except Exception as pe:
            print("Share user err:", email, pe)
    try:
        drive.permissions().create(
            fileId=doc_id,
            body={"type": "anyone", "role": "writer"}
        ).execute()
        print("Shared anyone with link as writer!")
    except Exception as pe:
        print("Share anyone err:", pe)