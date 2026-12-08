import ftplib, json, subprocess, sys
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
WEB_BOOK = BASE_DIR / "web_book"
DIST_DIR = WEB_BOOK / "dist"
cfg = json.loads(Path(r"C:\Users\zava\.openclaw\workspace\feltrinelli_vintage\ftp_config.json").read_text(encoding="utf-8"))

print("[1/3] Running astro build...")
r1 = subprocess.run(["npm.cmd", "run", "build"], cwd=str(WEB_BOOK), capture_output=True, text=True, encoding="utf-8", errors="replace")
print("BUILD_RC:", r1.returncode)
if r1.returncode != 0:
    print(r1.stdout[-1200:])
    print(r1.stderr[-1200:])
    sys.exit(1)

print("[2/3] Deploying HTML, CSS & Pagefind...")
r2 = subprocess.run([sys.executable, "-X", "utf8", str(BASE_DIR / "scripts" / "fast_ftp_deploy.py")], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("FAST_DEPLOY_RC:", r2.returncode)

print("[3/3] Uploading fixed SVG diagrams to FTP...")
ftp = ftplib.FTP(cfg["host"], timeout=30)
ftp.login(cfg["user"], cfg["password"])
ftp.cwd("www.pianodivino.com/audiocorso/assets/diagrams")
for svg_p in sorted((DIST_DIR / "assets" / "diagrams").glob("*.svg")):
    with open(svg_p, "rb") as f:
        ftp.storbinary(f"STOR {svg_p.name}", f)
    print(f"  Uploaded SVG: {svg_p.name}")
ftp.quit()
print("ALL_V32_DEPLOYED!")