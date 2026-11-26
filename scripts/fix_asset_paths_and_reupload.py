import ftplib, json
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DIST_DIR = BASE_DIR / "exports" / "dist_web"
cfg = json.loads(Path(r"C:\Users\zava\.openclaw\workspace\feltrinelli_vintage\ftp_config.json").read_text(encoding="utf-8"))

print("[*] Correzione percorsi asset (da assoluti a relativi) in dist_web...")
for h in DIST_DIR.glob("*.html"):
    content = h.read_text(encoding="utf-8")
    # Sostituisce i riferimenti assoluti /assets/ con assets/
    fixed = content.replace('src="/assets/', 'src="assets/')
    fixed = fixed.replace('href="/assets/', 'href="assets/')
    fixed = fixed.replace('src="/simulators/', 'src="simulators/')
    fixed = fixed.replace('href="/simulators/', 'href="simulators/')
    h.write_text(fixed, encoding="utf-8")
    print(f"  Fixed: {h.name}")

print("\n[*] Connessione FTP per aggiornare i file HTML...")
ftp = ftplib.FTP(cfg["host"], timeout=30)
ftp.login(cfg["user"], cfg["password"])
ftp.cwd("www.pianodivino.com/audiocorso")
for h in DIST_DIR.glob("*.html"):
    with open(h, "rb") as f:
        ftp.storbinary(f"STOR {h.name}", f)
    print(f"  Re-uploaded: {h.name}")
ftp.quit()
print("\nPERCORSI CORRETTI E CARICATI CON SUCCESSO!")