import json, re
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
STYLES_FILE = BASE_DIR / "web_book" / "src" / "styles" / "custom.css"

css_txt = STYLES_FILE.read_text(encoding="utf-8")

extra_css = """
/* ==========================================================================
   FIX LAYOUT v3.1.0: FULL-WIDTH BOOK VIEW, SPOTIFY IFRAME & BOTTOM REFERENCE
   ========================================================================== */

/* 1. Nascondi la sidebar sinistra fissa e la colonna destra "On this page" su desktop,
      espandendo e centrando la pagina del capitolo come un vero libro */
@media (min-width: 50rem) {
  .sidebar-pane {
    display: none !important;
  }
  .right-sidebar-container {
    display: none !important;
  }
  .main-frame {
    padding-inline-start: 0 !important;
  }
  .content-panel .sl-container {
    max-width: 56rem !important;
    margin-inline: auto !important;
  }
}

/* 2. Fix Barra Bianca Spotify Embed: forza altezza esatta CSS sull'iframe
      (sovrascrivendo il reset height:auto di Starlight che lo faceva collassare a 150px con 80px di player e 70px bianchi!) */
.litm-spotify-console {
  background: linear-gradient(165deg, #101915 0%, #0d121a 100%);
  border: 1px solid rgba(29, 185, 84, 0.35);
  border-radius: 16px;
  padding: 1.35rem 1.5rem;
  margin: 2rem 0;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
}

.litm-spotify-master-iframe {
  border-radius: 12px;
  overflow: hidden;
  background: #121212;
  border: none;
  margin: 0 !important;
  line-height: 0;
}

.litm-spotify-master-iframe iframe {
  width: 100% !important;
  height: 352px !important;
  min-height: 352px !important;
  border: 0 !important;
  border-radius: 12px !important;
  display: block !important;
  margin: 0 !important;
  background: #121212 !important;
}

/* 3. Box Finale Ridotto (Stile Bibliografia / Sommario del Capitolo & Indice Manuale) */
.litm-bottom-reference {
  margin-top: 3.5rem;
  padding: 1.35rem 1.6rem;
  background: rgba(17, 23, 34, 0.75);
  border: 1px solid rgba(255, 255, 255, 0.09);
  border-top: 2px solid rgba(56, 139, 253, 0.45);
  border-radius: 12px;
  font-family: var(--sl-font);
  font-size: 0.84rem;
  line-height: 1.55;
  color: #8b949e;
}

.litm-bottom-ref-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 1.5rem;
}

.litm-bottom-ref-col h4 {
  font-size: 0.78rem !important;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #79c0ff !important;
  margin: 0 0 0.65rem 0 !important;
  padding-bottom: 0.35rem;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.litm-bottom-list {
  margin: 0 !important;
  padding-left: 1.1rem !important;
}

.litm-bottom-list li {
  margin-bottom: 0.28rem !important;
}

.litm-bottom-list a {
  color: #c9d1d9 !important;
  text-decoration: none !important;
  transition: color 0.15s;
}

.litm-bottom-list a:hover,
.litm-bottom-list a.active-chap {
  color: #58a6ff !important;
  font-weight: 600;
}
"""

if "FIX LAYOUT v3.1.0" not in css_txt:
    STYLES_FILE.write_text(css_txt + "\n" + extra_css, encoding="utf-8")
    print("Added v3.1.0 layout CSS rules!")