from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.set_content("""<!DOCTYPE html><html><body style="background:#0d1117;margin:20px;">
      <iframe id="sp352" style="border-radius:12px; display:block; width:800px; height:352px; border:0;" src="https://open.spotify.com/embed/playlist/1zwBd9Xk06MLsIgUWTPcRm?utm_source=generator&theme=0" width="100%" height="352" frameBorder="0"></iframe>
      <br/>
      <iframe id="sp152" style="border-radius:12px; display:block; width:800px; height:152px; border:0;" src="https://open.spotify.com/embed/playlist/1zwBd9Xk06MLsIgUWTPcRm?utm_source=generator&theme=0" width="100%" height="152" frameBorder="0"></iframe>
    </body></html>""")
    page.wait_for_timeout(4000)
    page.screenshot(path=r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\test_spotify_heights.png")
    browser.close()
print("Screenshot saved!")