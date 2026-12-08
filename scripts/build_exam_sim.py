
import json, re
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
DOCS = BASE / "web_book" / "src" / "content" / "docs"
PUBLIC_SIMS = BASE / "web_book" / "public" / "simulators"
ROOT_SIMS = BASE / "simulators"

# Let's make sure Chapter 04 also has a question where 'Nessuna delle risposte precedenti' (index 4) is the right answer so all 8 chapters are balanced!
db_path = BASE / "databases" / "exam_questions.json"
db = json.loads(db_path.read_text(encoding="utf-8"))
for q in db["questions"]:
    if q["id"] == "q04_15":
        q["question"] = "Quale tra queste affermazioni sul registratore a nastro magnetico e sulle sessioni in studio del Capitolo 04 è corretta?"
        q["options"] = [
            "L'AEG Magnetophon del 1935 registrava il suono incidendo un solco meccanico con uno stilo di bambù su gommalacca",
            "Il sistema Sel-Sync di Les Paul e Ampex serviva a impedire qualsiasi sovraincisione costringendo a registrare solo dal vivo",
            "I Beatles registrarono Revolver e Sgt. Pepper's ad Abbey Road direttamente su una workstation digitale a 64 tracce Pro Tools",
            "Lo Slapback Echo di Elvis Presley al Sun Studio veniva generato da un plug-in VST aperto su un computer portatile",
            "Nessuna delle risposte precedenti"
        ]
        q["correct"] = 4
        q["explanation"] = "Nessuna delle quattro risposte precedenti è corretta: il Magnetophon usava nastro ferromagnetico con AC Bias, il Sel-Sync serviva proprio a sovraincidere in sincrono, i Beatles incisero su Studer J37 a 4 piste e lo Slapback Echo di Sun Studio nasceva dal ritardo fisico tra le testine di registrazione e riproduzione."

db_path.write_text(json.dumps(db, indent=2, ensure_ascii=False), encoding="utf-8")

CHAPTER_NAMES = {
    "01": "Cap. 01 — Musica, tecnica e creatività: le origini",
    "02": "Cap. 02 — Dalla tradizione orale alla notazione musicale",
    "03": "Cap. 03 — La nascita della registrazione sonora",
    "04": "Cap. 04 — Nastro magnetico, montaggio e studio",
    "05": "Cap. 05 — Laboratorio in studio: ascolto e segnale",
    "06": "Cap. 06 — Strumenti elettronici, sintetizzatori e MIDI",
    "07": "Cap. 07 — Campionamento, remix e cultura del riuso",
    "08": "Cap. 08 — Audio digitale, DAW e home studio"
}

questions_json_str = json.dumps(db["questions"], ensure_ascii=False)
chapter_names_json_str = json.dumps(CHAPTER_NAMES, ensure_ascii=False)

sim_exam_html = f"""<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Simulatore d'Esame Ufficiale LITM — 120 Quesiti Randomizzati</title>
  <style>
    :root {{
      --bg-dark: #0d1117;
      --bg-card: #161b22;
      --bg-opt: #1f2633;
      --bg-opt-hover: #283244;
      --border: #30363d;
      --accent: #388bfd;
      --accent-soft: rgba(56, 139, 253, 0.16);
      --green: #2ea043;
      --green-soft: rgba(46, 160, 67, 0.18);
      --red: #f85149;
      --red-soft: rgba(248, 81, 73, 0.18);
      --text: #e6edf3;
      --muted: #8b949e;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      padding: 18px;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, sans-serif;
      background: var(--bg-dark);
      color: var(--text);
      line-height: 1.55;
    }}
    .exam-toolbar {{
      background: linear-gradient(135deg, #161f2e 0%, #0f1520 100%);
      border: 1px solid rgba(121, 192, 255, 0.25);
      border-radius: 12px;
      padding: 16px 20px;
      margin-bottom: 18px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
    }}
    .toolbar-left h2 {{
      margin: 0 0 4px 0;
      font-size: 1.18rem;
      color: #ffffff;
    }}
    .toolbar-left p {{
      margin: 0;
      font-size: 0.86rem;
      color: var(--muted);
    }}
    .toolbar-controls {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
    }}
    select.mode-select {{
      background: #0d1117;
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 9px 12px;
      font-size: 0.88rem;
      font-weight: 600;
      cursor: pointer;
    }}
    button.btn {{
      border: none;
      border-radius: 8px;
      padding: 9px 16px;
      font-size: 0.88rem;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.15s ease;
    }}
    button.btn-primary {{
      background: var(--accent);
      color: #ffffff;
    }}
    button.btn-primary:hover {{
      background: #58a6ff;
    }}
    button.btn-submit {{
      background: var(--green);
      color: #ffffff;
      padding: 12px 24px;
      font-size: 0.98rem;
    }}
    button.btn-submit:hover {{
      background: #3fb950;
    }}
    .status-strip {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 16px;
      margin-bottom: 18px;
      font-size: 0.88rem;
    }}
    .badge {{
      display: inline-block;
      padding: 3px 9px;
      border-radius: 999px;
      font-size: 0.75rem;
      font-weight: 700;
      background: var(--accent-soft);
      color: #79c0ff;
      border: 1px solid rgba(121, 192, 255, 0.25);
    }}
    .score-panel {{
      display: none;
      background: linear-gradient(135deg, #132238 0%, #0f1724 100%);
      border: 2px solid var(--accent);
      border-radius: 14px;
      padding: 20px 24px;
      margin-bottom: 22px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
    }}
    .score-top {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }}
    .score-big {{
      font-size: 2.5rem;
      font-weight: 800;
      color: #ffffff;
      line-height: 1.1;
    }}
    .score-sub {{
      font-size: 0.95rem;
      color: #a5b4c4;
      margin-top: 4px;
    }}
    .q-card {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px 20px;
      margin-bottom: 16px;
      transition: border-color 0.2s ease;
    }}
    .q-card.answered {{
      border-color: rgba(56, 139, 253, 0.55);
    }}
    .q-card.correct-card {{
      border-color: var(--green);
    }}
    .q-card.wrong-card {{
      border-color: var(--red);
    }}
    .q-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 10px;
      gap: 8px;
    }}
    .q-num {{
      font-size: 0.8rem;
      font-weight: 800;
      color: #58a6ff;
      text-transform: uppercase;
      letter-spacing: 0.06em;
    }}
    .q-chap {{
      font-size: 0.76rem;
      color: var(--muted);
      background: rgba(255, 255, 255, 0.05);
      padding: 2px 8px;
      border-radius: 6px;
    }}
    .q-title {{
      font-size: 1.02rem;
      font-weight: 700;
      color: #ffffff;
      margin: 0 0 14px 0;
    }}
    .options-list {{
      display: flex;
      flex-direction: column;
      gap: 8px;
    }}
    .opt-label {{
      display: flex;
      align-items: flex-start;
      gap: 10px;
      background: var(--bg-opt);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 9px;
      padding: 10px 14px;
      cursor: pointer;
      font-size: 0.92rem;
      transition: all 0.15s ease;
    }}
    .opt-label:hover {{
      background: var(--bg-opt-hover);
      border-color: rgba(121, 192, 255, 0.35);
    }}
    .opt-label.selected {{
      background: var(--accent-soft);
      border-color: var(--accent);
      color: #ffffff;
      font-weight: 600;
    }}
    .opt-label.is-correct {{
      background: var(--green-soft) !important;
      border-color: var(--green) !important;
      color: #aff5b4 !important;
      font-weight: 700;
    }}
    .opt-label.is-wrong {{
      background: var(--red-soft) !important;
      border-color: var(--red) !important;
      color: #ffa198 !important;
    }}
    .opt-label input {{
      margin-top: 4px;
      accent-color: var(--accent);
      cursor: pointer;
    }}
    .opt-letter {{
      font-weight: 800;
      color: #79c0ff;
      min-width: 20px;
    }}
    .explanation-box {{
      display: none;
      margin-top: 12px;
      padding: 11px 14px;
      border-radius: 8px;
      background: rgba(13, 17, 23, 0.75);
      border-left: 4px solid var(--accent);
      font-size: 0.87rem;
      color: #c9d1d9;
    }}
    .footer-actions {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px 20px;
      margin-top: 20px;
    }}
  </style>
</head>
<body>
  <div class="exam-toolbar">
    <div class="toolbar-left">
      <h2>Simulatore d'Esame Ufficiale LITM (Scala 0–100)</h2>
      <p>Banca dati certificata: 120 quesiti (15 per ciascuno degli 8 capitoli) · 4 opzioni + "Nessuna delle risposte precedenti"</p>
    </div>
    <div class="toolbar-controls">
      <select id="modeSelect" class="mode-select" aria-label="Modalità di simulazione">
        <option value="exam">Simulazione Esame Ufficiale (16 Domande: 2 per Capitolo)</option>
        <option value="01">Allenamento Capitolo 01 (15 Domande)</option>
        <option value="02">Allenamento Capitolo 02 (15 Domande)</option>
        <option value="03">Allenamento Capitolo 03 (15 Domande)</option>
        <option value="04">Allenamento Capitolo 04 (15 Domande)</option>
        <option value="05">Allenamento Capitolo 05 (15 Domande)</option>
        <option value="06">Allenamento Capitolo 06 (15 Domande)</option>
        <option value="07">Allenamento Capitolo 07 (15 Domande)</option>
        <option value="08">Allenamento Capitolo 08 (15 Domande)</option>
      </select>
      <button type="button" class="btn btn-primary" onclick="startNewSession()">Genera Nuova Prova Randomizzata ↻</button>
    </div>
  </div>

  <div class="status-strip">
    <div><span class="badge" id="modeBadge">ESAME UFFICIALE · 16 QUESITI</span></div>
    <div id="progressText" style="font-weight:600;color:#c9d1d9;">Risposte selezionate: 0 / 16</div>
  </div>

  <div id="scorePanel" class="score-panel">
    <div class="score-top">
      <div>
        <div class="score-big" id="scoreValue">0 / 100</div>
        <div class="score-sub" id="scoreDetails">Risposte esatte: 0 su 16</div>
      </div>
      <div>
        <button type="button" class="btn btn-primary" onclick="startNewSession()">Nuova Simulazione Randomizzata ↻</button>
      </div>
    </div>
  </div>

  <div id="questionsContainer"></div>

  <div class="footer-actions">
    <div id="footerHint" style="font-size:0.88rem;color:var(--muted);">Seleziona una risposta per ciascuna domanda e premi "Consegna e Calcola Voto (0–100)".</div>
    <button type="button" id="submitBtn" class="btn btn-submit" onclick="gradeExam()">Consegna e Calcola Voto (0–100) ✓</button>
  </div>

  <script>
    const ALL_QUESTIONS = {questions_json_str};
    const CHAPTER_NAMES = {chapter_names_json_str};
    const LETTERS = ["A", "B", "C", "D", "E"];

    let currentQuestions = [];
    let userAnswers = {{}};
    let isGraded = false;

    function shuffleArray(arr) {{
      const a = arr.slice();
      for (let i = a.length - 1; i > 0; i--) {{
        const j = Math.floor(Math.random() * (i + 1));
        const tmp = a[i];
        a[i] = a[j];
        a[j] = tmp;
      }}
      return a;
    }}

    function prepareQuestion(rawQ) {{
      // Shuffle options 0..3 while keeping option 4 ("Nessuna delle risposte precedenti") fixed at index 4 (E)
      const firstFour = [0, 1, 2, 3].map(idx => ({{
        text: rawQ.options[idx],
        isCorrect: rawQ.correct === idx
      }}));
      const shuffledFour = shuffleArray(firstFour);
      const finalOptions = shuffledFour.concat([{{
        text: rawQ.options[4],
        isCorrect: rawQ.correct === 4
      }}]);
      const newCorrectIndex = finalOptions.findIndex(o => o.isCorrect);
      return {{
        id: rawQ.id,
        chapter: rawQ.chapter,
        question: rawQ.question,
        options: finalOptions.map(o => o.text),
        correct: newCorrectIndex,
        explanation: rawQ.explanation
      }};
    }}

    function startNewSession() {{
      const mode = document.getElementById("modeSelect").value;
      userAnswers = {{}};
      isGraded = false;
      document.getElementById("scorePanel").style.display = "none";
      document.getElementById("submitBtn").disabled = false;
      document.getElementById("submitBtn").style.opacity = "1";

      let selectedRaw = [];
      if (mode === "exam") {{
        const chapters = ["01", "02", "03", "04", "05", "06", "07", "08"];
        chapters.forEach(ch => {{
          const pool = ALL_QUESTIONS.filter(q => q.chapter === ch);
          const picked = shuffleArray(pool).slice(0, 2);
          selectedRaw = selectedRaw.concat(picked);
        }});
        document.getElementById("modeBadge").textContent = "SIMULAZIONE ESAME UFFICIALE · 16 QUESITI (2 PER CAPITOLO)";
      }} else {{
        const pool = ALL_QUESTIONS.filter(q => q.chapter === mode);
        selectedRaw = shuffleArray(pool);
        document.getElementById("modeBadge").textContent = "ALLENAMENTO INTEGRALE · " + CHAPTER_NAMES[mode].toUpperCase() + " (15 QUESITI)";
      }}

      currentQuestions = selectedRaw.map(prepareQuestion);
      renderQuestions();
      updateProgress();
      window.scrollTo({{ top: 0, behavior: "smooth" }});
    }}

    function renderQuestions() {{
      const container = document.getElementById("questionsContainer");
      container.innerHTML = "";
      currentQuestions.forEach((q, idx) => {{
        const card = document.createElement("div");
        card.className = "q-card";
        card.id = "card_" + idx;

        const header = document.createElement("div");
        header.className = "q-header";
        header.innerHTML = '<span class="q-num">Domanda ' + (idx + 1) + ' di ' + currentQuestions.length + '</span>' +
                           '<span class="q-chap">' + CHAPTER_NAMES[q.chapter] + '</span>';

        const title = document.createElement("h3");
        title.className = "q-title";
        title.textContent = q.question;

        const optList = document.createElement("div");
        optList.className = "options-list";

        q.options.forEach((optText, optIdx) => {{
          const label = document.createElement("label");
          label.className = "opt-label";
          label.id = "lbl_" + idx + "_" + optIdx;

          const radio = document.createElement("input");
          radio.type = "radio";
          radio.name = "q_" + idx;
          radio.value = optIdx;
          radio.onchange = () => selectAnswer(idx, optIdx);

          const letterSpan = document.createElement("span");
          letterSpan.className = "opt-letter";
          letterSpan.textContent = LETTERS[optIdx] + ")";

          const textSpan = document.createElement("span");
          textSpan.textContent = optText;

          label.appendChild(radio);
          label.appendChild(letterSpan);
          label.appendChild(textSpan);
          optList.appendChild(label);
        }});

        const exp = document.createElement("div");
        exp.className = "explanation-box";
        exp.id = "exp_" + idx;
        exp.innerHTML = "<strong>Spiegazione Didattica:</strong> " + q.explanation;

        card.appendChild(header);
        card.appendChild(title);
        card.appendChild(optList);
        card.appendChild(exp);
        container.appendChild(card);
      }});
    }}

    function selectAnswer(qIdx, optIdx) {{
      if (isGraded) return;
      userAnswers[qIdx] = optIdx;
      const card = document.getElementById("card_" + qIdx);
      card.classList.add("answered");
      for (let i = 0; i < 5; i++) {{
        const lbl = document.getElementById("lbl_" + qIdx + "_" + i);
        if (i === optIdx) lbl.classList.add("selected");
        else lbl.classList.remove("selected");
      }}
      updateProgress();
    }}

    function updateProgress() {{
      const count = Object.keys(userAnswers).length;
      const total = currentQuestions.length;
      document.getElementById("progressText").textContent = "Risposte selezionate: " + count + " / " + total;
    }}

    function gradeExam() {{
      if (isGraded) return;
      isGraded = true;
      let correctCount = 0;
      const total = currentQuestions.length;

      currentQuestions.forEach((q, idx) => {{
        const chosen = userAnswers[idx];
        const card = document.getElementById("card_" + idx);
        const exp = document.getElementById("exp_" + idx);
        exp.style.display = "block";

        if (chosen === q.correct) {{
          correctCount++;
          card.classList.add("correct-card");
        }} else {{
          card.classList.add("wrong-card");
        }}

        for (let i = 0; i < 5; i++) {{
          const lbl = document.getElementById("lbl_" + idx + "_" + i);
          const input = lbl.querySelector("input");
          input.disabled = true;
          if (i === q.correct) {{
            lbl.classList.add("is-correct");
          }} else if (chosen === i && chosen !== q.correct) {{
            lbl.classList.add("is-wrong");
          }}
        }}
      }});

      const rawScore = (correctCount / total) * 100;
      const roundedScore = Number.isInteger(rawScore) ? rawScore : rawScore.toFixed(2);
      const trent = Math.round((correctCount / total) * 30);
      let band = "";
      if (rawScore >= 90) band = "Eccellente (30 / 30 e Lode)";
      else if (rawScore >= 75) band = "Ottimo (" + trent + "/30 — Preparazione solida)";
      else if (rawScore >= 60) band = "Superato (" + trent + "/30 — Sufficienza piena)";
      else band = "Insufficiente (" + trent + "/30 — Si consiglia il ripasso dei capitoli)";

      const panel = document.getElementById("scorePanel");
      document.getElementById("scoreValue").textContent = roundedScore + " / 100";
      document.getElementById("scoreDetails").innerHTML =
        "Risposte esatte: <strong>" + correctCount + " su " + total + "</strong> (6,25 punti per quesito in modalità esame) · Esito: <strong>" + band + "</strong>";
      panel.style.display = "block";
      document.getElementById("submitBtn").disabled = true;
      document.getElementById("submitBtn").style.opacity = "0.5";
      panel.scrollIntoView({{ behavior: "smooth", block: "center" }});
    }}

    document.getElementById("modeSelect").addEventListener("change", startNewSession);
    startNewSession();
  </script>
</body>
</html>
"""

(PUBLIC_SIMS / "sim_exam.html").write_text(sim_exam_html, encoding="utf-8")
(ROOT_SIMS / "sim_exam.html").write_text(sim_exam_html, encoding="utf-8")
print("Generated sim_exam.html with 120 questions!")
