import os, time
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
DIST_DIR = BASE_DIR / "exports" / "dist_web"
PDF_DIR = BASE_DIR / "exports" / "pdf"
PDF_DIR.mkdir(parents=True, exist_ok=True)

index_file = DIST_DIR / "index.html"
ch4_file = DIST_DIR / "04-nastro-magnetico-studio.html"
pdf_out_full = PDF_DIR / "LITM_Textbook_v1.0.0_Cap04_Pilot.pdf"
pdf_out_master = PDF_DIR / "LITM_Textbook_v1.0.0_Index.pdf"

print("[*] Generazione esportazioni PDF tipografiche ad alta fedeltà tramite Playwright...")
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    # 1. Render Index
    page.goto(f"file:///{index_file.as_posix()}", wait_until="networkidle")
    page.pdf(path=str(pdf_out_master), format="A4", print_background=True, margin={"top": "15mm", "bottom": "15mm", "left": "15mm", "right": "15mm"})
    print(f"PDF GENERATED: {pdf_out_master.name} ({pdf_out_master.stat().st_size // 1024} KB)")
    
    # 2. Render Pilot Chapter (Cap 04)
    page.goto(f"file:///{ch4_file.as_posix()}", wait_until="networkidle")
    page.pdf(path=str(pdf_out_full), format="A4", print_background=True, margin={"top": "15mm", "bottom": "15mm", "left": "15mm", "right": "15mm"})
    print(f"PDF GENERATED: {pdf_out_full.name} ({pdf_out_full.stat().st_size // 1024} KB)")
    
    browser.close()

print("\nESPORTAZIONI PDF COMPLETATE CON SUCCESSO!")