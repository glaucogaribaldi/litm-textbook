import json
from pathlib import Path
from google.oauth2 import service_account
from googleapiclient.discovery import build

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
WS_ROOT = Path("/home/pianodivino/.openclaw/workspace")
sa_path = WS_ROOT / "gsheet_sa_key.json"
DOC_ID = "1y3Ikervse76LBviHeakCWtOwHDlw8NGaw9NwLPDCPoE"

creds = service_account.Credentials.from_service_account_file(
    str(sa_path),
    scopes=["https://www.googleapis.com/auth/drive", "https://www.googleapis.com/auth/documents"]
)
docs_svc = build("docs", "v1", credentials=creds)
drive_svc = build("drive", "v3", credentials=creds)

doc = docs_svc.documents().get(documentId=DOC_ID).execute()
content = doc.get("body", {}).get("content", [])
end_idx = content[-1]["endIndex"]
print("Current doc length:", end_idx)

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

lines = [
    "BANCA DATI ESAME UFFICIALE LITM — 120 DOMANDE E RISPOSTE ESATTE (15 PER CAPITOLO)",
    "Corso: Laboratorio di Innovazione e Tecnologia Musicale (LITM) — Tecnologia e Creatività",
    "Docente: Prof. Giacomo Zavattoni · LIMEC SSML Milano (A.A. 2026/2027)",
    "Sito Live: https://pianodivino.com/audiocorso/test-esame/",
    "Regole d'Esame: 16 domande estratte a sorte (2 per ciascuno degli 8 capitoli) · Timer: 25 minuti · Voto: 0–100 (6,25 punti per risposta esatta, sufficienza 60/100, zero penalità) · 5 Opzioni per domanda (A, B, C, D rimescolate + E fissa 'Nessuna delle risposte precedenti').",
    "================================================================================",
    ""
]

by_chap = {}
for q in db["questions"]:
    by_chap.setdefault(q["chapter"], []).append(q)

g_num = 1
for ch in sorted(by_chap.keys()):
    lines.append(f"■ {CHAPTER_TITLES[ch]} (15 QUESITI)")
    lines.append("--------------------------------------------------------------------------------")
    for idx, q in enumerate(by_chap[ch], start=1):
        c_idx = q["correct"]
        c_let = LETTERS[c_idx]
        c_txt = q["options"][c_idx]
        lines.append(f"{g_num}. [{q['id'].upper()} | Cap. {ch} - Q.{idx}/15] {q['question']}")
        for o_i, opt in enumerate(q["options"]):
            l_str = LETTERS[o_i]
            if o_i == c_idx:
                lines.append(f"   ✅ {l_str}) {opt}  <-- [RISPOSTA ESATTA]")
            else:
                lines.append(f"      {l_str}) {opt}")
        lines.append(f"   ► RISPOSTA CORRETTA: {c_let}) {c_txt}")
        lines.append(f"   ► Spiegazione didattica: {q['explanation']}")
        lines.append("")
        g_num += 1
    lines.append("")

lines.append("================================================================================")
lines.append("APPENDICE — ARCHITETTURA E MASTER PROMPT ORIGINALE DEL LIBRO DIGITALE LITM")
lines.append("================================================================================")
lines.append("")

full_text_to_insert = "\n".join(lines)

# Insert right at the top of the document (index 1) so Giacomo sees all 120 questions immediately upon opening!
docs_svc.documents().batchUpdate(
    documentId=DOC_ID,
    body={
        "requests": [
            {
                "insertText": {
                    "location": {"index": 1},
                    "text": full_text_to_insert
                }
            },
            {
                "updateParagraphStyle": {
                    "range": {"startIndex": 1, "endIndex": 83},
                    "paragraphStyle": {"namedStyleType": "HEADING_1"},
                    "fields": "namedStyleType"
                }
            }
        ]
    }
).execute()

drive_svc.files().update(
    fileId=DOC_ID,
    body={"name": "LITM — Banca Dati Esame (120 Domande e Risposte Esatte) & Master Doc"}
).execute()
print("SUCCESSFULLY_UPDATED_GDOC:", f"https://docs.google.com/document/d/{DOC_ID}/edit")