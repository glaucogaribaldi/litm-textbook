import ftplib, json, time
from pathlib import Path
from playwright.sync_api import sync_playwright

DIST_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\dist")
cfg = json.loads(Path(r"C:\Users\zava\.openclaw\workspace\feltrinelli_vintage\ftp_config.json").read_text(encoding="utf-8"))

# 1. Verifichiamo su FTP la dimensione esatta di capitoli/08-audio-digitale-daw/index.html
ftp = ftplib.FTP(cfg["host"], timeout=30)
ftp.login(cfg["user"], cfg["password"])
ftp.cwd("www.pianodivino.com/audiocorso/capitoli/08-audio-digitale-daw")
remote_size = ftp.size("index.html")
print("REMOTE_CAP08_SIZE:", remote_size, "| LOCAL_SIZE:", (DIST_DIR / "capitoli/08-audio-digitale-daw/index.html").stat().st_size)
ftp.quit()

# 2. Facciamo i due screenshot live con cache-buster ?v=311
ts = int(time.time())
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.goto(f"https://pianodivino.com/audiocorso/capitoli/08-audio-digitale-daw/?v={ts}", wait_until="networkidle", timeout=30000)
    page.locator(".litm-spotify-console").scroll_into_view_if_needed()
    page.wait_for_timeout(3500)
    page.screenshot(path=r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\verified_v31_playlist.png")
    page.locator(".litm-bottom-reference").scroll_into_view_if_needed()
    page.wait_for_timeout(1000)
    page.screenshot(path=r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\verified_v31_footer.png")
    browser.close()
print("SCREENSHOTS_V31_READY!")