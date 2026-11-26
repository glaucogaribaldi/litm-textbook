from pathlib import Path

DOCS_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")

sims_mdx = """---
title: "Simulatori Interattivi Web Audio API (8 Laboratori)"
description: "Esperimenti acustici, elettroacustici e digitali eseguibili in tempo reale nel browser per ciascuno degli 8 moduli del corso"
---

<div class="litm-callout litm-callout-tip">
  <strong>Laboratorio Elettroacustico Virtuale (8 Simulatori Client-Side):</strong> Ogni capitolo del corso dispone di un proprio banco di prova interattivo basato sul grafo DSP nativo Web Audio API (<code>AudioContext</code>, oscillatori, biquad filters, linee di ritardo e sintesi granulare/FM).
</div>

## 1. Modulo 01 — Battimenti Acustici & Serie Armonica Naturale
<iframe src="/audiocorso/simulators/sim_01_beats.html" class="litm-sim-iframe" title="Simulatore 01 Battimenti"></iframe>

## 2. Modulo 02 — Mano Guidoniana & Intonazione dell'Esacordo Naturale (Ut–La)
<iframe src="/audiocorso/simulators/sim_02_guidonian.html" class="litm-sim-iframe" title="Simulatore 02 Mano Guidoniana"></iframe>

## 3. Modulo 03 — Filtro Passa-Banda della Tromba Acustica Meccanica (250–2.500 Hz) vs Microfono Elettrico
<iframe src="/audiocorso/simulators/sim_03_acoustic_horn.html" class="litm-sim-iframe" title="Simulatore 03 Tromba Acustica"></iframe>

## 4. Modulo 04 — Nastro Magnetico, Saturazione & Slapback Tape Echo (Sun Studio / Ampex 350)
<iframe src="/audiocorso/simulators/sim_04_tape_echo.html" class="litm-sim-iframe" title="Simulatore 04 Nastro Magnetico"></iframe>

## 5. Modulo 05 — Spazializzazione Stereofonica: Pan-Pot (ILD) vs Ritardo Interaurale (ITD)
<iframe src="/audiocorso/simulators/sim_05_stereo_pan.html" class="litm-sim-iframe" title="Simulatore 05 Stereo Pan"></iframe>

## 6. Modulo 06 — Sintetizzatore Sottrattivo Minimoog-Style (VCO Sawtooth → VCF Ladder 24 dB/oct)
<iframe src="/audiocorso/simulators/sim_06_moog_synth.html" class="litm-sim-iframe" title="Simulatore 06 Minimoog"></iframe>

## 7. Modulo 07 — Campionatore Breakbeat Chopper 12-Bit (E-mu SP-1200 / Akai MPC60)
<iframe src="/audiocorso/simulators/sim_07_mpc_chopper.html" class="litm-sim-iframe" title="Simulatore 07 Breakbeat Chopper"></iframe>

## 8. Modulo 08 — Quantizzazione Bit Depth, Gamma Dinamica (SNR) & Teorema di Nyquist
<iframe src="/audiocorso/simulators/sim_08_bit_depth.html" class="litm-sim-iframe" title="Simulatore 08 Bit Depth"></iframe>
"""

(DOCS_DIR / "simulatori.mdx").write_text(sims_mdx, encoding="utf-8")
print("SIMULATORI.MDX AGGIORNATO CON TUTTI GLI 8 SIMULATORI EMBEDDED!")