import json, ftplib, os
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DIST_DIR = BASE_DIR / "exports" / "dist_web"
COVERS_DIR = BASE_DIR / "assets" / "covers"
DIAGRAMS_DIR = BASE_DIR / "assets" / "diagrams"
AUDIO_DIR = BASE_DIR / "assets" / "audio_demos"
SIMS_DIR = BASE_DIR / "simulators"
PDF_DIR = BASE_DIR / "exports" / "pdf"

cfg = json.loads(Path(r"C:\Users\zava\.openclaw\workspace\feltrinelli_vintage\ftp_config.json").read_text(encoding="utf-8"))
ftp = ftplib.FTP(cfg["host"], timeout=30)
ftp.login(cfg["user"], cfg["password"])
print("FTP Logged in. Navigating to www.pianodivino.com...")
ftp.cwd("www.pianodivino.com")

# Assicuriamo che la cartella audiocorso esista
try:
    ftp.mkd("audiocorso")
    print("Created /www.pianodivino.com/audiocorso")
except Exception as e:
    pass
ftp.cwd("audiocorso")

def ensure_dir(dname):
    try:
        ftp.mkd(dname)
    except Exception:
        pass

def upload_file(local_path, remote_name):
    with open(local_path, "rb") as f:
        ftp.storbinary(f"STOR {remote_name}", f)
    print(f"  Uploaded: {remote_name} ({local_path.stat().st_size} bytes)")

# 1. Carica le pagine HTML principali
print("\n--- UPLOADING WEB BOOK HTML ---")
for h in DIST_DIR.glob("*.html"):
    upload_file(h, h.name)

# 2. Carica simulatori
print("\n--- UPLOADING SIMULATORS ---")
ensure_dir("simulators")
ftp.cwd("simulators")
for s in SIMS_DIR.glob("*.html"):
    upload_file(s, s.name)
ftp.cwd("..")

# 3. Carica assets (covers, diagrams, audio_demos)
print("\n--- UPLOADING ASSETS ---")
ensure_dir("assets")
ftp.cwd("assets")
ensure_dir("covers")
ftp.cwd("covers")
for c in COVERS_DIR.glob("*.svg"):
    upload_file(c, c.name)
ftp.cwd("..")

ensure_dir("diagrams")
ftp.cwd("diagrams")
for d in DIAGRAMS_DIR.glob("*.svg"):
    upload_file(d, d.name)
ftp.cwd("..")

ensure_dir("audio_demos")
ftp.cwd("audio_demos")
for a in AUDIO_DIR.glob("*.wav"):
    upload_file(a, a.name)
ftp.cwd("..")
ftp.cwd("..")

# 4. Carica PDF
print("\n--- UPLOADING PDFS ---")
ensure_dir("pdf")
ftp.cwd("pdf")
for p in PDF_DIR.glob("*.pdf"):
    upload_file(p, p.name)
ftp.cwd("..")

ftp.quit()
print("\nDEPLOY ON pianodivino.com/audiocorso COMPLETED SUCCESSFULLY!")