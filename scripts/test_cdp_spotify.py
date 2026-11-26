import asyncio, json
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://127.0.0.1:18800")
        ctx = browser.contexts[0]
        page = await ctx.new_page()
        # Proviamo a navigare su accounts.spotify.com/en/status o l'authorize url con pianodivino.com/audiocorso/callback.html (che Giacomo aveva già aggiunto!)
        auth_url = "https://accounts.spotify.com/authorize?response_type=code&client_id=7e485eb4a59a4b2fba6df8f709cddbb0&scope=playlist-modify-public%20playlist-modify-private%20ugc-image-upload&redirect_uri=https%3A%2F%2Fwww.pianodivino.com%2Faudiocorso%2Fcallback.html"
        await page.goto(auth_url, wait_until="domcontentloaded", timeout=15000)
        await page.wait_for_timeout(3000)
        print("CURRENT_URL:", page.url)
        title = await page.title()
        print("TITLE:", title)
        await page.close()

asyncio.run(main())