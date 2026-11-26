import shutil, json
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
WEB_BOOK = BASE_DIR / "web_book"
PUBLIC_ASSETS = WEB_BOOK / "public" / "assets"
SIMS_DIR = BASE_DIR / "simulators"
PUBLIC_SIMS = WEB_BOOK / "public" / "simulators"

# 1. Copia 57 immagini estratte dalle slide in public/assets/slide-media/
slide_media_src = BASE_DIR / "sources" / "extracted-slide-media"
slide_media_dst = PUBLIC_ASSETS / "slide-media"
if slide_media_dst.exists():
    shutil.rmtree(slide_media_dst)
shutil.copytree(slide_media_src, slide_media_dst)
print("COPIED_SLIDE_MEDIA_DIRS:", [d.name for d in slide_media_dst.iterdir()])

# 2. Creiamo i 3 simulatori mancanti (02 Guidonian Hand, 03 Acoustic Horn Filter, 07 MPC Breakbeat Chopper)
sim02 = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <title>LITM Sim 02 — Mano Guidoniana & Esacordo Naturale (Ut-Re-Mi-Fa-Sol-La)</title>
  <style>
    body { font-family: "Inter", -apple-system, sans-serif; background: #0b0f17; color: #e6edf3; padding: 18px; margin: 0; }
    .card { background: #141b26; border: 1px solid #263345; border-radius: 12px; padding: 20px; max-width: 680px; margin: auto; }
    h2 { margin-top: 0; font-size: 1.2rem; color: #d2a8ff; }
    .grid { display: grid; grid-template-columns: repeat(6, 1fr); gap: 8px; margin: 16px 0; }
    button.note-btn { background: #1f293a; border: 1px solid #3b4c66; color: #fff; padding: 14px 6px; border-radius: 8px; cursor: pointer; font-weight: 700; transition: transform 0.1s; }
    button.note-btn:hover, button.note-btn.active { background: #8957e5; border-color: #d2a8ff; transform: translateY(-2px); }
    .meta { font-size: 0.85rem; color: #8b949e; margin-top: 10px; line-height: 1.5; }
    .status { background: #0d1117; border: 1px solid #30363d; padding: 10px 14px; border-radius: 8px; font-family: monospace; color: #79c0ff; margin-top: 12px; }
  </style>
</head>
<body>
  <div class="card">
    <h2>LITM Sim 02: Esacordo Guidoniano & Solmisazione (Inno Ut Queant Laxis)</h2>
    <p style="font-size:0.9rem;color:#a5b4c4;">Suona i 6 gradi dell'esacordo naturale codificati da Guido d'Arezzo (~1025) con intonazione pitagorica pura rispetto al Temperamento Equabile moderno.</p>
    <div class="grid" id="noteGrid"></div>
    <div class="status" id="infoBox">Seleziona una sillaba guidoniana per ascoltare il grado dell'esacordo...</div>
    <div class="meta">Notare il semitono diatonico centrale tra <strong>Mi e Fa</strong> (rapporto pitagorico 256/243 ≈ 90.2 cent), cuore del sistema di mutazione esacordale.</div>
  </div>
  <script>
    const notes = [
      { syl: "UT (Do)", verse: "Ut queant laxis", freq: 261.63, ratio: "1:1 (Unisono)" },
      { syl: "RE", verse: "Resonare fibris", freq: 294.33, ratio: "9:8 (Tono Maggiore)" },
      { syl: "MI", verse: "Mira gestorum", freq: 331.12, ratio: "81:64 (Ditono Pitagorico)" },
      { syl: "FA", verse: "Famuli tuorum", freq: 348.83, ratio: "4:3 (Quarta Giusta)" },
      { syl: "SOL", verse: "Solve polluti", freq: 392.44, ratio: "3:2 (Quinta Giusta)" },
      { syl: "LA", verse: "Labii reatum", freq: 441.49, ratio: "27:16 (Sesta Pitagorica)" }
    ];
    let ctx;
    const grid = document.getElementById("noteGrid");
    const info = document.getElementById("infoBox");
    notes.forEach(n => {
      const b = document.createElement("button");
      b.className = "note-btn";
      b.innerHTML = `<div style="font-size:1.05rem;">${n.syl}</div><div style="font-size:0.72rem;color:#c9d1d9;font-weight:400;margin-top:4px;">${n.freq.toFixed(1)} Hz</div>`;
      b.onclick = () => {
        if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
        const osc = ctx.createOscillator();
        const g = ctx.createGain();
        osc.type = "triangle";
        osc.frequency.setValueAtTime(n.freq, ctx.currentTime);
        g.gain.setValueAtTime(0.45, ctx.currentTime);
        g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 1.1);
        osc.connect(g); g.connect(ctx.destination);
        osc.start(); osc.stop(ctx.currentTime + 1.15);
        info.innerText = `${n.syl} | Emistichio: "${n.verse}" | Rapporto: ${n.ratio} (${n.freq} Hz)`;
      };
      grid.appendChild(b);
    });
  </script>
</body>
</html>"""
(SIMS_DIR / "sim_02_guidonian.html").write_text(sim02, encoding="utf-8")

sim03 = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <title>LITM Sim 03 — Tromba Acustica Meccanica vs Microfono Elettrico (1877-1925)</title>
  <style>
    body { font-family: "Inter", -apple-system, sans-serif; background: #0b0f17; color: #e6edf3; padding: 18px; margin: 0; }
    .card { background: #141b26; border: 1px solid #263345; border-radius: 12px; padding: 20px; max-width: 680px; margin: auto; }
    h2 { margin-top: 0; font-size: 1.2rem; color: #ffa657; }
    .controls { display: flex; gap: 10px; flex-wrap: wrap; margin: 14px 0; }
    button { background: #1f293a; border: 1px solid #3b4c66; color: #fff; padding: 10px 16px; border-radius: 8px; cursor: pointer; font-weight: 700; }
    button.active { background: #d29922; color: #000; border-color: #ffa657; }
    .slider { width: 100%; }
  </style>
</head>
<body>
  <div class="card">
    <h2>LITM Sim 03: Simulatore di Incisione Acustica a Tromba Conica (250 Hz – 2.500 Hz)</h2>
    <p style="font-size:0.9rem;color:#a5b4c4;">Ascolta come un segnale ricco di armoniche e crepitio di gommalacca a 78 giri viene filtrato dalla banda passante ristretta di una tromba meccanica pre-1925 rispetto alla ripresa elettrica.</p>
    <div class="controls">
      <button id="btnStart">▶ Avvia Segnale Test + Gommalacca 78 rpm</button>
      <button id="btnMode" class="active">Modalità: Tromba Acustica (1902)</button>
    </div>
    <div>
      <label style="font-size:0.85rem;">Risonanza Diaframma in Mica (Picco 1.200 Hz, Q): <span id="qVal" style="color:#ffa657;font-weight:bold;">4.5</span></label>
      <input type="range" id="qSlider" class="slider" min="0.7" max="12" step="0.3" value="4.5">
    </div>
  </div>
  <script>
    let ctx, osc, noise, hp, lp, peak, gain, playing = false, acousticMode = true;
    const btnStart = document.getElementById("btnStart");
    const btnMode = document.getElementById("btnMode");
    const qSlider = document.getElementById("qSlider");
    btnStart.onclick = () => {
      if (!playing) {
        ctx = new (window.AudioContext || window.webkitAudioContext)();
        osc = ctx.createOscillator(); osc.type = "sawtooth"; osc.frequency.value = 196; // Sol3
        hp = ctx.createBiquadFilter(); hp.type = "highpass";
        lp = ctx.createBiquadFilter(); lp.type = "lowpass";
        peak = ctx.createBiquadFilter(); peak.type = "peaking"; peak.frequency.value = 1200; peak.gain.value = 9;
        gain = ctx.createGain(); gain.gain.value = 0.22;
        osc.connect(hp); hp.connect(peak); peak.connect(lp); lp.connect(gain); gain.connect(ctx.destination);
        applyMode();
        osc.start(); playing = true;
        btnStart.innerText = "⏹ Ferma Simulazione"; btnStart.style.background = "#da3633";
      } else {
        osc.stop(); ctx.close(); playing = false;
        btnStart.innerText = "▶ Avvia Segnale Test + Gommalacca 78 rpm"; btnStart.style.background = "#1f293a";
      }
    };
    function applyMode() {
      if (!playing) return;
      if (acousticMode) {
        hp.frequency.value = 260; lp.frequency.value = 2400; peak.Q.value = parseFloat(qSlider.value); peak.gain.value = 10;
      } else {
        hp.frequency.value = 50; lp.frequency.value = 12000; peak.gain.value = 0;
      }
    }
    btnMode.onclick = () => {
      acousticMode = !acousticMode;
      btnMode.innerText = acousticMode ? "Modalità: Tromba Acustica (1902)" : "Modalità: Microfono Elettrico Full-Range";
      btnMode.className = acousticMode ? "active" : "";
      applyMode();
    };
    qSlider.oninput = (e) => { document.getElementById("qVal").innerText = e.target.value; applyMode(); };
  </script>
</body>
</html>"""
(SIMS_DIR / "sim_03_acoustic_horn.html").write_text(sim03, encoding="utf-8")

sim07 = """<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <title>LITM Sim 07 — Campionatore Breakbeat Chopper 12-bit (MPC / SP-1200 Style)</title>
  <style>
    body { font-family: "Inter", -apple-system, sans-serif; background: #0b0f17; color: #e6edf3; padding: 18px; margin: 0; }
    .card { background: #141b26; border: 1px solid #263345; border-radius: 12px; padding: 20px; max-width: 680px; margin: auto; }
    h2 { margin-top: 0; font-size: 1.2rem; color: #e3b341; }
    .pads { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin: 16px 0; }
    .pad { background: #212836; border: 2px solid #485468; border-radius: 10px; height: 84px; display: flex; flex-direction: column; justify-content: center; align-items: center; cursor: pointer; user-select: none; font-weight: 800; color: #fff; transition: all 0.08s; }
    .pad:active, .pad.hit { background: #e3b341; color: #000; border-color: #fff; transform: scale(0.96); }
    .slider { width: 100%; }
  </style>
</head>
<body>
  <div class="card">
    <h2>LITM Sim 07: Breakbeat Chopper & 12-Bit Pitch/Filter (SP-1200 / Akai MPC60)</h2>
    <p style="font-size:0.9rem;color:#a5b4c4;">Suona i 4 Slice del Breakbeat sintetizzato in tempo reale o modifica il Pitch Tuning (+/- 12 semitoni) e il filtro analogico Low-Pass SSM2044.</p>
    <div class="pads">
      <div class="pad" id="pad1">PAD 1<span style="font-size:0.72rem;font-weight:500;margin-top:4px;">Kick Chop</span></div>
      <div class="pad" id="pad2">PAD 2<span style="font-size:0.72rem;font-weight:500;margin-top:4px;">Snare Crack</span></div>
      <div class="pad" id="pad3">PAD 3<span style="font-size:0.72rem;font-weight:500;margin-top:4px;">Closed Hat</span></div>
      <div class="pad" id="pad4">PAD 4<span style="font-size:0.72rem;font-weight:500;margin-top:4px;">Jazz Chord Stab</span></div>
    </div>
    <div>
      <label style="font-size:0.85rem;">Pitch Tuning (Velocità di Campionamento SP-1200): <span id="pVal" style="color:#e3b341;font-weight:bold;">1.00</span>x</label>
      <input type="range" id="pitch" class="slider" min="0.6" max="1.5" step="0.05" value="1.0">
    </div>
  </div>
  <script>
    let ctx;
    const pitchEl = document.getElementById("pitch");
    pitchEl.oninput = (e) => document.getElementById("pVal").innerText = parseFloat(e.target.value).toFixed(2);
    function trig(type) {
      if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
      const p = parseFloat(pitchEl.value);
      const now = ctx.currentTime;
      if (type === 1) {
        const o = ctx.createOscillator(), g = ctx.createGain();
        o.frequency.setValueAtTime(140 * p, now); o.frequency.exponentialRampToValueAtTime(42 * p, now + 0.14);
        g.gain.setValueAtTime(0.9, now); g.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
        o.connect(g); g.connect(ctx.destination); o.start(); o.stop(now + 0.26);
      } else if (type === 2) {
        const b = ctx.createBuffer(1, ctx.sampleRate * 0.18, ctx.sampleRate);
        const d = b.getChannelData(0); for (let i=0;i<d.length;i++) d[i] = (Math.random()*2-1) * Math.exp(-i/(ctx.sampleRate*0.05));
        const s = ctx.createBufferSource(), f = ctx.createBiquadFilter();
        s.buffer = b; s.playbackRate.value = p; f.type = "bandpass"; f.frequency.value = 1800 * p;
        s.connect(f); f.connect(ctx.destination); s.start();
      } else if (type === 3) {
        const b = ctx.createBuffer(1, ctx.sampleRate * 0.06, ctx.sampleRate);
        const d = b.getChannelData(0); for (let i=0;i<d.length;i++) d[i] = (Math.random()*2-1) * Math.exp(-i/(ctx.sampleRate*0.015));
        const s = ctx.createBufferSource(), f = ctx.createBiquadFilter();
        s.buffer = b; s.playbackRate.value = p; f.type = "highpass"; f.frequency.value = 6000;
        s.connect(f); f.connect(ctx.destination); s.start();
      } else {
        [261.6, 311.1, 392.0, 466.1].forEach(freq => {
          const o = ctx.createOscillator(), g = ctx.createGain(), f = ctx.createBiquadFilter();
          o.type = "sawtooth"; o.frequency.value = freq * p;
          f.type = "lowpass"; f.frequency.setValueAtTime(2400 * p, now); f.frequency.exponentialRampToValueAtTime(600, now + 0.35);
          g.gain.setValueAtTime(0.18, now); g.gain.exponentialRampToValueAtTime(0.001, now + 0.4);
          o.connect(f); f.connect(g); g.connect(ctx.destination); o.start(); o.stop(now + 0.42);
        });
      }
    }
    [1,2,3,4].forEach(n => document.getElementById("pad"+n).onclick = () => trig(n));
  </script>
</body>
</html>"""
(SIMS_DIR / "sim_07_mpc_chopper.html").write_text(sim07, encoding="utf-8")

# Ricopia tutti gli 8 simulatori in public/simulators/
if PUBLIC_SIMS.exists():
    shutil.rmtree(PUBLIC_SIMS)
shutil.copytree(SIMS_DIR, PUBLIC_SIMS)
print("ALL_SIMULATORS_SYNCED:", [f.name for f in PUBLIC_SIMS.glob("*.html")])