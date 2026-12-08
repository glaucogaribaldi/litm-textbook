import ftplib, json
from pathlib import Path

DIST_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\dist")
cfg = json.loads(Path(r"C:\Users\zava\.openclaw\workspace\feltrinelli_vintage\ftp_config.json").read_text(encoding="utf-8"))

ftp = ftplib.FTP(cfg["host"], timeout=40)
ftp.login(cfg["user"], cfg["password"])
ftp.cwd("www.pianodivino.com/audiocorso")

def ensure_remote_dir(dname):
    try:
        ftp.mkd(dname)
    except Exception:
        pass

def upload_fast(local_dir):
    for item in local_dir.iterdir():
        if item.is_file():
            # Salta i pesanti file .wav, .jpg, .png di assets/slide-media e audio_demos già caricati
            if item.suffix.lower() in (".wav", ".jpg", ".png"):
                continue
            with open(item, "rb") as f:
                ftp.storbinary(f"STOR {item.name}", f)
            print(f"  Uploaded: {item.name} ({item.stat().st_size} B)")
        elif item.is_dir():
            if item.name in ("assets", "simulators", "pdf"):
                continue
            ensure_remote_dir(item.name)
            ftp.cwd(item.name)
            upload_fast(item)
            ftp.cwd("..")

upload_fast(DIST_DIR)
ftp.quit()
print("FAST_FTP_DEPLOY_COMPLETED!")