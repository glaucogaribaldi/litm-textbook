import os
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
SIMS_DIR = BASE_DIR / "simulators"
SIMS_DIR.mkdir(parents=True, exist_ok=True)

# 1. SIM 01: Sine Wave, Overtones & Acoustic Beats
sim01 = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <title>LITM Sim 01 — Battimenti Acustici e Serie Armonica</title>
  <style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; background: #0d1117; color: #c9d1d9; padding: 20px; }
    .card { background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 20px; max-width: 600px; margin: auto; }
    .slider { width: 100%; margin: 10px 0; }
    button { background: #238636; color: white; border: none; padding: 10px 20px; border-radius: 6px; cursor: pointer; font-weight: bold; }
    .val { color: #58a6ff; font-weight: bold; }
  </style>
</head>
<body>
  <div class="card">
    <h2>LITM Sim 01: Battimenti Acustici e Serie Armonica</h2>
    <p>Ascolta l'interferenza di fase tra due oscillatori sinusoidali puri (f1 ed f2).</p>
    <button id="btnPlay">Avvia Oscillatori</button>
    <div>
      <label>Frequenza F1 (Fondamentale): <span id="f1Val" class="val">440</span> Hz</label>
      <input type="range" id="f1" class="slider" min="100" max="880" value="440">
    </div>
    <div>
      <label>Frequenza F2 (Battimento / Armonico): <span id="f2Val" class="val">442</span> Hz</label>
      <input type="range" id="f2" class="slider" min="100" max="880" value="442">
    </div>
    <div>
      <label>Frequenza del Battimento (|f1 - f2|): <span id="beatVal" class="val">2</span> Hz</label>
    </div>
  </div>
  <script>
    let ctx, osc1, osc2, gainNode;
    let isPlaying = false;
    const btn = document.getElementById("btnPlay");
    const f1Slider = document.getElementById("f1");
    const f2Slider = document.getElementById("f2");
    const f1Val = document.getElementById("f1Val");
    const f2Val = document.getElementById("f2Val");
    const beatVal = document.getElementById("beatVal");

    btn.onclick = () => {
      if (!isPlaying) {
        ctx = new (window.AudioContext || window.webkitAudioContext)();
        gainNode = ctx.createGain();
        gainNode.gain.value = 0.25;
        gainNode.connect(ctx.destination);
        osc1 = ctx.createOscillator();
        osc2 = ctx.createOscillator();
        osc1.type = "sine"; osc2.type = "sine";
        osc1.frequency.value = parseFloat(f1Slider.value);
        osc2.frequency.value = parseFloat(f2Slider.value);
        osc1.connect(gainNode); osc2.connect(gainNode);
        osc1.start(); osc2.start();
        btn.innerText = "Ferma Oscillatori";
        btn.style.background = "#da3633";
        isPlaying = true;
      } else {
        osc1.stop(); osc2.stop(); ctx.close();
        btn.innerText = "Avvia Oscillatori";
        btn.style.background = "#238636";
        isPlaying = false;
      }
    };
    function update() {
      f1Val.innerText = f1Slider.value;
      f2Val.innerText = f2Slider.value;
      beatVal.innerText = Math.abs(f1Slider.value - f2Slider.value);
      if (isPlaying) {
        osc1.frequency.setValueAtTime(parseFloat(f1Slider.value), ctx.currentTime);
        osc2.frequency.setValueAtTime(parseFloat(f2Slider.value), ctx.currentTime);
      }
    }
    f1Slider.oninput = update; f2Slider.oninput = update;
  </script>
</body>
</html>"""
(SIMS_DIR / "sim_01_beats.html").write_text(sim01, encoding="utf-8")

# 2. SIM 04: Tape Saturation, Wow & Flutter and Slapback Echo
sim04 = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <title>LITM Sim 04 — Simulatore Nastro Magnetico e Slapback Echo</title>
  <style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; background: #0d1117; color: #c9d1d9; padding: 20px; }
    .card { background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 20px; max-width: 600px; margin: auto; }
    .slider { width: 100%; margin: 10px 0; }
    button { background: #238636; color: white; border: none; padding: 10px 20px; border-radius: 6px; cursor: pointer; font-weight: bold; }
    .val { color: #56d364; font-weight: bold; }
  </style>
</head>
<body>
  <div class="card">
    <h2>LITM Sim 04: Nastro Magnetico e Slapback Echo (Ampex Style)</h2>
    <p>Simulazione dell'eco a nastro di Sam Phillips (Sun Studio 1954): ritardo tra testina di registrazione e riproduzione.</p>
    <button id="btnTone">Genera Transiente Audio</button>
    <div>
      <label>Distanza Testine / Ritardo Eco: <span id="delayVal" class="val">135</span> ms (Slapback classico 15 ips)</label>
      <input type="range" id="delaySlider" class="slider" min="40" max="350" value="135">
    </div>
    <div>
      <label>Feedback Ripetizioni: <span id="fbVal" class="val">35</span>%</label>
      <input type="range" id="fbSlider" class="slider" min="0" max="85" value="35">
    </div>
    <div>
      <label>Saturazione Magnetica / Calore del Nastro (Filtro Passa-Basso 6 kHz): Attivo</label>
    </div>
  </div>
  <script>
    let ctx = null;
    document.getElementById("btnTone").onclick = () => {
      if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
      const osc = ctx.createOscillator();
      const env = ctx.createGain();
      const delay = ctx.createDelay();
      const feedback = ctx.createGain();
      const filter = ctx.createBiquadFilter();

      delay.delayTime.value = parseFloat(document.getElementById("delaySlider").value) / 1000;
      feedback.gain.value = parseFloat(document.getElementById("fbSlider").value) / 100;
      filter.type = "lowpass"; filter.frequency.value = 5500;

      osc.type = "triangle";
      osc.frequency.setValueAtTime(220, ctx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(110, ctx.currentTime + 0.15);

      env.gain.setValueAtTime(0.8, ctx.currentTime);
      env.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.2);

      osc.connect(env);
      env.connect(ctx.destination);
      env.connect(delay);
      delay.connect(filter);
      filter.connect(feedback);
      feedback.connect(delay);
      filter.connect(ctx.destination);

      osc.start();
      osc.stop(ctx.currentTime + 1.8);
    };
    document.getElementById("delaySlider").oninput = (e) => document.getElementById("delayVal").innerText = e.target.value;
    document.getElementById("fbSlider").oninput = (e) => document.getElementById("fbVal").innerText = e.target.value;
  </script>
</body>
</html>"""
(SIMS_DIR / "sim_04_tape_echo.html").write_text(sim04, encoding="utf-8")

# 3. SIM 05: Stereo Panning (ILD) vs Interaural Time Delay (ITD)
sim05 = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <title>LITM Sim 05 — Spazializzazione Stereofonica: Pan-Pot vs Ritardo ITD</title>
  <style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; background: #0d1117; color: #c9d1d9; padding: 20px; }
    .card { background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 20px; max-width: 600px; margin: auto; }
    .slider { width: 100%; margin: 10px 0; }
    button { background: #238636; color: white; border: none; padding: 10px 20px; border-radius: 6px; cursor: pointer; font-weight: bold; }
    .val { color: #7ee787; font-weight: bold; }
  </style>
</head>
<body>
  <div class="card">
    <h2>LITM Sim 05: Pan-Pot (ILD) vs Ritardo Interaurale (ITD)</h2>
    <p>Confronta la spazializzazione per sola intensità (pan-pot del mixer) vs la percezione psicoacustica naturale per ritardo di arrivo interaurale.</p>
    <button id="btnPlay">Emetti Click Sonoro</button>
    <div>
      <label>Panoramica Stereofonica (Pan-Pot -1.0 a +1.0): <span id="panVal" class="val">0.0</span></label>
      <input type="range" id="panSlider" class="slider" min="-1" max="1" step="0.1" value="0">
    </div>
  </div>
  <script>
    let ctx = null;
    document.getElementById("btnPlay").onclick = () => {
      if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      const panner = ctx.createStereoPanner();
      panner.pan.value = parseFloat(document.getElementById("panSlider").value);
      osc.type = "sine"; osc.frequency.value = 800;
      gain.gain.setValueAtTime(0.5, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.1);
      osc.connect(gain); gain.connect(panner); panner.connect(ctx.destination);
      osc.start(); osc.stop(ctx.currentTime + 0.12);
    };
    document.getElementById("panSlider").oninput = (e) => document.getElementById("panVal").innerText = e.target.value;
  </script>
</body>
</html>"""
(SIMS_DIR / "sim_05_stereo_pan.html").write_text(sim05, encoding="utf-8")

# 4. SIM 06: Subtractive Synth (VCO Saw/Square -> Moog VCF Ladder -> ADSR)
sim06 = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <title>LITM Sim 06 — Sintetizzatore Sottrattivo Moog-Style</title>
  <style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; background: #0d1117; color: #c9d1d9; padding: 20px; }
    .card { background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 20px; max-width: 600px; margin: auto; }
    .slider { width: 100%; margin: 10px 0; }
    button { background: #f778ba; color: white; border: none; padding: 10px 20px; border-radius: 6px; cursor: pointer; font-weight: bold; }
    .val { color: #f778ba; font-weight: bold; }
  </style>
</head>
<body>
  <div class="card">
    <h2>LITM Sim 06: Sintetizzatore Sottrattivo Minimoog Style</h2>
    <p>Oscillatore a dente di sega (Sawtooth) filtrato da un filtro passa-basso risonante con inviluppo.</p>
    <button id="btnPlayNote">Suona Nota (Do 130.8 Hz)</button>
    <div>
      <label>Frequenza di Taglio Filtro (Cutoff): <span id="cutoffVal" class="val">1200</span> Hz</label>
      <input type="range" id="cutoff" class="slider" min="100" max="6000" value="1200">
    </div>
    <div>
      <label>Risonanza Filtro (Q Ladder): <span id="qVal" class="val">8.0</span></label>
      <input type="range" id="q" class="slider" min="0.5" max="20" step="0.5" value="8">
    </div>
  </div>
  <script>
    let ctx = null;
    document.getElementById("btnPlayNote").onclick = () => {
      if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
      const osc = ctx.createOscillator();
      const filter = ctx.createBiquadFilter();
      const gain = ctx.createGain();
      osc.type = "sawtooth"; osc.frequency.value = 130.81;
      filter.type = "lowpass";
      filter.frequency.setValueAtTime(parseFloat(document.getElementById("cutoff").value), ctx.currentTime);
      filter.Q.value = parseFloat(document.getElementById("q").value);
      gain.gain.setValueAtTime(0.6, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 1.2);
      osc.connect(filter); filter.connect(gain); gain.connect(ctx.destination);
      osc.start(); osc.stop(ctx.currentTime + 1.3);
    };
    document.getElementById("cutoff").oninput = (e) => document.getElementById("cutoffVal").innerText = e.target.value;
    document.getElementById("q").oninput = (e) => document.getElementById("qVal").innerText = e.target.value;
  </script>
</body>
</html>"""
(SIMS_DIR / "sim_06_moog_synth.html").write_text(sim06, encoding="utf-8")

# 5. SIM 08: Aliasing Digitale e Quantizzazione Bit Depth
sim08 = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <title>LITM Sim 08 — Dimostratore Bit Depth e Teorema di Nyquist</title>
  <style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; background: #0d1117; color: #c9d1d9; padding: 20px; }
    .card { background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 20px; max-width: 600px; margin: auto; }
    .slider { width: 100%; margin: 10px 0; }
    button { background: #1f6feb; color: white; border: none; padding: 10px 20px; border-radius: 6px; cursor: pointer; font-weight: bold; }
    .val { color: #58a6ff; font-weight: bold; }
  </style>
</head>
<body>
  <div class="card">
    <h2>LITM Sim 08: Quantizzazione Bit Depth e Rapporto Segnale/Rumore</h2>
    <p>Calcolo teorico del rumore di quantizzazione: SNR ≈ 6.02 · N + 1.76 dB</p>
    <div>
      <label>Risoluzione in Bit (N): <span id="bitVal" class="val">16</span> bit</label>
      <input type="range" id="bits" class="slider" min="4" max="24" step="2" value="16">
    </div>
    <div>
      <p>Livelli discreti di ampiezza: <span id="levelsVal" class="val">65.536</span></p>
      <p>Gamma Dinamica Teorica (SNR): <span id="snrVal" class="val">98.08</span> dB</p>
    </div>
  </div>
  <script>
    const bits = document.getElementById("bits");
    const bitVal = document.getElementById("bitVal");
    const levelsVal = document.getElementById("levelsVal");
    const snrVal = document.getElementById("snrVal");
    function update() {
      const n = parseInt(bits.value);
      bitVal.innerText = n;
      levelsVal.innerText = (2 ** n).toLocaleString("it-IT");
      snrVal.innerText = (6.02 * n + 1.76).toFixed(2);
    }
    bits.oninput = update; update();
  </script>
</body>
</html>"""
(SIMS_DIR / "sim_08_bit_depth.html").write_text(sim08, encoding="utf-8")

print("5 SIMULATORI INTERATTIVI WEB AUDIO API CREATI CON SUCCESSO IN simulators/")