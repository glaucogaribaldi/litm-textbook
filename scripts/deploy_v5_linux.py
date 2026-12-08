import ftplib
import json
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
DIST = BASE / "web_book" / "dist"
FTP_ROOT = "/www.pianodivino.com/audiocorso"

cfg = json.loads(Path("/home/pianodivino/.openclaw/workspace/feltrinelli_vintage/ftp_config.json").read_text(encoding="utf-8"))
ftp = ftplib.FTP(cfg["host"], timeout=45)
ftp.login(cfg["user"], cfg["password"])

created_dirs = set()
def ensure_dir(remote_dir: str):
    if remote_dir in created_dirs:
        return
    parts = [p for p in remote_dir.strip("/").split("/") if p]
    cur = ""
    for part in parts:
        cur += "/" + part
        if cur in created_dirs:
            continue
        try:
            ftp.cwd(cur)
        except ftplib.error_perm:
            try:
                ftp.mkd(cur)
            except ftplib.error_perm:
                pass
            ftp.cwd(cur)
        created_dirs.add(cur)

def upload_file(local_path: Path, rel_path: str):
    rel_posix = rel_path.replace("\\", "/").lstrip("/")
    parent = "/".join(rel_posix.split("/")[:-1])
    fname = rel_posix.split("/")[-1]
    target_dir = f"{FTP_ROOT}/{parent}" if parent else FTP_ROOT
    ensure_dir(target_dir)
    ftp.cwd(target_dir)
    with open(local_path, "rb") as f:
        ftp.storbinary(f"STOR {fname}", f)

# Upload everything in dist EXCEPT unchanged heavy media folders (/assets/slide-media, /assets/audio_demos, /assets/diagrams, /assets/covers) which are already live & verified HTTP 200
SKIP_PREFIXES = ("assets/slide-media/", "assets/audio_demos/", "assets/diagrams/", "assets/covers/")

uploaded = 0
for p in sorted(DIST.rglob("*")):
    if not p.is_file():
        continue
    rel = p.relative_to(DIST).as_posix()
    if rel.startswith(SKIP_PREFIXES):
        continue
    upload_file(p, rel)
    uploaded += 1
    if uploaded % 15 == 0 or rel.endswith(".pdf") or rel in ("og-cover.png", "robots.txt"):
        print(f"  [{uploaded}] Uploaded {rel} ({p.stat().st_size / 1024:.1f} KB)")

ftp.quit()
print(f"FTP_DEPLOY_V5_COMPLETE! Total files uploaded: {uploaded}")
