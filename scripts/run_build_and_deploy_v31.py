import subprocess, sys
from pathlib import Path

WEB_BOOK = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book")
print("[1/2] Running astro build...")
r1 = subprocess.run(["npm.cmd", "run", "build"], cwd=str(WEB_BOOK), capture_output=True, text=True, encoding="utf-8", errors="replace")
print("BUILD_RC:", r1.returncode)
if r1.returncode != 0:
    print(r1.stdout[-1500:])
    print(r1.stderr[-1500:])
    sys.exit(1)

print("[2/2] Running fast FTP deploy...")
r2 = subprocess.run([sys.executable, "-X", "utf8", r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\scripts\fast_ftp_deploy.py"], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("DEPLOY_RC:", r2.returncode)
print(r2.stdout[-1200:])