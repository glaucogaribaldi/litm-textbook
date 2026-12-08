import time
from playwright.sync_api import sync_playwright

ts = int(time.time())
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})

    # 1. Cap 02 Header
    page.goto(f"https://pianodivino.com/audiocorso/capitoli/02-tradizione-orale-notazione/?v={ts}", wait_until="networkidle", timeout=30000)
    page.wait_for_timeout(1500)
    page.screenshot(path=r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\verify_v32_cap02_header.png")

    # 2. Cap 01 SVG Diagram
    page.goto(f"https://pianodivino.com/audiocorso/capitoli/01-musica-tecnica-origini/?v={ts}", wait_until="networkidle", timeout=30000)
    page.locator("img[src*='diag_01_harmonic_series']").scroll_into_view_if_needed()
    page.wait_for_timeout(1500)
    page.screenshot(path=r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\verify_v32_cap01_svg.png")

    # 3. Cap 01 YouTube Videos
    page.locator(".video-responsive").first.scroll_into_view_if_needed()
    page.wait_for_timeout(2500)
    page.screenshot(path=r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\verify_v32_cap01_yt.png")

    browser.close()
print("3 verification screenshots captured!")