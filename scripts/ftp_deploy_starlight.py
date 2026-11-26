import ftplib, json, os
from pathlib import Path

DIST_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\dist")
cfg = json.loads(Path(r"C:\Users\zava\.openclaw\workspace\feltrinelli_vintage\ftp_config.json").read_text(encoding="utf-8"))

print("[*] Connessione ad Aruba FTP per il deploy del nuovo Manuale Starlight...")
ftp = ftplib.FTP(cfg["host"], timeout=60)
ftp.login(cfg["user"], cfg["password"])
ftp.cwd("www.pianodivino.com")

def ensure_remote_dir(dname):
    try:
        ftp.mkd(dname)
    except Exception:
        pass

ensure_remote_dir("audiocorso")
ftp.cwd("audiocorso")

def upload_dir_recursive(local_dir):
    for item in local_dir.iterdir():
        if item.is_file():
            with open(item, "rb") as f:
                ftp.storbinary(f"STOR {item.name}", f)
            print(f"  File: {item.name} ({item.stat().st_size} bytes)")
        elif item.is_dir():
            ensure_remote_dir(item.name)
            ftp.cwd(item.name)
            upload_dir_recursive(item)
            ftp.cwd("..")

print("\n--- INIZIO DEPLOY ASTRO STARLIGHT SU /www.pianodivino.com/audiocorso/ ---")
upload_dir_recursive(DIST_DIR)
ftp.quit()
print("\n[V] DEPLOY UFFICIALE COMPLETATO CON SUCCESSO!")