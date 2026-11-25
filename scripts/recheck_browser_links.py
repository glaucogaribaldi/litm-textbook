#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fase 2B — Real Chromium Browser Verification of Cloudflare / Anti-Bot / SSL URLs
Usa il browser Chromium reale via Playwright (CDP :18800 su AIBox) per verificare le 20 pagine
che avevano restituito 403 Cloudflare ('Just a moment...') o errore certificato intermedio a httpx.
"""

import json
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
REPORT_PATH = BASE_DIR / "sources" / "link_audit_report.json"

URLS_TO_RECHECK = [
    "https://flypaper.soundfly.com/produce/common-approaches-to-flipping-vinyl-samples/",
    "https://help.ableton.com/hc/en-us/articles/209072629-Warping-in-Simpler",
    "https://help.ableton.com/hc/en-us/articles/360010545559-How-Latency-Works",
    "https://help.antarestech.com/hc/en-us/articles/41076455881364-How-can-I-get-that-classic-Auto-Tune-effect",
    "https://help.antarestech.com/hc/en-us/articles/42855736822932-AutoTune-FAQ",
    "https://music.si.edu/feature/music-and-science",
    "https://professionalsupport.dolby.com/s/article/What-is-Binaural-Render-Mode-and-how-do-the-settings-affect-my-mix",
    "https://www.capradio.org/news/npr/story?storyid=1186407223",
    "https://www.les-paul.com/home-studios/",
    "https://www.les-paul.com/mary-ford/",
    "https://www.les-paul.com/sound-on-sound/",
    "https://www.loc.gov/collections/edison-company-motion-pictures-and-sound-recordings/articles-and-essays/history-of-edison-sound-recordings/history-of-the-edison-disc-phonograph/",
    "https://www.loc.gov/collections/national-jukebox/articles-and-essays/acoustical-recording/",
    "https://www.loc.gov/collections/national-jukebox/",
    "https://www.loc.gov/programs/national-recording-preservation-plan/tools-and-resources/historical-background/timeline/",
    "https://www.mixonline.com/recording/finneas-on-producing-billie-eilishs-number-one-album-in-his-bedroom",
    "https://www.scienceandmediamuseum.org.uk/objects-and-stories/making-gramophone-records",
    "https://www.soundonsound.com/people/digidesign-past-present",
    "https://www.soundonsound.com/techniques/recording-cher-believe",
    "https://www.si.edu/object/yt_KRnTFiXkNFw",
]


def main():
    results = {}
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp("http://127.0.0.1:18800")
        ctx = browser.contexts[0] if browser.contexts else browser.new_context(ignore_https_errors=True)
        page = ctx.new_page()
        for u in URLS_TO_RECHECK:
            try:
                resp = page.goto(u, wait_until="domcontentloaded", timeout=20000)
                time.sleep(2.0)
                title = page.title()
                if "just a moment" in title.lower() or "attention required" in title.lower():
                    time.sleep(3.5)
                    title = page.title()
                body_snip = page.inner_text("body")[:500].replace("\n", " ")
                status = resp.status if resp else 0
                low_t = title.lower()
                low_b = body_snip.lower()
                if any(x in low_t for x in ("404", "page not found", "not found")) or "page cannot be found" in low_b:
                    avail = "dead_404"
                elif any(x in low_t for x in ("just a moment", "attention required", "access denied", "403", "temporarily unavailable", "request verification")):
                    avail = "waf_blocked_live_domain"
                elif status in (200, 301, 302, 304) and len(body_snip.strip()) > 60:
                    avail = "available_verified_browser"
                else:
                    avail = f"http_{status}"
                results[u] = {
                    "http_status": status,
                    "title": title,
                    "availability": avail,
                    "final_url": page.url,
                    "snippet": body_snip[:180],
                }
                print(f"[{avail}] ({status}) {title[:65]} -> {u[:65]}")
            except Exception as e:
                results[u] = {
                    "http_status": 0,
                    "title": None,
                    "availability": "error",
                    "error": str(e)[:150],
                }
                print(f"[ERR] {u[:65]} -> {str(e)[:80]}")
        page.close()

    out_path = BASE_DIR / "sources" / "link-audit" / "browser_recheck_20.json"
    out_path.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print("SAVED:", out_path)


if __name__ == "__main__":
    main()
