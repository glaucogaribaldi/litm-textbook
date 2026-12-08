from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.goto("https://pianodivino.com/audiocorso/capitoli/08-audio-digitale-daw/", wait_until="networkidle", timeout=30000)
    page.locator(".litm-spotify-console").scroll_into_view_if_needed()
    page.wait_for_timeout(3500)
    page.screenshot(path=r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\live_cap08_playlist.png")
    page.locator(".litm-bottom-reference").scroll_into_view_if_needed()
    page.wait_for_timeout(1000)
    page.screenshot(path=r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\live_cap08_footer.png")
    browser.close()
print("Live screenshots saved!")