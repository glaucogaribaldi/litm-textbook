import json, ftplib
from pathlib import Path

cfg = json.loads(Path(r"C:\Users\zava\.openclaw\workspace\feltrinelli_vintage\ftp_config.json").read_text(encoding="utf-8"))
print("CONNECTING TO FTP:", cfg.get("host"), cfg.get("user"))
ftp = ftplib.FTP(cfg["host"], timeout=15)
ftp.login(cfg["user"], cfg["password"])
print("FTP_LOGIN_SUCCESS:", ftp.getwelcome())
lines = []
ftp.dir(lines.append)
print("REMOTE_ROOT_LISTING:")
for l in lines[:15]:
    print(" ", l)
ftp.quit()