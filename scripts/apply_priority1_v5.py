import re
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
DOCS = BASE / "web_book" / "src" / "content" / "docs"
PUBLIC_SIMS = BASE / "web_book" / "public" / "simulators"
ROOT_SIMS = BASE / "simulators"

# 1. Upgrade the 5 auxiliary pages from legacy .litm-chapter-banner to Stitch Hero (.litm-chapter-banner.litm-stitch-hero)
AUX_HEROES = {
    "programma.mdx": """<div class="litm-chapter-banner litm-stitch-hero">
<div class="litm-chapter-eyebrow">PROGRAMMA UFFICIALE LIMEC SSML · A.A. 2026/2027</div>
<h1 class="litm-chapter-main-title">Il Percorso del Laboratorio</h1>
<p class="litm-chapter-lead">Struttura didattica degli otto moduli, obiettivi formativi, testo trasversale di Rick Rubin, manuale completo in PDF e modalità della prova d'esame.</p>
<div class="litm-hero-chips">
<span class="litm-meta-chip"><span class="material-symbols-outlined is-primary">school</span> 30 Ore · II Anno LIMEC</span>
<span class="litm-meta-chip"><span class="material-symbols-outlined is-secondary">library_books</span> 8 Moduli + Rick Rubin</span>
<span class="litm-meta-chip"><span class="material-symbols-outlined is-tertiary">picture_as_pdf</span> Manuale PDF Completo v5.0</span>
</div>
</div>

<div class="litm-pdf-banner">
  <div class="litm-pdf-banner-info">
    <span class="litm-sec-kicker">EDIZIONE STAMPABILE &amp; STUDIO OFFLINE</span>
    <h3>Scarica il Manuale Completo LITM (PDF v5.0)</h3>
    <p>Tutti gli 8 capitoli, i punti chiave, i glossari e la bibliografia completa impaginati in formato A4 ad alta leggibilità per lo studio offline o la stampa.</p>
  </div>
  <a href="/audiocorso/pdf/LITM_Manuale_Completo_v5.pdf" class="litm-pdf-btn" download>
    <span class="material-symbols-outlined">download</span>
    <span>Scarica PDF Completo</span>
  </a>
</div>""",

    "simulatori.mdx": """<div class="litm-chapter-banner litm-stitch-hero">
<div class="litm-chapter-eyebrow">LABORATORIO ELETTROACUSTICO VIRTUALE · 8 BANCHI DSP</div>
<h1 class="litm-chapter-main-title">Simulatori Interattivi Web Audio API</h1>
<p class="litm-chapter-lead">Otto moduli DSP interattivi eseguibili in tempo reale nel browser per sperimentare acustica, sintesi, nastro magnetico, campionamento e audio digitale.</p>
<div class="litm-hero-chips">
<span class="litm-meta-chip"><span class="material-symbols-outlined is-primary">equalizer</span> 8 Laboratori DSP</span>
<span class="litm-meta-chip"><span class="material-symbols-outlined is-secondary">graphic_eq</span> Web Audio API in Tempo Reale</span>
<span class="litm-meta-chip"><span class="material-symbols-outlined is-tertiary">devices</span> Desktop &amp; Mobile Touch</span>
</div>
</div>""",

    "discografia.mdx": """<div class="litm-chapter-banner litm-stitch-hero">
<div class="litm-chapter-eyebrow">ANTOLOGIA DISCOGRAFICA UFFICIALE · 144 BRANI CERTIFICATI ISRC</div>
<h1 class="litm-chapter-main-title">Le 8 Playlist Ufficiali Spotify del Corso</h1>
<p class="litm-chapter-lead">Tutte le playlist ufficiali LITM 01–LITM 08 curate dal Prof. Giacomo Zavattoni con player Spotify integrato e accesso diretto.</p>
<div class="litm-hero-chips">
<span class="litm-meta-chip"><span class="material-symbols-outlined is-spotify">queue_music</span> 8 Playlist Ufficiali</span>
<span class="litm-meta-chip"><span class="material-symbols-outlined is-primary">album</span> 144 Brani Certificati ISRC</span>
<span class="litm-meta-chip"><span class="material-symbols-outlined is-secondary">headphones</span> 18 Brani per Capitolo</span>
</div>
</div>""",

    "videoteca.mdx": """<div class="litm-chapter-banner litm-stitch-hero">
<div class="litm-chapter-eyebrow">ARCHIVIO AUDIOVISIVO CERTIFICATO · 68 DOCUMENTI VERIFICATI</div>
<h1 class="litm-chapter-main-title">Videoteca d'Archivio del Laboratorio</h1>
<p class="litm-chapter-lead">Dimostrazioni storiche, restauri organologici del Metropolitan Museum e dello Smithsonian, sessioni in studio e lezioni d'archivio.</p>
<div class="litm-hero-chips">
<span class="litm-meta-chip"><span class="material-symbols-outlined is-primary">smart_display</span> 68 Video Verificati</span>
<span class="litm-meta-chip"><span class="material-symbols-outlined is-secondary">speed</span> Caricamento Rapido On-Demand</span>
<span class="litm-meta-chip"><span class="material-symbols-outlined is-tertiary">history_edu</span> 8 Moduli del Corso</span>
</div>
</div>""",

    "bibliografia.mdx": """<div class="litm-chapter-banner litm-stitch-hero">
<div class="litm-chapter-eyebrow">APPARATO CRITICO E FONTI DEL VOLUME · LABORATORIO LITM</div>
<h1 class="litm-chapter-main-title">Bibliografia Generale, Fonti e Brevetti Storici</h1>
<p class="litm-chapter-lead">Tutte le fonti teoriche, musicologiche, organologiche, ingegneristiche, archivistiche e brevettuali alla base degli otto capitoli del manuale.</p>
<div class="litm-hero-chips">
<span class="litm-meta-chip"><span class="material-symbols-outlined is-tertiary">menu_book</span> Testo Obbligatorio: Rick Rubin</span>
<span class="litm-meta-chip"><span class="material-symbols-outlined is-primary">library_books</span> 18 Monografie Accademiche</span>
<span class="litm-meta-chip"><span class="material-symbols-outlined is-secondary">workspace_premium</span> 10 Brevetti Storici &amp; Archivi</span>
</div>
</div>""",
}

legacy_re = re.compile(r'<div class="litm-chapter-banner">\s*<div class="litm-chapter-banner-text">.*?</div>\s*</div>', re.S)

for fname, new_hero in AUX_HEROES.items():
    p = DOCS / fname
    t = p.read_text(encoding="utf-8")
    if 'class="litm-chapter-banner litm-stitch-hero"' in t:
        print(f"  {fname}: already Stitch Hero")
        continue
    t_new, n = legacy_re.subn(lambda _: new_hero, t, count=1)
    assert n == 1, f"Could not replace legacy banner in {fname}"
    p.write_text(t_new, encoding="utf-8")
    print(f"  Upgraded {fname} to Stitch Hero!")

# 2. Upgrade sim_exam.html:
# - In-page confirmation box before early submit if unanswered > 0
# - Print / Save PDF button inside #scorePanel + @media print rules
# - Save & display Best Score in localStorage ("litm_best_exam_score_v1")
sim_p = PUBLIC_SIMS / "sim_exam.html"
stxt = sim_p.read_text(encoding="utf-8")

# Add CSS for confirm box, best score badge, print button, and @media print
extra_css = """
    .best-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 11px;
      border-radius: 999px;
      font-size: 0.82rem;
      font-weight: 700;
      background: rgba(240, 192, 77, 0.14);
      color: #f0c04d;
      border: 1px solid rgba(240, 192, 77, 0.35);
    }
    .btn-print {
      background: #262a31;
      color: #dfe2eb;
      border: 1px solid #414753;
    }
    .btn-print:hover {
      border-color: #96ccff;
      color: #ffffff;
    }
    .score-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
    }
    .confirm-box {
      display: none;
      margin-top: 14px;
      padding: 14px 18px;
      border-radius: 12px;
      background: rgba(240, 192, 77, 0.12);
      border: 1px solid rgba(240, 192, 77, 0.45);
      color: #dfe2eb;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }
    .confirm-box.show {
      display: flex;
    }
    .confirm-actions {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }
    .btn-warn {
      background: #f0c04d;
      color: #10141a;
    }
    .btn-cancel {
      background: #262a31;
      color: #dfe2eb;
      border: 1px solid #414753;
    }
    @media print {
      body {
        background: #ffffff !important;
        color: #111111 !important;
        padding: 12px !important;
      }
      .exam-toolbar .toolbar-controls,
      .footer-actions,
      .confirm-box,
      .score-actions {
        display: none !important;
      }
      .exam-toolbar, .status-strip, .score-panel, .q-card, .opt-label, .explanation-box {
        background: #ffffff !important;
        color: #111111 !important;
        border-color: #cccccc !important;
        box-shadow: none !important;
      }
      .q-card {
        page-break-inside: avoid;
        break-inside: avoid;
      }
      .opt-label.is-correct {
        background: #e6f4ea !important;
        color: #137333 !important;
        border-color: #137333 !important;
      }
      .opt-label.is-wrong {
        background: #fce8e6 !important;
        color: #c5221f !important;
        border-color: #c5221f !important;
      }
      .score-big, .q-title, .opt-letter {
        color: #111111 !important;
      }
    }
"""

if ".confirm-box" not in stxt:
    stxt = stxt.replace("  </style>", extra_css + "\n  </style>", 1)

# Update status-strip to include bestScoreBadge
old_status = """<div class="status-strip">
    <div><span class="badge" id="modeBadge">ESAME UFFICIALE · 16 QUESITI</span></div>"""
new_status = """<div class="status-strip">
    <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;"><span class="badge" id="modeBadge">ESAME UFFICIALE · 16 QUESITI</span><span class="best-badge" id="bestScoreBadge" style="display:none;">🏆 Miglior Esito: --</span></div>"""
if "bestScoreBadge" not in stxt:
    assert old_status in stxt, "status-strip anchor not found"
    stxt = stxt.replace(old_status, new_status, 1)

# Update scorePanel buttons to add Print/Save PDF button
old_score_btn = """      <div>
        <button type="button" class="btn btn-primary" onclick="startNewSession()">Nuova Simulazione Randomizzata ↻</button>
      </div>"""
new_score_btn = """      <div class="score-actions">
        <button type="button" class="btn btn-print" onclick="window.print()">🖨 Stampa / Salva Esito PDF</button>
        <button type="button" class="btn btn-primary" onclick="startNewSession()">Nuova Simulazione Randomizzata ↻</button>
      </div>"""
if "window.print()" not in stxt:
    assert old_score_btn in stxt, "scorePanel button anchor not found"
    stxt = stxt.replace(old_score_btn, new_score_btn, 1)

# Update footer-actions to use requestSubmit() and add in-page confirm box
old_footer = """  <div class="footer-actions">
    <div id="footerHint" style="font-size:0.88rem;color:var(--muted);">Seleziona una risposta per ciascuna domanda e premi "Consegna e Calcola Voto (0–100)".</div>
    <button type="button" id="submitBtn" class="btn btn-submit" onclick="gradeExam()">Consegna e Calcola Voto (0–100) ✓</button>
  </div>"""
new_footer = """  <div class="footer-actions">
    <div id="footerHint" style="font-size:0.88rem;color:var(--muted);">Seleziona una risposta per ciascuna domanda e premi "Consegna e Calcola Voto (0–100)".</div>
    <button type="button" id="submitBtn" class="btn btn-submit" onclick="requestSubmit()">Consegna e Calcola Voto (0–100) ✓</button>
  </div>
  <div id="confirmSubmitBox" class="confirm-box" role="alertdialog" aria-live="polite">
    <div id="confirmSubmitMsg" style="font-size:0.9rem;font-weight:600;"></div>
    <div class="confirm-actions">
      <button type="button" class="btn btn-cancel" id="cancelSubmitBtn" onclick="cancelSubmit()">Continua la Prova</button>
      <button type="button" class="btn btn-warn" id="confirmSubmitBtn" onclick="gradeExam(false)">Conferma Consegna Ora ✓</button>
    </div>
  </div>"""
if "confirmSubmitBox" not in stxt:
    assert old_footer in stxt, "footer-actions anchor not found"
    stxt = stxt.replace(old_footer, new_footer, 1)

# Update JS: add refreshBestScoreBadge, requestSubmit, cancelSubmit, hide confirm box on new session, and persist best score on official exam grade
if "function requestSubmit()" not in stxt:
    old_start_reset = 'document.getElementById("scorePanel").style.display = "none";'
    new_start_reset = '''document.getElementById("scorePanel").style.display = "none";
      const cbox = document.getElementById("confirmSubmitBox");
      if (cbox) cbox.classList.remove("show");
      refreshBestScoreBadge();'''
    assert old_start_reset in stxt, "scorePanel reset anchor not found"
    stxt = stxt.replace(old_start_reset, new_start_reset, 1)

    old_grade_sig = "function gradeExam(autoTimeout = false) {"
    new_helpers_and_grade = """function refreshBestScoreBadge() {
      const badge = document.getElementById("bestScoreBadge");
      if (!badge) return;
      try {
        const raw = localStorage.getItem("litm_best_exam_score_v1");
        if (!raw) { badge.style.display = "none"; return; }
        const data = JSON.parse(raw);
        if (typeof data.score === "number") {
          const s = Number.isInteger(data.score) ? data.score : data.score.toFixed(2);
          badge.textContent = "🏆 Miglior Esito: " + s + " / 100";
          badge.style.display = "inline-flex";
        }
      } catch (e) {}
    }

    function requestSubmit() {
      if (isGraded) return;
      const answered = Object.keys(userAnswers).length;
      const total = currentQuestions.length;
      const missing = total - answered;
      if (missing > 0) {
        const box = document.getElementById("confirmSubmitBox");
        const msg = document.getElementById("confirmSubmitMsg");
        msg.textContent = "Hai lasciato " + missing + " domand" + (missing === 1 ? "a" : "e") + " senza risposta su " + total + ". Vuoi consegnare comunque la prova adesso?";
        box.classList.add("show");
        box.scrollIntoView({ behavior: "smooth", block: "nearest" });
        return;
      }
      gradeExam(false);
    }

    function cancelSubmit() {
      const box = document.getElementById("confirmSubmitBox");
      if (box) box.classList.remove("show");
    }

    function gradeExam(autoTimeout = false) {
      cancelSubmit();"""
    assert old_grade_sig in stxt, "gradeExam anchor not found"
    stxt = stxt.replace(old_grade_sig, new_helpers_and_grade, 1)

    old_scroll = 'panel.scrollIntoView({ behavior: "smooth", block: "center" });'
    new_scroll = """try {
        const mode = document.getElementById("modeSelect").value;
        if (mode === "exam") {
          const prevRaw = localStorage.getItem("litm_best_exam_score_v1");
          const prev = prevRaw ? JSON.parse(prevRaw) : null;
          if (!prev || rawScore >= prev.score) {
            localStorage.setItem("litm_best_exam_score_v1", JSON.stringify({
              score: Number(rawScore.toFixed(2)),
              correct: correctCount,
              total: total,
              date: new Date().toISOString().slice(0, 10)
            }));
          }
          refreshBestScoreBadge();
        }
      } catch (e) {}
      panel.scrollIntoView({ behavior: "smooth", block: "center" });"""
    assert old_scroll in stxt, "scrollIntoView anchor not found"
    stxt = stxt.replace(old_scroll, new_scroll, 1)

sim_p.write_text(stxt, encoding="utf-8")
(ROOT_SIMS / "sim_exam.html").write_text(stxt, encoding="utf-8")
print("Upgraded sim_exam.html (confirmation box + print PDF + localStorage best score)!")
