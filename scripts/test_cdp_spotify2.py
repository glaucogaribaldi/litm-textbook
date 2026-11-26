import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://127.0.0.1:18800")
        ctx = browser.contexts[0]
        page = await ctx.new_page()
        auth_url = "https://accounts.spotify.com/authorize?response_type=code&client_id=7e485eb4a59a4b2fba6df8f709cddbb0&scope=playlist-modify-public%20playlist-modify-private%20ugc-image-upload&redirect_uri=https%3A%2F%2Fpianodivino.com%2Faudiocorso%2Fcallback.html"
        await page.goto(auth_url, wait_until="networkidle", timeout=20000)
        print("URL_AFTER_LOAD:", page.url)
        txt = await page.inner_text("body")
        print("BODY_TEXT:", txt[:300])
        # Se c'è il bottone Accetta / Agree, clicchiamolo!
        btn = page.locator("[data-testid='auth-accept'], button:has-text('Agree'), button:has-text('Accetta')")
        if await btn.count() > 0:
            await btn.first.click()
            await page.wait_for_timeout(3000)
            print("URL_AFTER_CLICK:", page.url)
        await page.close()

asyncio.run(main())