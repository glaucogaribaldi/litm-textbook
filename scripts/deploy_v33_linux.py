import ftplib, json, subprocess, sys
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
WEB_BOOK = BASE / "web_book"
DIST_DIR = WEB_BOOK / "dist"

# Update VERSION to 4.0.0
(BASE / "VERSION").write_text("4.0.0\n", encoding="utf-8")

print("[1/3] Running astro build...")
r1 = subprocess.run(["npm", "run", "build"], cwd=str(WEB_BOOK), capture_output=True, text=True, encoding="utf-8", errors="replace")
print("BUILD_RC:", r1.returncode)
if r1.returncode != 0:
    print(r1.stdout[-1500:])
    print(r1.stderr[-1500:])
    sys.exit(1)

# Load FTP credentials
ftp_cfg_path = Path("/home/pianodivino/.openclaw/workspace/feltrinelli_vintage/ftp_config.json")
cfg = json.loads(ftp_cfg_path.read_text(encoding="utf-8"))

print("[2/3] Deploying all HTML, CSS, Pagefind, and sim_exam.html to Aruba FTP...")
ftp = ftplib.FTP(cfg["host"], timeout=30)
ftp.login(cfg["user"], cfg["password"])
ftp.cwd("www.pianodivino.com/audiocorso")

def ensure_dir(ftp_conn, dname):
    try:
        ftp_conn.mkd(dname)
    except Exception:
        pass

def upload_dir_fast(local_dir, remote_rel=""):
    for item in sorted(local_dir.iterdir()):
        if item.name == "assets":
            continue
        if item.is_dir():
            ensure_dir(ftp, item.name)
            ftp.cwd(item.name)
            upload_dir_fast(item, f"{remote_rel}/{item.name}")
            ftp.cwd("..")
        else:
            with open(item, "rb") as f:
                ftp.storbinary(f"STOR {item.name}", f)
            print(f"  Uploaded: {remote_rel}/{item.name} ({item.stat().st_size} B)")

upload_dir_fast(DIST_DIR)
ftp.quit()
print("DEPLOY_V33_COMPLETED!")