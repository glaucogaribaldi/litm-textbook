import json
import time
import urllib.request
import urllib.error
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.pianodivino.com/audiocorso"
ROUTES = [
    "/",
    "/capitoli/01-musica-tecnica-origini/",
    "/capitoli/02-tradizione-orale-notazione/",
    "/capitoli/03-nascita-registrazione-sonora/",
    "/capitoli/04-nastro-magnetico-studio/",
    "/capitoli/05-laboratorio-studio-segnale/",
    "/capitoli/06-strumenti-elettronici-synth-midi/",
    "/capitoli/07-campionamento-remix-riuso/",
    "/capitoli/08-audio-digitale-daw/",
    "/test-esame/",
    "/simulatori/",
    "/discografia/",
    "/videoteca/",
    "/bibliografia/",
    "/programma/",
]

def check_url(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 LITM-Audit/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status, r.headers.get("Content-Type", ""), r.headers.get("Content-Length", "")
    except urllib.error.HTTPError as e:
        return e.code, "", ""
    except Exception as e:
        return f"ERR:{e}", "", ""

ts = int(time.time())
results = {"routes": {}, "new_files": {}, "v5_features": {}, "mobile": {}}

# 1. Check new static deliverables
for rel in ["/og-cover.png", "/robots.txt", "/sitemap-index.xml", "/pdf/LITM_Manuale_Completo_v5.pdf"]:
    st, ct, cl = check_url(f"{BASE_URL}{rel}")
    results["new_files"][rel] = {"status": st, "content_type": ct, "bytes": cl}

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, executable_path="/usr/bin/google-chrome-stable")
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page()

    # 2. Check all 15 routes for HTTP 200, single H1, Stitch Hero (0 legacy banners), og:image, 0 JS errors, 0 overflow
    for route in ROUTES:
        errs = []
        con_errs = []
        def on_err(e): errs.append(str(e))
        def on_con(m):
            if m.type == "error": con_errs.append(m.text)
        page.on("pageerror", on_err)
        page.on("console", on_con)
        resp = page.goto(f"{BASE_URL}{route}?v={ts}", wait_until="networkidle", timeout=35000)
        page.wait_for_timeout(300)
        info = page.evaluate("""() => ({
            h1: document.querySelectorAll('h1').length,
            legacyBanner: !!document.querySelector('.litm-chapter-banner:not(.litm-stitch-hero)'),
            ogImage: document.querySelector('meta[property="og:image"]')?.content || null,
            overflow: document.documentElement.scrollWidth > window.innerWidth + 2,
            ytFacades: document.querySelectorAll('.litm-yt-facade').length,
            ytIframes: document.querySelectorAll('iframe[src*="youtube"]').length
        })""")
        results["routes"][route] = {
            "status": resp.status if resp else 0,
            "js_errors": len(errs),
            "console_errors": len(con_errs),
            **info,
        }
        page.remove_listener("pageerror", on_err)
        page.remove_listener("console", on_con)

    # 3. Test Videoteca Lazy Facade click-to-play hydration
    page.goto(f"{BASE_URL}/videoteca/?v={ts}", wait_until="networkidle", timeout=35000)
    fac_before = page.locator(".litm-yt-facade").count()
    ifr_before = page.locator('iframe[src*="youtube"]').count()
    page.locator(".litm-yt-trigger").first.click()
    page.wait_for_timeout(300)
    ifr_after = page.locator('iframe[src*="youtube-nocookie.com/embed/"]').count()
    results["v5_features"]["videoteca_lazy_facade"] = {
        "facades_initial": fac_before,
        "iframes_initial": ifr_before,
        "iframes_after_click": ifr_after,
        "ok": fac_before == 68 and ifr_before == 0 and ifr_after == 1,
    }

    # 4. Test Reading Progress Tracker on Cap 06 + Resume Bar & Pad Badge on Home
    page.goto(f"{BASE_URL}/capitoli/06-strumenti-elettronici-synth-midi/?v={ts}", wait_until="networkidle")
    page.evaluate("() => window.scrollTo(0, document.documentElement.scrollHeight)")
    page.wait_for_timeout(300)
    bar_width = page.evaluate("() => document.getElementById('litm-read-progress-fill')?.style.width")
    page.goto(f"{BASE_URL}/?v={ts}", wait_until="networkidle")
    page.wait_for_timeout(300)
    home_prog = page.evaluate("""() => ({
        resumeVisible: !document.getElementById('daw-resume-bar')?.hasAttribute('hidden'),
        resumeStats: document.getElementById('daw-resume-stats')?.innerText,
        pad06Badge: document.querySelector('[data-chapter-status="06"]')?.innerText,
        pad06Visible: !document.querySelector('[data-chapter-status="06"]')?.hasAttribute('hidden')
    })""")
    results["v5_features"]["reading_progress"] = {"cap06_bar_width": bar_width, **home_prog}

    # 5. Test Exam Simulator: Early Submit Confirmation Box, Perfect Score, Print Button, Best Score on Home
    page.goto(f"{BASE_URL}/simulators/sim_exam.html?v={ts}", wait_until="networkidle")
    page.locator("#submitBtn").click()
    page.wait_for_timeout(200)
    confirm_shown = page.locator("#confirmSubmitBox.show").is_visible()
    page.locator("#cancelSubmitBtn").click()
    page.wait_for_timeout(150)
    confirm_hidden = not page.locator("#confirmSubmitBox.show").is_visible()
    page.evaluate("""() => {
        currentQuestions.forEach((q, idx) => document.getElementById("lbl_" + idx + "_" + q.correct).click());
    }""")
    page.locator("#submitBtn").click()
    page.wait_for_timeout(250)
    exam_after = page.evaluate("""() => ({
        score: document.getElementById('scoreValue')?.innerText,
        printBtnVisible: !!document.querySelector('button.btn-print'),
        bestBadge: document.getElementById('bestScoreBadge')?.innerText
    })""")
    page.goto(f"{BASE_URL}/?v={ts}", wait_until="networkidle")
    page.wait_for_timeout(250)
    home_best = page.evaluate("() => document.getElementById('daw-exam-best-pill')?.innerText")
    results["v5_features"]["exam_upgrades"] = {
        "confirm_shown": confirm_shown,
        "confirm_hidden_on_cancel": confirm_hidden,
        **exam_after,
        "home_best_pill": home_best,
    }

    # 6. Test Keyboard Accessibility (<button>) on sim_07 & sim_08
    page.goto(f"{BASE_URL}/simulators/sim_07_mpc_chopper.html?v={ts}", wait_until="networkidle")
    s07 = page.evaluate("() => ({ padButtons: document.querySelectorAll('button.pad').length })")
    page.goto(f"{BASE_URL}/simulators/sim_08_bit_depth.html?v={ts}", wait_until="networkidle")
    s08 = page.evaluate("() => ({ presetButtons: document.querySelectorAll('button.preset-btn').length, playBtn: !!document.getElementById('playToneBtn') })")
    results["v5_features"]["sim_07_08_a11y"] = {"sim_07": s07, "sim_08": s08}

    # 7. Mobile check (390px) across key updated pages
    mctx = b.new_context(viewport={"width": 390, "height": 844})
    mp = mctx.new_page()
    for r in ["/", "/programma/", "/videoteca/", "/discografia/", "/bibliografia/", "/simulatori/", "/test-esame/"]:
        mp.goto(f"{BASE_URL}{r}?v={ts}", wait_until="networkidle")
        mp.wait_for_timeout(200)
        ov = mp.evaluate("() => document.documentElement.scrollWidth > window.innerWidth + 2")
        results["mobile"][r] = {"overflow": ov}
    b.close()

Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK/reports/v5.0.0_final_audit.json").write_text(
    json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8"
)

# Concise print summary
bad_routes = [r for r, d in results["routes"].items() if d["status"] != 200 or d["h1"] != 1 or d["legacyBanner"] or not d["ogImage"] or d["overflow"] or d["js_errors"] > 0]
print("=== v5.0.0 AUDIT SUMMARY ===")
print("Routes checked:", len(results["routes"]), "| Perfect routes:", len(results["routes"]) - len(bad_routes), "| Issues:", bad_routes)
print("New files:", json.dumps(results["new_files"], indent=2))
print("v5 Features:", json.dumps(results["v5_features"], indent=2, ensure_ascii=False))
print("Mobile overflow routes:", [r for r, d in results["mobile"].items() if d["overflow"]])
