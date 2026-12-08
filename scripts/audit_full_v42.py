import json
import re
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

SIMULATORS = [
    "/simulators/sim_01_beats.html",
    "/simulators/sim_02_guidonian.html",
    "/simulators/sim_03_acoustic_horn.html",
    "/simulators/sim_04_tape_echo.html",
    "/simulators/sim_05_stereo_pan.html",
    "/simulators/sim_06_moog_synth.html",
    "/simulators/sim_07_mpc_chopper.html",
    "/simulators/sim_08_bit_depth.html",
    "/simulators/sim_exam.html",
]

ts = int(time.time())
report = {
    "timestamp": ts,
    "routes": {},
    "simulators": {},
    "assets": {"checked": 0, "ok": 0, "broken": []},
    "external_links": {"checked": 0, "ok": 0, "broken": []},
    "seo_a11y": {},
    "pagefind": {},
    "mobile": {},
    "pdf_downloads": {},
}

def head_or_get(url, timeout=12):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 LITM-Audit/4.2"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.headers.get("Content-Type", ""), r.headers.get("Content-Length", "")
    except urllib.error.HTTPError as e:
        return e.code, "", ""
    except Exception as e:
        return f"ERR:{e}", "", ""

all_local_assets = set()
all_internal_links = set()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, executable_path="/usr/bin/google-chrome-stable")
    context = browser.new_context(viewport={"width": 1440, "height": 900})
    page = context.new_page()

    # 1. Audit all 15 routes on Desktop
    for route in ROUTES:
        url = f"{BASE_URL}{route}?v={ts}"
        page_errors = []
        console_errors = []
        failed_requests = []

        def on_err(e): page_errors.append(str(e))
        def on_con(m):
            if m.type == "error":
                console_errors.append(m.text)
        def on_fail(req):
            u = req.url
            if "pianodivino.com" in u:
                failed_requests.append(f"{req.failure} -> {u}")

        page.on("pageerror", on_err)
        page.on("console", on_con)
        page.on("requestfailed", on_fail)

        resp = page.goto(url, wait_until="networkidle", timeout=35000)
        page.wait_for_timeout(500)

        info = page.evaluate("""() => {
            const imgs = Array.from(document.querySelectorAll('img')).map(img => ({
                src: img.getAttribute('src') || '',
                alt: img.getAttribute('alt') || '',
                complete: img.complete,
                nw: img.naturalWidth
            }));
            const iframes = Array.from(document.querySelectorAll('iframe')).map(f => ({
                src: f.getAttribute('src') || '',
                title: f.getAttribute('title') || '',
                h: f.getBoundingClientRect().height
            }));
            const audios = Array.from(document.querySelectorAll('audio source, audio')).map(a => a.getAttribute('src') || '').filter(Boolean);
            const links = Array.from(document.querySelectorAll('a[href]')).map(a => a.getAttribute('href') || '');
            const ogImg = document.querySelector('meta[property="og:image"]')?.content || null;
            const metaDesc = document.querySelector('meta[name="description"]')?.content || null;
            const title = document.title;
            const h1Count = document.querySelectorAll('h1').length;
            const hasLegacyBanner = !!document.querySelector('.litm-chapter-banner:not(.litm-stitch-hero)');
            const hasStitchHero = !!document.querySelector('.litm-stitch-hero');
            const sw = document.documentElement.scrollWidth;
            const iw = window.innerWidth;
            const favicons = Array.from(document.querySelectorAll('link[rel*="icon"]')).map(l => l.getAttribute('href'));
            return {
                title, metaDesc, ogImg, h1Count, sw, iw, overflow: sw > iw + 2,
                hasLegacyBanner, hasStitchHero, favicons,
                imgCount: imgs.length,
                imgsMissingAlt: imgs.filter(i => !i.alt.trim()).length,
                imgSrcs: imgs.map(i => i.src),
                iframes, audios, links
            };
        }""")

        for src in info["imgSrcs"]:
            if src.startswith("/audiocorso/"):
                all_local_assets.add("https://www.pianodivino.com" + src)
        for src in info["audios"]:
            if src.startswith("/audiocorso/"):
                all_local_assets.add("https://www.pianodivino.com" + src)
        for href in info["links"]:
            if href.startswith("/audiocorso/"):
                clean = href.split("#")[0].split("?")[0]
                if clean:
                    all_internal_links.add("https://www.pianodivino.com" + clean)

        report["routes"][route] = {
            "status": resp.status if resp else 0,
            "title": info["title"],
            "h1Count": info["h1Count"],
            "overflow_desktop": info["overflow"],
            "hasLegacyBanner": info["hasLegacyBanner"],
            "hasStitchHero": info["hasStitchHero"],
            "hasOgImage": bool(info["ogImg"]),
            "hasMetaDesc": bool(info["metaDesc"]),
            "imgCount": info["imgCount"],
            "imgsMissingAlt": info["imgsMissingAlt"],
            "iframeCount": len(info["iframes"]),
            "iframesMissingTitle": sum(1 for f in info["iframes"] if not f["title"].strip()),
            "spotifyFrames": [round(f["h"]) for f in info["iframes"] if "spotify" in f["src"]],
            "youtubeCount": sum(1 for f in info["iframes"] if "youtube" in f["src"]),
            "simFrames": [f["src"] for f in info["iframes"] if "/simulators/" in f["src"]],
            "audioCount": len(info["audios"]),
            "page_errors": page_errors,
            "console_errors": console_errors,
            "failed_local_requests": failed_requests,
        }

        page.remove_listener("pageerror", on_err)
        page.remove_listener("console", on_con)
        page.remove_listener("requestfailed", on_fail)

    # 2. Test Pagefind Search (is search widget accessible from Header?)
    page.goto(f"{BASE_URL}/?v={ts}", wait_until="networkidle", timeout=30000)
    has_search_btn = page.evaluate("""() => {
        return {
            siteSearchEl: !!document.querySelector('site-search'),
            searchButton: !!document.querySelector('button[aria-label*="Search"], button[aria-label*="Cerca"], input[type="search"], .pagefind-ui'),
            pagefindJsExists: null
        };
    }""")
    pf_status, _, _ = head_or_get(f"{BASE_URL}/pagefind/pagefind.js")
    has_search_btn["pagefindJsStatus"] = pf_status
    report["pagefind"] = has_search_btn

    # 3. Test all 9 standalone Simulators directly (JS errors, layout overflow, buttons, Web Audio, exam submit flow)
    for sim in SIMULATORS:
        surl = f"{BASE_URL}{sim}?v={ts}"
        s_errs = []
        s_con = []
        def on_s_err(e): s_errs.append(str(e))
        def on_s_con(m):
            if m.type == "error":
                s_con.append(m.text)
        page.on("pageerror", on_s_err)
        page.on("console", on_s_con)
        r = page.goto(surl, wait_until="networkidle", timeout=25000)
        page.wait_for_timeout(400)
        sinfo = page.evaluate("""() => {
            const btns = document.querySelectorAll('button').length;
            const inputs = document.querySelectorAll('input, select').length;
            const canvases = document.querySelectorAll('canvas, svg').length;
            const sw = document.documentElement.scrollWidth;
            const iw = window.innerWidth;
            const bg = getComputedStyle(document.body).backgroundColor;
            return { btns, inputs, canvases, overflow: sw > iw + 2, bg };
        }""")
        extra = {}
        if sim.endswith("sim_exam.html"):
            # Test selecting answers and submitting exam!
            page.locator("#lbl_0_0").click()
            page.locator("#lbl_1_0").click()
            page.locator("#submitBtn").click()
            page.wait_for_timeout(300)
            score_txt = page.locator("#scoreDisplay").inner_text() if page.locator("#scoreDisplay").count() else ""
            res_vis = page.locator("#resultBanner").is_visible() if page.locator("#resultBanner").count() else False
            # Test switching mode to Chapter 06 training
            page.select_option("#modeSelect", "06")
            page.wait_for_timeout(300)
            ch06_count = page.locator(".q-card").count()
            extra = {"submit_works": res_vis, "score_sample": score_txt[:60], "chapter_06_mode_count": ch06_count}

        report["simulators"][sim] = {
            "status": r.status if r else 0,
            "page_errors": list(s_errs),
            "console_errors": list(s_con),
            **sinfo,
            **extra,
        }
        page.remove_listener("pageerror", on_s_err)
        page.remove_listener("console", on_s_con)

    # 4. Mobile (390x844) audit on key pages + Drawer toggle
    m_ctx = browser.new_context(viewport={"width": 390, "height": 844})
    mp = m_ctx.new_page()
    for route in ["/", "/capitoli/01-musica-tecnica-origini/", "/capitoli/06-strumenti-elettronici-synth-midi/", "/test-esame/", "/discografia/", "/videoteca/", "/bibliografia/", "/programma/", "/simulatori/"]:
        mp.goto(f"{BASE_URL}{route}?v={ts}", wait_until="networkidle", timeout=30000)
        mp.wait_for_timeout(300)
        minfo = mp.evaluate("() => ({ sw: document.documentElement.scrollWidth, iw: window.innerWidth })")
        report["mobile"][route] = {"sw": minfo["sw"], "iw": minfo["iw"], "overflow": minfo["sw"] > minfo["iw"] + 2}
    # Test mobile drawer open/close
    mp.goto(f"{BASE_URL}/?v={ts}", wait_until="networkidle", timeout=30000)
    btn = mp.locator("#litmMenuBtn")
    drawer_ok = False
    if btn.count() and btn.is_visible():
        btn.click()
        mp.wait_for_timeout(200)
        drawer_ok = mp.locator("#litmMobileDrawer").is_visible()
    report["mobile"]["drawer_works"] = drawer_ok
    browser.close()

# 5. Check all collected local assets & internal links via HTTP
for u in sorted(all_local_assets | all_internal_links):
    st, ct, cl = head_or_get(u)
    report["assets"]["checked"] += 1
    if st == 200:
        report["assets"]["ok"] += 1
    else:
        report["assets"]["broken"].append({"url": u, "status": st})

# 6. Check if PDF exists on server
for pdf_path in [
    "/pdf/LITM_Manuale_Completo.pdf",
    "/assets/pdf/LITM_Manuale_Completo.pdf",
    "/LITM_Manuale_Completo.pdf",
]:
    st, ct, cl = head_or_get(f"{BASE_URL}{pdf_path}")
    report["pdf_downloads"][pdf_path] = {"status": st, "len": cl}

# Check sitemap & robots
for extra_path in ["/sitemap-index.xml", "/robots.txt", "/favicon.svg"]:
    st, ct, cl = head_or_get(f"{BASE_URL}{extra_path}")
    report["seo_a11y"][extra_path] = {"status": st, "content_type": ct}

out_path = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK/reports/v4.2.0_full_audit.json")
out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

# Print concise structured summary
print("=== ROUTES SUMMARY ===")
for r, d in report["routes"].items():
    flags = []
    if d["status"] != 200: flags.append(f"HTTP={d['status']}")
    if d["overflow_desktop"]: flags.append("DESK_OVERFLOW")
    if d["hasLegacyBanner"]: flags.append("LEGACY_BANNER")
    if d["imgsMissingAlt"]: flags.append(f"NO_ALT={d['imgsMissingAlt']}")
    if d["iframesMissingTitle"]: flags.append(f"NO_TITLE_IFRAME={d['iframesMissingTitle']}")
    if d["page_errors"]: flags.append(f"JS_ERR={len(d['page_errors'])}")
    if d["console_errors"]: flags.append(f"CON_ERR={len(d['console_errors'])}")
    if d["failed_local_requests"]: flags.append(f"FAIL_REQ={len(d['failed_local_requests'])}")
    print(f"  {r:<46} HTTP={d['status']} h1={d['h1Count']} img={d['imgCount']} yt={d['youtubeCount']} sp={d['spotifyFrames']} | {' '.join(flags) or 'CLEAN'}")

print("\n=== SIMULATORS SUMMARY ===")
for s, d in report["simulators"].items():
    print(f"  {s:<40} HTTP={d['status']} ov={d['overflow']} btns={d['btns']} jsErr={len(d['page_errors'])} conErr={len(d['console_errors'])} extra={ {k:v for k,v in d.items() if k in ('submit_works','score_sample','chapter_06_mode_count')} }")

print("\n=== MOBILE OVERFLOW ===")
for r, d in report["mobile"].items():
    print(f"  {r:<46} {d}")

print("\n=== LOCAL ASSETS & LINKS ===")
print(f"  Checked: {report['assets']['checked']} | OK: {report['assets']['ok']} | Broken: {len(report['assets']['broken'])}")
for b in report["assets"]["broken"][:15]:
    print("   BROKEN:", b)

print("\n=== PAGEFIND & SEO & PDF ===")
print("  Pagefind:", report["pagefind"])
print("  SEO/Files:", report["seo_a11y"])
print("  PDFs:", report["pdf_downloads"])
