import ftplib, json
from pathlib import Path

cfg = json.loads(Path(r"C:\Users\zava\.openclaw\workspace\feltrinelli_vintage\ftp_config.json").read_text(encoding="utf-8"))
ftp = ftplib.FTP(cfg["host"], timeout=15)
ftp.login(cfg["user"], cfg["password"])
ftp.cwd("www.pianodivino.com/audiocorso")
with open(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\scripts\callback.php", "rb") as f:
    ftp.storbinary("STOR callback.php", f)
print("Uploaded callback.php successfully")
ftp.quit()