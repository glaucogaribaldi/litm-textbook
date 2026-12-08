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

# Locate the separator line right before "APPENDICE — ARCHITETTURA E MASTER PROMPT"
delete_end = None
prev_start = None
for el in content:
    if "paragraph" in el:
        txt = "".join(r.get("textRun", {}).get("content", "") for r in el["paragraph"].get("elements", []))
        if "APPENDICE" in txt and "MASTER PROMPT" in txt:
            delete_end = prev_start if prev_start and prev_start > 1 else el["startIndex"]
            break
        prev_start = el["startIndex"]

if delete_end is None:
    delete_end = content[-1]["endIndex"] - 1

print("Deleting old exam block from index 1 to", delete_end)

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
    "BANCA DATI ESAME LITM — 120 DOMANDE SEMPLIFICATE E RISPOSTE ESATTE (15 PER CAPITOLO)",
    "Corso: Laboratorio di Innovazione e Tecnologia Musicale (LITM) — Tecnologia e Creatività",
    "Docente: Prof. Giacomo Zavattoni · LIMEC SSML Milano (A.A. 2026/2027)",
    "Simulatore Live: https://www.pianodivino.com/audiocorso/test-esame/",
    "Regole d'Esame: 16 domande estratte a sorte (2 per ciascuno degli 8 capitoli) · Timer: 25 minuti · Voto: 0–100 (6,25 punti per risposta esatta, sufficienza 60/100, zero penalità) · 5 Opzioni per domanda (A, B, C, D rimescolate + E fissa «Nessuna delle risposte precedenti»).",
    "================================================================================",
    ""
]

by_chap = {}
for q in db["questions"]:
    by_chap.setdefault(q["chapter"], []).append(q)

g_num = 1
for ch in sorted(by_chap.keys()):
    lines.append(f"■ {CHAPTER_TITLES[ch]} (15 DOMANDE)")
    lines.append("--------------------------------------------------------------------------------")
    for idx, q in enumerate(by_chap[ch], start=1):
        c_idx = q["correct"]
        c_let = LETTERS[c_idx]
        c_txt = q["options"][c_idx]
        lines.append(f"{g_num}. [{q['id'].upper()} | Cap. {ch} · {idx}/15] {q['question']}")
        for o_i, opt in enumerate(q["options"]):
            l_str = LETTERS[o_i]
            if o_i == c_idx:
                lines.append(f"   ✅ {l_str}) {opt}  <-- [RISPOSTA ESATTA]")
            else:
                lines.append(f"      {l_str}) {opt}")
        lines.append(f"   ► Risposta corretta: {c_let}) {c_txt}")
        lines.append(f"   ► Nota: {q['explanation']}")
        lines.append("")
        g_num += 1
    lines.append("")

new_text = "\n".join(lines) + "\n"

requests = []
if delete_end > 1:
    requests.append({
        "deleteContentRange": {
            "range": {"startIndex": 1, "endIndex": delete_end}
        }
    })
requests.append({
    "insertText": {
        "location": {"index": 1},
        "text": new_text
    }
})
requests.append({
    "updateParagraphStyle": {
        "range": {"startIndex": 1, "endIndex": len(lines[0]) + 1},
        "paragraphStyle": {"namedStyleType": "HEADING_1"},
        "fields": "namedStyleType"
    }
})

docs_svc.documents().batchUpdate(documentId=DOC_ID, body={"requests": requests}).execute()
drive_svc.files().update(
    fileId=DOC_ID,
    body={"name": "LITM — Banca Dati Esame Semplificata (120 Domande e Risposte Esatte) & Master Doc"}
).execute()
print("UPDATED GOOGLE DOC CLEANLY! Inserted chars:", len(new_text))
