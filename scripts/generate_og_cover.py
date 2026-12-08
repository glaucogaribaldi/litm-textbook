from pathlib import Path
from playwright.sync_api import sync_playwright

bars_html = "".join(
    f'<div class="bar" style="height:{h}%;background:{"#96ccff" if i % 2 == 0 else "#418fff"}"></div>'
    for i, h in enumerate([36, 68, 88, 54, 94, 76, 46, 86, 62, 96, 56, 42, 78, 88, 52, 70, 92, 60])
)

html = f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8" />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800&family=Newsreader:ital,wght@0,500;1,400&family=Plus+Jakarta+Sans:wght@700;800&display=swap" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1200px; height: 630px; overflow: hidden;
    background: radial-gradient(circle at 82% 24%, rgba(65, 143, 255, 0.22), transparent 46%),
                radial-gradient(circle at 18% 85%, rgba(150, 204, 255, 0.14), transparent 42%),
                #10141a;
    color: #dfe2eb;
    font-family: Inter, sans-serif;
    padding: 58px 66px;
    display: flex; flex-direction: column; justify-content: space-between;
    border: 1px solid #262a31;
  }}
  .top {{ display: flex; align-items: center; justify-content: space-between; }}
  .pill {{
    display: inline-flex; align-items: center; gap: 10px;
    padding: 8px 16px; border-radius: 8px;
    background: rgba(150, 204, 255, 0.14); border: 1px solid rgba(150, 204, 255, 0.35);
    color: #96ccff; font-size: 14px; font-weight: 700; letter-spacing: 0.1em;
  }}
  .dot {{ width: 10px; height: 10px; border-radius: 50%; background: #96ccff; }}
  .ver {{ font-size: 14px; font-weight: 700; color: #f0c04d; letter-spacing: 0.08em; }}
  .mid {{ display: grid; grid-template-columns: 1.55fr 1fr; gap: 44px; align-items: center; }}
  h1 {{
    font-family: "Plus Jakarta Sans", sans-serif; font-size: 52px; line-height: 1.1;
    font-weight: 800; letter-spacing: -0.025em; color: #ffffff; margin-bottom: 18px;
  }}
  h1 span {{ color: #96ccff; }}
  .lead {{
    font-family: Newsreader, Georgia, serif; font-style: italic;
    font-size: 23px; line-height: 1.48; color: #c1c6d6;
  }}
  .osc {{
    background: #1c2026; border: 1px solid #414753; border-radius: 18px; padding: 22px;
    box-shadow: 0 24px 48px rgba(0,0,0,0.45);
  }}
  .osc-head {{
    display: flex; justify-content: space-between; font-size: 12px; font-weight: 700;
    color: #96ccff; letter-spacing: 0.08em; padding-bottom: 12px; border-bottom: 1px solid #414753; margin-bottom: 16px;
  }}
  .bars {{
    height: 170px; background: #0a0e14; border: 1px solid #31353c; border-radius: 12px;
    padding: 16px; display: flex; align-items: flex-end; gap: 7px;
  }}
  .bar {{ flex: 1; border-radius: 4px 4px 0 0; }}
  .bottom {{
    display: flex; align-items: center; justify-content: space-between;
    padding-top: 22px; border-top: 1px solid #31353c;
  }}
  .chips {{ display: flex; gap: 12px; }}
  .chip {{
    background: #1c2026; border: 1px solid #414753; border-radius: 999px;
    padding: 8px 16px; font-size: 14px; font-weight: 600; color: #dfe2eb;
  }}
  .chip strong {{ color: #96ccff; }}
  .url {{ font-size: 16px; font-weight: 700; color: #aac7ff; letter-spacing: 0.02em; }}
</style>
</head>
<body>
  <div class="top">
    <div class="pill"><span class="dot"></span>LIMEC SSML MILANO · A.A. 2026/2027</div>
    <div class="ver">PROF. GIACOMO ZAVATTONI</div>
  </div>
  <div class="mid">
    <div>
      <h1>LITM — <span>Tecnologia e Creatività</span></h1>
      <p class="lead">Manuale universitario interattivo del Laboratorio di Innovazione e Tecnologia Musicale: dai flauti paleolitici alle DAW e all’Auto-Tune.</p>
    </div>
    <div class="osc">
      <div class="osc-head"><span>● DSP MATRIX · 8 MODULI</span><span>440.0 Hz</span></div>
      <div class="bars">{bars_html}</div>
    </div>
  </div>
  <div class="bottom">
    <div class="chips">
      <div class="chip"><strong>8</strong> Capitoli</div>
      <div class="chip"><strong>8</strong> Simulatori DSP</div>
      <div class="chip"><strong>144</strong> Brani Spotify</div>
      <div class="chip"><strong>120</strong> Quesiti Esame</div>
    </div>
    <div class="url">pianodivino.com/audiocorso</div>
  </div>
</body>
</html>"""

out = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK/web_book/public/og-cover.png")
with sync_playwright() as p:
    b = p.chromium.launch(headless=True, executable_path="/usr/bin/google-chrome-stable")
    page = b.new_page(viewport={"width": 1200, "height": 630})
    page.set_content(html, wait_until="networkidle")
    page.wait_for_timeout(400)
    page.screenshot(path=str(out))
    b.close()
print("GENERATED OG COVER:", out, out.stat().st_size, "bytes")
