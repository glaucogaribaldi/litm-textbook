import ftplib, json
from pathlib import Path

cfg = json.loads(Path(r"C:\Users\zava\.openclaw\workspace\feltrinelli_vintage\ftp_config.json").read_text(encoding="utf-8"))
ftp = ftplib.FTP(cfg["host"], timeout=15)
ftp.login(cfg["user"], cfg["password"])
ftp.cwd("www.pianodivino.com/audiocorso")
files = []
ftp.dir(files.append)
for f in files:
    if any(k in f.lower() for k in ["token", "code", "log", "auth", "call"]):
        print(f)
ftp.quit()