import ftplib, json, subprocess, sys
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
WEB_BOOK = BASE / "web_book"
PUBLIC_SIMS = WEB_BOOK / "public" / "simulators"
ROOT_SIMS = BASE / "simulators"
DIST_SIMS = WEB_BOOK / "dist" / "simulators"
DOCS = WEB_BOOK / "src" / "content" / "docs"

sim_p = PUBLIC_SIMS / "sim_exam.html"
html = sim_p.read_text(encoding="utf-8")

# Add timer badge styling
timer_css = """
    .timer-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 12px;
      border-radius: 999px;
      font-size: 0.88rem;
      font-weight: 800;
      font-variant-numeric: tabular-nums;
      background: rgba(46, 160, 67, 0.16);
      color: #3fb950;
      border: 1px solid rgba(46, 160, 67, 0.35);
    }
    .timer-badge.warning {
      background: rgba(210, 153, 34, 0.18);
      color: #e3b341;
      border-color: rgba(210, 153, 34, 0.45);
    }
    .timer-badge.danger {
      background: rgba(248, 81, 73, 0.22);
      color: #ff7b72;
      border-color: rgba(248, 81, 73, 0.55);
    }
"""

html = html.replace("  </style>", timer_css + "\n  </style>")

# Add timer element in status-strip
old_strip = '<div id="progressText" style="font-weight:600;color:#c9d1d9;">Risposte selezionate: 0 / 16</div>'
new_strip = (
    '<div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap;">'
    '<span class="timer-badge" id="timerBadge">⏱ Tempo residuo: 25:00</span>'
    '<span id="progressText" style="font-weight:600;color:#c9d1d9;">Risposte selezionate: 0 / 16</span>'
    '</div>'
)
html = html.replace(old_strip, new_strip)

# Add timer variables and countdown functions in JS
old_vars = "    let currentQuestions = [];\n    let userAnswers = {};\n    let isGraded = false;"
new_vars = (
    "    let currentQuestions = [];\n"
    "    let userAnswers = {};\n"
    "    let isGraded = false;\n"
    "    const EXAM_DURATION_SEC = 25 * 60;\n"
    "    let remainingSeconds = EXAM_DURATION_SEC;\n"
    "    let timerInterval = null;\n"
    "    let elapsedSeconds = 0;\n"
    "\n"
    "    function formatMMSS(sec) {\n"
    "      const m = Math.floor(sec / 60);\n"
    "      const s = sec % 60;\n"
    "      return (m < 10 ? '0' + m : m) + ':' + (s < 10 ? '0' + s : s);\n"
    "    }\n"
    "\n"
    "    function updateTimerUI() {\n"
    "      const b = document.getElementById('timerBadge');\n"
    "      if (!b) return;\n"
    "      b.textContent = '⏱ Tempo residuo: ' + formatMMSS(remainingSeconds);\n"
    "      b.classList.remove('warning', 'danger');\n"
    "      if (remainingSeconds <= 180) b.classList.add('danger');\n"
    "      else if (remainingSeconds <= 300) b.classList.add('warning');\n"
    "    }\n"
    "\n"
    "    function startCountdown() {\n"
    "      if (timerInterval) clearInterval(timerInterval);\n"
    "      remainingSeconds = EXAM_DURATION_SEC;\n"
    "      elapsedSeconds = 0;\n"
    "      updateTimerUI();\n"
    "      timerInterval = setInterval(() => {\n"
    "        if (isGraded) { clearInterval(timerInterval); return; }\n"
    "        remainingSeconds--;\n"
    "        elapsedSeconds++;\n"
    "        updateTimerUI();\n"
    "        if (remainingSeconds <= 0) {\n"
    "          clearInterval(timerInterval);\n"
    "          gradeExam(true);\n"
    "        }\n"
    "      }, 1000);\n"
    "    }"
)
html = html.replace(old_vars, new_vars)

# Trigger startCountdown() inside startNewSession()
html = html.replace(
    "      renderQuestions();\n      updateProgress();",
    "      renderQuestions();\n      updateProgress();\n      startCountdown();"
)

# Update gradeExam() to stop timer and display time elapsed / timeout notice
old_grade = "    function gradeExam() {\n      if (isGraded) return;\n      isGraded = true;"
new_grade = "    function gradeExam(autoTimeout = false) {\n      if (isGraded) return;\n      isGraded = true;\n      if (timerInterval) clearInterval(timerInterval);"
html = html.replace(old_grade, new_grade)

old_details = '"Risposte esatte: <strong>" + correctCount + " su " + total + "</strong> (6,25 punti per quesito in modalità esame) · Esito: <strong>" + band + "</strong>";'
new_details = ' (autoTimeout ? "<span style=\"color:#ff7b72;font-weight:700;\">[TEMPO SCADUTO: 25:00]</span> · " : "") + "Risposte esatte: <strong>" + correctCount + " su " + total + "</strong> (6,25 pt/quesito) · Tempo impiegato: <strong>" + formatMMSS(elapsedSeconds) + " / 25:00</strong> · Esito: <strong>" + band + "</strong>";'
html = html.replace(old_details, new_details)

for p in (PUBLIC_SIMS / "sim_exam.html", ROOT_SIMS / "sim_exam.html"):
    p.write_text(html, encoding="utf-8")
if DIST_SIMS.exists():
    (DIST_SIMS / "sim_exam.html").write_text(html, encoding="utf-8")

# Also mention the 25-minute countdown in test-esame.mdx callout
mdx_p = DOCS / "test-esame.mdx"
mtxt = mdx_p.read_text(encoding="utf-8")
mtxt = mtxt.replace(
    "senza penalità per le risposte errate).",
    "senza penalità per le risposte errate, soglia di superamento <strong>60/100</strong>) con un <strong>timer ufficiale di 25 minuti</strong> (allo scadere del tempo la prova viene consegnata e valutata automaticamente)."
)
mdx_p.write_text(mtxt, encoding="utf-8")

# Rebuild and upload test-esame/index.html and simulators/sim_exam.html via FTP
r1 = subprocess.run(["npm", "run", "build"], cwd=str(WEB_BOOK), capture_output=True, text=True, encoding="utf-8", errors="replace")
print("BUILD_RC:", r1.returncode)

ftp_cfg_path = Path("/home/pianodivino/.openclaw/workspace/feltrinelli_vintage/ftp_config.json")
cfg = json.loads(ftp_cfg_path.read_text(encoding="utf-8"))
ftp = ftplib.FTP(cfg["host"], timeout=30)
ftp.login(cfg["user"], cfg["password"])

ftp.cwd("/www.pianodivino.com/audiocorso/simulators")
with open(WEB_BOOK / "dist" / "simulators" / "sim_exam.html", "rb") as f:
    ftp.storbinary("STOR sim_exam.html", f)
print("Uploaded simulators/sim_exam.html")

ftp.cwd("/www.pianodivino.com/audiocorso/test-esame")
with open(WEB_BOOK / "dist" / "test-esame" / "index.html", "rb") as f:
    ftp.storbinary("STOR index.html", f)
print("Uploaded test-esame/index.html")
ftp.quit()
print("TIMER_25MIN_DEPLOYED!")