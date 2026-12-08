import json, re, time, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

OUT_DIR = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK/reports/v4.0.0_audit")
OUT_DIR.mkdir(parents=True, exist_ok=True)

BASE_URL = "https://www.pianodivino.com"
PAGES = [
    "/audiocorso/",
    "/audiocorso/programma/",
    "/audiocorso/simulatori/",
    "/audiocorso/discografia/",
    "/audiocorso/videoteca/",
    "/audiocorso/bibliografia/",
    "/audiocorso/test-esame/",
    "/audiocorso/capitoli/01-musica-tecnica-origini/",
    "/audiocorso/capitoli/02-tradizione-orale-notazione/",
    "/audiocorso/capitoli/03-nascita-registrazione-sonora/",
    "/audiocorso/capitoli/04-nastro-magnetico-studio/",
    "/audiocorso/capitoli/05-laboratorio-studio-segnale/",
    "/audiocorso/capitoli/06-strumenti-elettronici-synth-midi/",
    "/audiocorso/capitoli/07-campionamento-remix-riuso/",
    "/audiocorso/capitoli/08-audio-digitale-daw/"
]

ts = int(time.time())
report = {
    "timestamp": ts,
    "pages_checked": 0,
    "desktop_overflows": [],
    "mobile_overflows": [],
    "broken_images": [],
    "dead_hash_links": [],
    "console_errors": [],
    "page_errors": [],
    "failed_requests": [],
    "text_issues": [],
    "interactive_checks": {},
    "connectors": {}
}

BAD_STRINGS = [
    "8 Official Spotify Playlists",
    "8 Web Audio API Simulators",
    "32 Academic Bibliography",
    "sui 8 moduli",
    "Fonoautografo",
    "Spiegato Semplice",
    "Prova Tu:",
    "Schede Discografiche"
]

all_internal_links = set()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, executable_path="/usr/bin/google-chrome-stable")
    ctx_desktop = browser.new_context(viewport={"width": 1440, "height": 900})
    page = ctx_desktop.new_page()

    current_route = ""
    page.on("pageerror", lambda err: report["page_errors"].append({"route": current_route, "error": str(err)}))
    page.on("console", lambda msg: report["console_errors"].append({"route": current_route, "text": msg.text}) if msg.type == "error" else None)
    page.on("response", lambda resp: report["failed_requests"].append({"route": current_route, "url": resp.url, "status": resp.status}) if resp.status >= 400 and "pianodivino.com" in resp.url else None)

    for route in PAGES:
        current_route = route
        url = f"{BASE_URL}{route}?v={ts}"
        page.goto(url, wait_until="networkidle", timeout=35000)
        page.wait_for_timeout(600)
        report["pages_checked"] += 1

        # Desktop overflow check
        dims = page.evaluate("() => ({ sw: document.documentElement.scrollWidth, iw: window.innerWidth })")
        if dims["sw"] > dims["iw"] + 2:
            report["desktop_overflows"].append({"route": route, **dims})

        # Check all images naturalWidth
        imgs = page.evaluate("""() => Array.from(document.querySelectorAll('img')).map(i => ({
            src: i.getAttribute('src'), complete: i.complete, nw: i.naturalWidth
        }))""")
        for im in imgs:
            if not im["complete"] or im["nw"] == 0:
                report["broken_images"].append({"route": route, **im})

        # Check links
        links = page.evaluate("""() => Array.from(document.querySelectorAll('a')).map(a => ({
            href: a.getAttribute('href'), text: (a.innerText || '').trim().slice(0, 50)
        }))""")
        for lk in links:
            href = lk["href"] or ""
            if href == "#":
                report["dead_hash_links"].append({"route": route, **lk})
            elif href.startswith("/audiocorso/"):
                all_internal_links.add(href.split("#")[0])

        # Check text issues
        body_text = page.evaluate("() => document.body.innerText")
        for bad in BAD_STRINGS:
            if bad in body_text:
                report["text_issues"].append({"route": route, "bad": bad})

        # Capture key desktop screenshots
        if route == "/audiocorso/":
            page.screenshot(path=str(OUT_DIR / "audit_v4_home_desktop.png"), full_page=True)
            # Test interactive Home oscilloscope controls
            freq_before = page.locator("#daw-freq-readout").inner_text()
            page.locator("#daw-cycle-freq-btn").click()
            freq_after = page.locator("#daw-freq-readout").inner_text()
            btn_after = page.locator("#daw-cycle-label").inner_text()
            report["interactive_checks"]["home_oscilloscope"] = {
                "freq_before": freq_before,
                "freq_after": freq_after,
                "btn_after": btn_after,
                "passed": freq_before != freq_after and "523" in btn_after
            }
        elif route == "/audiocorso/capitoli/04-nastro-magnetico-studio/":
            page.screenshot(path=str(OUT_DIR / "audit_v4_cap04_top.png"), full_page=False)
            page.locator(".litm-spotify-console").scroll_into_view_if_needed()
            page.wait_for_timeout(1500)
            page.screenshot(path=str(OUT_DIR / "audit_v4_cap04_spotify.png"), full_page=False)
            page.locator(".litm-bottom-reference").scroll_into_view_if_needed()
            page.wait_for_timeout(500)
            page.screenshot(path=str(OUT_DIR / "audit_v4_cap04_footer.png"), full_page=False)
        elif route == "/audiocorso/test-esame/":
            page.wait_for_timeout(1800)
            page.screenshot(path=str(OUT_DIR / "audit_v4_exam_desktop.png"), full_page=False)
            # Test Exam iframe interactively!
            frame = page.frame_locator('iframe[src*="sim_exam.html"]')
            timer_t1 = frame.locator("#timerBadge").inner_text()
            q_count = frame.locator(".q-card").count()
            opt_count_q0 = frame.locator("#card_0 .opt-label").count()
            opt5_text = frame.locator("#lbl_0_4").inner_text()
            page.wait_for_timeout(1500)
            timer_t2 = frame.locator("#timerBadge").inner_text()
            # Answer first 2 questions and submit
            frame.locator("#lbl_0_0").click()
            frame.locator("#lbl_1_1").click()
            frame.locator("#submitBtn").click()
            page.wait_for_timeout(400)
            score_val = frame.locator("#scoreValue").inner_text()
            report["interactive_checks"]["exam_simulator"] = {
                "timer_t1": timer_t1,
                "timer_t2": timer_t2,
                "timer_ticking": timer_t1 != timer_t2,
                "question_count": q_count,
                "options_per_question": opt_count_q0,
                "option_e_text": opt5_text,
                "score_after_submit": score_val,
                "passed": (q_count == 16 and opt_count_q0 == 5 and "Nessuna delle risposte precedenti" in opt5_text and "/ 100" in score_val)
            }
        elif route == "/audiocorso/bibliografia/":
            page.screenshot(path=str(OUT_DIR / "audit_v4_bib_desktop.png"), full_page=False)

    # Mobile viewport check (390x844) on key pages
    ctx_mobile = browser.new_context(viewport={"width": 390, "height": 844})
    mpage = ctx_mobile.new_page()
    for mroute in ("/audiocorso/", "/audiocorso/capitoli/04-nastro-magnetico-studio/", "/audiocorso/test-esame/", "/audiocorso/bibliografia/"):
        mpage.goto(f"{BASE_URL}{mroute}?v={ts}", wait_until="networkidle", timeout=30000)
        mpage.wait_for_timeout(500)
        mdims = mpage.evaluate("() => ({ sw: document.documentElement.scrollWidth, iw: window.innerWidth })")
        if mdims["sw"] > mdims["iw"] + 2:
            report["mobile_overflows"].append({"route": mroute, **mdims})
        if mroute == "/audiocorso/":
            mpage.screenshot(path=str(OUT_DIR / "audit_v4_home_mobile.png"), full_page=False)
            # Test mobile menu drawer toggle
            mpage.locator("#litm-mobile-toggle").click()
            mpage.wait_for_timeout(300)
            drawer_vis = mpage.locator("#litm-mobile-drawer").is_visible()
            mpage.screenshot(path=str(OUT_DIR / "audit_v4_home_mobile_menu.png"), full_page=False)
            report["interactive_checks"]["mobile_drawer_opens"] = drawer_vis

    browser.close()

# Verify every unique internal link returns HTTP 200
broken_internal_links = []
for lk in sorted(all_internal_links):
    try:
        req = urllib.request.Request(f"{BASE_URL}{lk}", method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            if r.status >= 400:
                broken_internal_links.append({"link": lk, "status": r.status})
    except Exception as e:
        broken_internal_links.append({"link": lk, "error": str(e)})

report["internal_links_checked"] = len(all_internal_links)
report["broken_internal_links"] = broken_internal_links

(OUT_DIR / "audit_v4_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
print(json.dumps(report, indent=2, ensure_ascii=False))
