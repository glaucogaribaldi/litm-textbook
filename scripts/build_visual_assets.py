#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generatore di Asset Grafici:
1. 9 Copertine ad altissima risoluzione (1 generale + 8 playlist LITM 01..08) in SVG puro standard 3000x3000px
2. 16 Diagrammi SVG Tecnici Vettoriali Swiss Style (2 per capitolo) conformi alle specifiche didattiche
"""

import os
from pathlib import Path

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
COVERS_DIR = BASE_DIR / "assets" / "covers"
DIAGRAMS_DIR = BASE_DIR / "assets" / "diagrams"

COVERS_DIR.mkdir(parents=True, exist_ok=True)
DIAGRAMS_DIR.mkdir(parents=True, exist_ok=True)

# 1. GENERAZIONE 9 COPERTINE 3000x3000px
COVER_SPECS = [
    ("litm_textbook_master", "LITM", "TECNOLOGIA E CREATIVITÀ", "LABORATORIO DI INNOVAZIONE E TECNOLOGIA MUSICALE", "GIACOMO ZAVATTONI · LIMEC SSML MILANO", "#0D1117", "#58A6FF", "#161B22"),
    ("litm_01_cover", "LITM 01", "LE ORIGINI", "MUSICA, TECNICA E CREATIVITÀ", "18 BRANI SCELTI · ACUSTICA, FORMA E STRUMENTI", "#0A0E14", "#79C0FF", "#1F242C"),
    ("litm_02_cover", "LITM 02", "LA SCRITTURA", "TRADIZIONE ORALE E NOTAZIONE MUSICALE", "18 BRANI SCELTI · CHIRONOMIA, RIGO E STAMPA", "#0D1117", "#D2A8FF", "#1A1528"),
    ("litm_03_cover", "LITM 03", "LA REGISTRAZIONE", "LA NASCITA DELLA REGISTRAZIONE SONORA", "18 BRANI SCELTI · CILINDRO, DISCO E 78 GIRI", "#120D0A", "#FFA657", "#241812"),
    ("litm_04_cover", "LITM 04", "IL NASTRO", "MONTAGGIO E STUDIO DI REGISTRAZIONE", "18 BRANI SCELTI · TAPE LOOPS, MULTITRACCIA E ABBEY ROAD", "#091312", "#56D364", "#122622"),
    ("litm_05_cover", "LITM 05", "IL LABORATORIO", "ASCOLTO, SEGNALE E COSTRUZIONE DEL SUONO", "18 BRANI SCELTI · TRASDUTTORI, SPAZIO E DINAMICA", "#0E131F", "#7EE787", "#131D31"),
    ("litm_06_cover", "LITM 06", "I SINTETIZZATORI", "STRUMENTI ELETTRONICI, SINTESI E MIDI", "18 BRANI SCELTI · MOOG, MODULARI, FM E PROTOCOLLO MIDI", "#150B1B", "#F778BA", "#291336"),
    ("litm_07_cover", "LITM 07", "IL CAMPIONATORE", "CAMPIONAMENTO, REMIX E CULTURA DEL RIUSO", "18 BRANI SCELTI · BREAKBEATS, CHOPPING E MPC", "#1A1409", "#E3B341", "#2D220E"),
    ("litm_08_cover", "LITM 08", "IL DIGITALE", "AUDIO DIGITALE, DAW E HOME STUDIO", "18 BRANI SCELTI · PRO TOOLS, LOGIC, AUTOTUNE E BEDROOM POP", "#08131A", "#388BFD", "#0F2330"),
]

for fname, tag, main_title, subtitle, meta_text, bg_col, accent_col, grid_col in COVER_SPECS:
    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3000 3000" width="3000" height="3000">
  <defs>
    <linearGradient id="grad_{fname}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg_col}" />
      <stop offset="100%" stop-color="{grid_col}" />
    </linearGradient>
    <pattern id="grid_{fname}" width="150" height="150" patternUnits="userSpaceOnUse">
      <path d="M 150 0 L 0 0 0 150" fill="none" stroke="{accent_col}" stroke-width="1.5" stroke-opacity="0.12"/>
    </pattern>
  </defs>

  <!-- Sfondo e Griglia Svizzera Razionalista -->
  <rect width="3000" height="3000" fill="url(#grad_{fname})"/>
  <rect width="3000" height="3000" fill="url(#grid_{fname})"/>

  <!-- Accento Geometrico Minimale -->
  <circle cx="2400" cy="600" r="380" fill="none" stroke="{accent_col}" stroke-width="6" stroke-opacity="0.35"/>
  <circle cx="2400" cy="600" r="220" fill="none" stroke="{accent_col}" stroke-width="3" stroke-dasharray="12 12" stroke-opacity="0.5"/>
  <line x1="200" y1="2300" x2="2800" y2="2300" stroke="{accent_col}" stroke-width="4" stroke-opacity="0.4"/>
  <line x1="200" y1="520" x2="1400" y2="520" stroke="{accent_col}" stroke-width="6"/>

  <!-- Tipografia Rigorosa Stile Tipografico Internazionale (Helvetica / Grotesk) -->
  <text x="220" y="450" font-family="-apple-system, BlinkMacSystemFont, 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="140" font-weight="900" fill="{accent_col}" letter-spacing="12">{tag}</text>
  <text x="220" y="850" font-family="-apple-system, BlinkMacSystemFont, 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="210" font-weight="900" fill="#FFFFFF" letter-spacing="-2">{main_title}</text>
  <text x="220" y="1050" font-family="-apple-system, BlinkMacSystemFont, 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="82" font-weight="600" fill="#C9D1D9" letter-spacing="4">{subtitle}</text>

  <!-- Visual Waveform Abstract Vector -->
  <g transform="translate(220, 1400)" opacity="0.85">
    <rect x="0" y="240" width="28" height="320" rx="14" fill="{accent_col}"/>
    <rect x="60" y="180" width="28" height="440" rx="14" fill="{accent_col}"/>
    <rect x="120" y="290" width="28" height="220" rx="14" fill="{accent_col}"/>
    <rect x="180" y="120" width="28" height="560" rx="14" fill="{accent_col}"/>
    <rect x="240" y="60" width="28" height="680" rx="14" fill="#FFFFFF"/>
    <rect x="300" y="140" width="28" height="520" rx="14" fill="{accent_col}"/>
    <rect x="360" y="220" width="28" height="360" rx="14" fill="{accent_col}"/>
    <rect x="420" y="100" width="28" height="600" rx="14" fill="{accent_col}"/>
    <rect x="480" y="40" width="28" height="720" rx="14" fill="#FFFFFF"/>
    <rect x="540" y="190" width="28" height="420" rx="14" fill="{accent_col}"/>
    <rect x="600" y="260" width="28" height="280" rx="14" fill="{accent_col}"/>
    <rect x="660" y="150" width="28" height="500" rx="14" fill="{accent_col}"/>
    <rect x="720" y="90" width="28" height="620" rx="14" fill="{accent_col}"/>
    <rect x="780" y="210" width="28" height="380" rx="14" fill="{accent_col}"/>
    <rect x="840" y="280" width="28" height="240" rx="14" fill="{accent_col}"/>
    <rect x="900" y="110" width="28" height="580" rx="14" fill="{accent_col}"/>
    <rect x="960" y="50" width="28" height="700" rx="14" fill="#FFFFFF"/>
    <rect x="1020" y="170" width="28" height="460" rx="14" fill="{accent_col}"/>
    <rect x="1080" y="230" width="28" height="340" rx="14" fill="{accent_col}"/>
    <rect x="1140" y="300" width="28" height="200" rx="14" fill="{accent_col}"/>
  </g>

  <!-- Piede Informativo e Metadati -->
  <text x="220" y="2500" font-family="-apple-system, BlinkMacSystemFont, 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="62" font-weight="700" fill="#FFFFFF" letter-spacing="6">{meta_text}</text>
  <text x="220" y="2620" font-family="-apple-system, BlinkMacSystemFont, 'Inter', 'Helvetica Neue', Arial, sans-serif" font-size="44" font-weight="500" fill="#8B949E" letter-spacing="4">CORSO UFFICIALE · ANNO ACCADEMICO 2026/2027 · DISCOTECA DI STATO E CANONE LITM</text>
  <text x="220" y="2740" font-family="Courier, monospace" font-size="38" font-weight="400" fill="{accent_col}" opacity="0.8">SPEC: HIGH-RESOLUTION DIGITAL AUDIO TEXTBOOK EDITION · 3000x3000px</text>
</svg>'''
    (COVERS_DIR / f"{fname}.svg").write_text(svg_content, encoding="utf-8")

print("9 HIGH-RES COVERS GENERATED IN assets/covers/")

# 2. GENERAZIONE 16 DIAGRAMMI SVG TECNICI RESPONSIVE (DARK/LIGHT)
DIAGRAMS = [
    # Cap 01
    ("diag_01_harmonic_series", "Serie Armonica Naturale e Nodi di Vibrazione", '''
      <line x1="100" y1="120" x2="800" y2="120" stroke="#58a6ff" stroke-width="4"/>
      <path d="M 100 200 Q 450 140 800 200 Q 450 260 100 200" fill="none" stroke="#58a6ff" stroke-width="3"/>
      <path d="M 100 280 Q 275 230 450 280 Q 625 330 800 280 Q 625 230 450 280 Q 275 330 100 280" fill="none" stroke="#3fb950" stroke-width="3"/>
      <path d="M 100 360 Q 216 320 333 360 Q 450 400 566 360 Q 683 320 800 360 Q 683 400 566 360 Q 450 320 333 360 Q 216 400 100 360" fill="none" stroke="#d2a8ff" stroke-width="2.5"/>
      <text x="820" y="125" fill="#c9d1d9" font-size="14" font-family="sans-serif">Corda a riposo (L)</text>
      <text x="820" y="205" fill="#58a6ff" font-size="14" font-family="sans-serif">1° Armonico: f₀ (Fondamentale, λ=2L)</text>
      <text x="820" y="285" fill="#3fb950" font-size="14" font-family="sans-serif">2° Armonico: 2f₀ (Ottava, nodo centrale x=L/2)</text>
      <text x="820" y="365" fill="#d2a8ff" font-size="14" font-family="sans-serif">3° Armonico: 3f₀ (Quinta giusta, 2 nodi)</text>
    '''),
    ("diag_01_temperament_tuning", "Confronto Intonazione Naturale vs Temperamento Equabile", '''
      <rect x="120" y="100" width="100" height="260" fill="#21262d" stroke="#30363d"/>
      <rect x="220" y="100" width="100" height="260" fill="#161b22" stroke="#30363d"/>
      <rect x="320" y="100" width="100" height="260" fill="#21262d" stroke="#30363d"/>
      <rect x="420" y="100" width="100" height="260" fill="#161b22" stroke="#30363d"/>
      <rect x="520" y="100" width="100" height="260" fill="#21262d" stroke="#30363d"/>
      <rect x="620" y="100" width="100" height="260" fill="#161b22" stroke="#30363d"/>
      <line x1="120" y1="180" x2="720" y2="180" stroke="#f85149" stroke-width="2" stroke-dasharray="6 6"/>
      <line x1="120" y1="220" x2="720" y2="220" stroke="#58a6ff" stroke-width="2"/>
      <text x="140" y="70" fill="#f85149" font-size="14" font-family="sans-serif">Comma Pitagorico: (3/2)¹² / 2⁷ ≈ 1.01364 (≈ 23.46 cent)</text>
      <text x="140" y="390" fill="#58a6ff" font-size="14" font-family="sans-serif">Rapporto Temperamento Equabile: r = 2^(1/12) ≈ 1.059463 (100 cent esatti per semitono)</text>
    '''),
    # Cap 02
    ("diag_02_guidonian_hand", "Mappa Topologica della Mano Guidoniana ed Esacordi", '''
      <path d="M 300 420 C 260 380 200 300 240 220 C 260 180 300 200 320 250 C 330 150 380 140 400 220 C 420 120 480 120 490 220 C 510 150 560 160 560 250 C 560 350 500 450 420 480 Z" fill="#161b22" stroke="#d2a8ff" stroke-width="4"/>
      <circle cx="280" cy="240" r="14" fill="#58a6ff"/><text x="245" y="245" fill="#ffffff" font-size="12">Γ-ut</text>
      <circle cx="340" cy="180" r="14" fill="#3fb950"/><text x="325" y="185" fill="#ffffff" font-size="12">A-re</text>
      <circle cx="410" cy="150" r="14" fill="#d2a8ff"/><text x="395" y="155" fill="#ffffff" font-size="12">B-mi</text>
      <circle cx="485" cy="150" r="14" fill="#f0883e"/><text x="470" y="155" fill="#ffffff" font-size="12">C-fa</text>
      <circle cx="550" cy="180" r="14" fill="#f85149"/><text x="535" y="185" fill="#ffffff" font-size="12">D-sol</text>
      <text x="180" y="70" fill="#d2a8ff" font-size="18" font-weight="bold" font-family="sans-serif">Sistema Esacordale: Durum (G), Naturale (C), Molle (F con B rotundo)</text>
    '''),
    ("diag_02_petrucci_movable_type", "Tecnica a Tripla Impressione di Ottaviano Petrucci (1501)", '''
      <rect x="80" y="120" width="220" height="260" fill="#161b22" stroke="#58a6ff" stroke-width="2"/>
      <text x="110" y="155" fill="#58a6ff" font-size="14" font-weight="bold">1. Primo Passaggio</text>
      <line x1="100" y1="200" x2="280" y2="200" stroke="#58a6ff" stroke-width="2"/>
      <line x1="100" y1="220" x2="280" y2="220" stroke="#58a6ff" stroke-width="2"/>
      <line x1="100" y1="240" x2="280" y2="240" stroke="#58a6ff" stroke-width="2"/>
      <line x1="100" y1="260" x2="280" y2="260" stroke="#58a6ff" stroke-width="2"/>
      <line x1="100" y1="280" x2="280" y2="280" stroke="#58a6ff" stroke-width="2"/>
      <text x="110" y="330" fill="#8b949e" font-size="12">Stampa del rigo musicale</text>

      <rect x="340" y="120" width="220" height="260" fill="#161b22" stroke="#3fb950" stroke-width="2"/>
      <text x="365" y="155" fill="#3fb950" font-size="14" font-weight="bold">2. Secondo Passaggio</text>
      <circle cx="390" cy="220" r="6" fill="#3fb950"/>
      <circle cx="430" cy="240" r="6" fill="#3fb950"/>
      <circle cx="470" cy="200" r="6" fill="#3fb950"/>
      <circle cx="510" cy="260" r="6" fill="#3fb950"/>
      <text x="365" y="330" fill="#8b949e" font-size="12">Note a caratteri mobili</text>

      <rect x="600" y="120" width="220" height="260" fill="#161b22" stroke="#d2a8ff" stroke-width="2"/>
      <text x="625" y="155" fill="#d2a8ff" font-size="14" font-weight="bold">3. Terzo Passaggio</text>
      <text x="630" y="235" fill="#d2a8ff" font-size="16" font-style="italic">Ky - ri - e</text>
      <text x="630" y="275" fill="#d2a8ff" font-size="14">e - le - i - son</text>
      <text x="625" y="330" fill="#8b949e" font-size="12">Testo verbale e capilettera</text>
    '''),
    # Cap 03
    ("diag_03_hill_and_dale_vs_lateral", "Incisione Verticale (Hill-and-Dale) vs Incisione Laterale (Berliner)", '''
      <rect x="80" y="100" width="380" height="300" fill="#161b22" stroke="#ff7b72" stroke-width="2"/>
      <text x="100" y="135" fill="#ff7b72" font-size="16" font-weight="bold">Cilindro Edison: Verticale (Hill-and-Dale)</text>
      <path d="M 120 250 C 160 210 200 310 240 250 C 280 200 320 280 360 250" fill="none" stroke="#ff7b72" stroke-width="6"/>
      <text x="100" y="340" fill="#c9d1d9" font-size="12">Modulazione in profondità: usura rapida solco</text>

      <rect x="500" y="100" width="380" height="300" fill="#161b22" stroke="#79c0ff" stroke-width="2"/>
      <text x="520" y="135" fill="#79c0ff" font-size="16" font-weight="bold">Disco Berliner: Laterale (Ampiezza Costante)</text>
      <path d="M 540 250 Q 580 210 620 250 T 700 250 T 780 250 T 840 250" fill="none" stroke="#79c0ff" stroke-width="6"/>
      <text x="520" y="340" fill="#c9d1d9" font-size="12">Profondità costante: duplicazione a matrice metallica</text>
    '''),
    ("diag_03_acoustic_horn_response", "Curva di Risposta in Frequenza della Registrazione Acustica Meccanica", '''
      <line x1="120" y1="360" x2="820" y2="360" stroke="#8b949e" stroke-width="2"/>
      <line x1="120" y1="120" x2="120" y2="360" stroke="#8b949e" stroke-width="2"/>
      <path d="M 120 360 Q 250 350 320 220 Q 420 150 520 200 Q 600 260 650 355 L 820 360" fill="none" stroke="#ffa657" stroke-width="4"/>
      <text x="300" y="390" fill="#8b949e" font-size="12">250 Hz</text>
      <text x="500" y="390" fill="#8b949e" font-size="12">1 kHz</text>
      <text x="630" y="390" fill="#8b949e" font-size="12">2.5 kHz (Taglio Netto)</text>
      <text x="140" y="140" fill="#ffa657" font-size="14" font-weight="bold">Banda Passante Meccanica: 250 Hz - 2.500 Hz (Mancanza totale di bassi e sub-armonici)</text>
    '''),
    # Cap 04
    ("diag_04_tape_head_transport", "Meccanismo di Trasporto del Nastro e Disposizione delle Tre Testine", '''
      <rect x="80" y="120" width="800" height="280" fill="#161b22" stroke="#30363d" rx="10"/>
      <!-- Bobina Supply e Takeup -->
      <circle cx="180" cy="220" r="70" fill="#21262d" stroke="#58a6ff" stroke-width="3"/>
      <circle cx="780" cy="220" r="70" fill="#21262d" stroke="#58a6ff" stroke-width="3"/>
      <!-- Tre Testine -->
      <rect x="350" y="240" width="45" height="60" fill="#ff7b72" rx="4"/>
      <rect x="440" y="240" width="45" height="60" fill="#3fb950" rx="4"/>
      <rect x="530" y="240" width="45" height="60" fill="#d2a8ff" rx="4"/>
      <!-- Capstan e Pinch Roller -->
      <circle cx="630" cy="250" r="10" fill="#c9d1d9"/>
      <circle cx="630" cy="285" r="22" fill="#8b949e"/>
      <!-- Percorso nastro -->
      <path d="M 180 150 L 320 260 L 630 260 L 780 150" fill="none" stroke="#f0883e" stroke-width="5"/>
      <text x="330" y="330" fill="#ff7b72" font-size="12" font-weight="bold">1. Cancellazione</text>
      <text x="430" y="330" fill="#3fb950" font-size="12" font-weight="bold">2. Registrazione</text>
      <text x="525" y="330" fill="#d2a8ff" font-size="12" font-weight="bold">3. Riproduzione</text>
      <text x="610" y="330" fill="#c9d1d9" font-size="12">Capstan / Rullo</text>
    '''),
    ("diag_04_sel_sync_overdub", "Architettura Sel-Sync di Les Paul per Sovraincisioni Senza Latenza", '''
      <rect x="100" y="100" width="760" height="300" fill="#161b22" stroke="#56d364" stroke-width="2" rx="8"/>
      <text x="130" y="140" fill="#56d364" font-size="16" font-weight="bold">Sincronizzazione Sel-Sync (Selective Synchronization Patent US 3,029,307)</text>
      <!-- Testina Rec e Riproduzione -->
      <rect x="220" y="180" width="120" height="90" fill="#21262d" stroke="#3fb950" stroke-width="2"/>
      <text x="235" y="225" fill="#3fb950" font-size="13">Traccia 1 (Rec Head</text>
      <text x="235" y="245" fill="#3fb950" font-size="13">commutata in Play)</text>

      <path d="M 340 225 L 480 225" fill="none" stroke="#3fb950" stroke-width="3" marker-end="url(#arrow)"/>
      <circle cx="520" cy="225" r="30" fill="#1f6feb"/>
      <text x="502" y="230" fill="#ffffff" font-size="12">Cuffie</text>

      <rect x="620" y="180" width="120" height="90" fill="#21262d" stroke="#f85149" stroke-width="2"/>
      <text x="635" y="225" fill="#f85149" font-size="13">Traccia 2 (Nuovo</text>
      <text x="635" y="245" fill="#f85149" font-size="13">Overdub in Rec)</text>
      <text x="140" y="340" fill="#c9d1d9" font-size="13">Zero ritardo temporale (d=0) perché la riproduzione avviene dalla stessa testina fisica di registrazione.</text>
    '''),
    # Cap 05
    ("diag_05_microphone_polar_patterns", "Diagrammi Polari dei Microfoni: Cardioide, Figura di 8 e Omnidirezionale", '''
      <!-- Omni -->
      <circle cx="220" cy="240" r="80" fill="none" stroke="#58a6ff" stroke-width="3"/>
      <circle cx="220" cy="240" r="4" fill="#ffffff"/>
      <text x="165" y="360" fill="#58a6ff" font-size="14" font-weight="bold">Omnidirezionale</text>
      <text x="160" y="380" fill="#8b949e" font-size="12">Sensore di sola pressione</text>

      <!-- Cardioide -->
      <path d="M 470 240 C 470 170 540 160 540 240 C 540 310 470 290 470 240 Z" fill="none" stroke="#3fb950" stroke-width="3" transform="rotate(-90 470 240) translate(-30, 0)"/>
      <circle cx="470" cy="240" r="4" fill="#ffffff"/>
      <text x="435" y="360" fill="#3fb950" font-size="14" font-weight="bold">Cardioide</text>
      <text x="410" y="380" fill="#8b949e" font-size="12">Pressione + Gradiente (Nullo a 180°)</text>

      <!-- Figura 8 -->
      <circle cx="720" cy="190" r="50" fill="none" stroke="#d2a8ff" stroke-width="3"/>
      <circle cx="720" cy="290" r="50" fill="none" stroke="#d2a8ff" stroke-width="3"/>
      <circle cx="720" cy="240" r="4" fill="#ffffff"/>
      <text x="680" y="360" fill="#d2a8ff" font-size="14" font-weight="bold">Figura di 8 (Bidirezionale)</text>
      <text x="660" y="380" fill="#8b949e" font-size="12">Puro gradiente di pressione (Nullo a 90°/270°)</text>
    '''),
    ("diag_05_compressor_transfer_curve", "Curva di Risposta Dinamica del Compressore Audio (Soglia e Ratio)", '''
      <line x1="150" y1="360" x2="750" y2="360" stroke="#8b949e" stroke-width="2"/>
      <line x1="150" y1="120" x2="150" y2="360" stroke="#8b949e" stroke-width="2"/>
      <!-- Linea 1:1 -->
      <line x1="150" y1="360" x2="600" y2="120" stroke="#8b949e" stroke-width="1.5" stroke-dasharray="4 4"/>
      <!-- Curva compressa -->
      <line x1="150" y1="360" x2="420" y2="216" stroke="#7ee787" stroke-width="4"/>
      <line x1="420" y1="216" x2="750" y2="160" stroke="#7ee787" stroke-width="4"/>
      <circle cx="420" cy="216" r="6" fill="#f85149"/>
      <text x="410" y="200" fill="#f85149" font-size="13" font-weight="bold">Threshold (Soglia: -20 dBFS)</text>
      <text x="550" y="150" fill="#7ee787" font-size="14" font-weight="bold">Ratio 4:1 (Slope compresso)</text>
      <text x="620" y="230" fill="#8b949e" font-size="12">Linear 1:1 (Nessuna riduzione)</text>
      <text x="400" y="390" fill="#c9d1d9" font-size="13">Livello Ingresso (dB) -> Output = T + (Input - T)/Ratio</text>
    '''),
    # Cap 06
    ("diag_06_subtractive_synthesis_flow", "Architettura della Sintesi Sottrattiva: VCO -> VCF -> VCA con Generatori ADSR", '''
      <rect x="80" y="160" width="140" height="90" fill="#161b22" stroke="#58a6ff" stroke-width="2" rx="6"/>
      <text x="130" y="195" fill="#58a6ff" font-size="14" font-weight="bold">VCO</text>
      <text x="95" y="225" fill="#8b949e" font-size="11">Saw / Square / Pulse</text>

      <line x1="220" y1="205" x2="300" y2="205" stroke="#c9d1d9" stroke-width="3"/>

      <rect x="300" y="160" width="150" height="90" fill="#161b22" stroke="#f778ba" stroke-width="2" rx="6"/>
      <text x="350" y="195" fill="#f778ba" font-size="14" font-weight="bold">VCF</text>
      <text x="315" y="225" fill="#8b949e" font-size="11">Ladder 24dB/oct Low-Pass</text>

      <line x1="450" y1="205" x2="530" y2="205" stroke="#c9d1d9" stroke-width="3"/>

      <rect x="530" y="160" width="140" height="90" fill="#161b22" stroke="#3fb950" stroke-width="2" rx="6"/>
      <text x="580" y="195" fill="#3fb950" font-size="14" font-weight="bold">VCA</text>
      <text x="545" y="225" fill="#8b949e" font-size="11">Controllo Ampiezza</text>

      <!-- ADSR Modulators -->
      <rect x="300" y="300" width="150" height="70" fill="#21262d" stroke="#f778ba" rx="4"/>
      <text x="330" y="340" fill="#f778ba" font-size="12">EG 1 (Filtro ADSR)</text>
      <line x1="375" y1="300" x2="375" y2="250" stroke="#f778ba" stroke-width="2" stroke-dasharray="4 4"/>

      <rect x="530" y="300" width="140" height="70" fill="#21262d" stroke="#3fb950" rx="4"/>
      <text x="550" y="340" fill="#3fb950" font-size="12">EG 2 (Ampiezza ADSR)</text>
      <line x1="600" y1="300" x2="600" y2="250" stroke="#3fb950" stroke-width="2" stroke-dasharray="4 4"/>
    '''),
    ("diag_06_fm_synthesis_operator", "Architettura Sintesi FM Yamaha DX7: Modulante -> Portante (Algoritmo 1)", '''
      <circle cx="300" cy="180" r="45" fill="#161b22" stroke="#58a6ff" stroke-width="3"/>
      <text x="275" y="185" fill="#58a6ff" font-size="14" font-weight="bold">Op 2 (Mod)</text>

      <line x1="300" y1="225" x2="300" y2="300" stroke="#f85149" stroke-width="4"/>

      <circle cx="300" cy="345" r="45" fill="#161b22" stroke="#3fb950" stroke-width="3"/>
      <text x="275" y="350" fill="#3fb950" font-size="14" font-weight="bold">Op 1 (Car)</text>

      <line x1="345" y1="345" x2="520" y2="345" stroke="#c9d1d9" stroke-width="3"/>
      <text x="540" y="350" fill="#c9d1d9" font-size="14">Uscita Audio: y(t) = A · sin(2π f_c t + I · sin(2π f_m t))</text>
    '''),
    # Cap 07
    ("diag_07_sp1200_chopping_grid", "Campionamento a 12-bit e Chopping su Pad MPC/SP-1200", '''
      <rect x="100" y="100" width="760" height="120" fill="#161b22" stroke="#e3b341" stroke-width="2"/>
      <path d="M 120 160 Q 180 110 240 160 T 360 160 T 480 160 T 600 160 T 720 160 T 840 160" fill="none" stroke="#e3b341" stroke-width="3"/>
      <!-- Punti di Chop -->
      <line x1="280" y1="100" x2="280" y2="220" stroke="#f85149" stroke-width="2"/>
      <line x1="440" y1="100" x2="440" y2="220" stroke="#f85149" stroke-width="2"/>
      <line x1="620" y1="100" x2="620" y2="220" stroke="#f85149" stroke-width="2"/>
      <text x="180" y="245" fill="#58a6ff" font-size="12">Pad 1 (Kick/Horn)</text>
      <text x="330" y="245" fill="#58a6ff" font-size="12">Pad 2 (Snare/Stab)</text>
      <text x="500" y="245" fill="#58a6ff" font-size="12">Pad 3 (Vocal Chop)</text>
      <text x="700" y="245" fill="#58a6ff" font-size="12">Pad 4 (Open Hi-Hat)</text>
    '''),
    ("diag_07_time_stretch_granular", "Time Stretching Granulare: Variazione Temporale Senza Alterazione Pitch", '''
      <rect x="100" y="120" width="340" height="160" fill="#161b22" stroke="#8b949e"/>
      <text x="120" y="150" fill="#c9d1d9" font-size="13">Riproduzione Tradizionale a Nastro (Varispeed):</text>
      <text x="120" y="180" fill="#f85149" font-size="12">Se velocità ↑ -> Durata ↓ e Frequenza (Pitch) ↑</text>
      <text x="120" y="210" fill="#f85149" font-size="12">Effetto Chipmunk / rallentamento spettrale</text>

      <rect x="500" y="120" width="360" height="160" fill="#161b22" stroke="#3fb950"/>
      <text x="520" y="150" fill="#3fb950" font-size="13">Time Stretching Granulare Digitale (SOLA/WSOLA):</text>
      <text x="520" y="180" fill="#7ee787" font-size="12">Finestre di campioni sovrapposte (grains 20-50ms)</text>
      <text x="520" y="210" fill="#7ee787" font-size="12">Crossfade di fase: BPM varia, tonalità invariata</text>
    '''),
    # Cap 08
    ("diag_08_nyquist_shannon_sampling", "Teorema di Nyquist-Shannon: Frequenza di Campionamento e Filtro Anti-Aliasing", '''
      <line x1="120" y1="320" x2="800" y2="320" stroke="#8b949e" stroke-width="2"/>
      <line x1="120" y1="120" x2="120" y2="320" stroke="#8b949e" stroke-width="2"/>
      <path d="M 120 180 Q 300 180 380 315 L 800 320" fill="none" stroke="#388bfd" stroke-width="4"/>
      <line x1="400" y1="120" x2="400" y2="320" stroke="#f85149" stroke-width="2" stroke-dasharray="6 6"/>
      <text x="360" y="140" fill="#f85149" font-size="13" font-weight="bold">f_Nyquist = f_s / 2 (es. 22.05 kHz per CD)</text>
      <text x="140" y="160" fill="#388bfd" font-size="13">Banda Passante Udibile (20 Hz - 20 kHz)</text>
      <text x="440" y="220" fill="#f85149" font-size="12">Zona di Aliasing (Spettro speculare se f > f_s/2)</text>
    '''),
    ("diag_08_autotune_phase_vocoder", "Architettura Algoritmica dell'Auto-Tune: Autocorrelazione e Retune Speed", '''
      <rect x="80" y="160" width="160" height="90" fill="#161b22" stroke="#58a6ff" rx="6"/>
      <text x="100" y="195" fill="#58a6ff" font-size="13" font-weight="bold">Pitch Tracking</text>
      <text x="95" y="225" fill="#8b949e" font-size="11">Autocorrelazione r(k)</text>

      <line x1="240" y1="205" x2="330" y2="205" stroke="#c9d1d9" stroke-width="3"/>

      <rect x="330" y="160" width="180" height="90" fill="#161b22" stroke="#f778ba" rx="6"/>
      <text x="350" y="195" fill="#f778ba" font-size="13" font-weight="bold">Quantizzazione</text>
      <text x="345" y="225" fill="#8b949e" font-size="11">Scala impostata / Griglia</text>

      <line x1="510" y1="205" x2="600" y2="205" stroke="#c9d1d9" stroke-width="3"/>

      <rect x="600" y="160" width="180" height="90" fill="#161b22" stroke="#3fb950" rx="6"/>
      <text x="615" y="195" fill="#3fb950" font-size="13" font-weight="bold">Pitch Shift Engine</text>
      <text x="615" y="225" fill="#8b949e" font-size="11">Velocità di correzione (ms)</text>
      <text x="220" y="320" fill="#f0883e" font-size="13" font-weight="bold">Retune Speed = 0 ms -> Transizione discontinua a gradino (Cher / T-Pain Effect)</text>
    ''')
]

for diag_id, title, inner_svg in DIAGRAMS:
    svg_wrap = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 480" width="100%" height="auto" class="litm-diagram" role="img" aria-label="{title}">
  <style>
    .litm-diagram {{ background-color: #0d1117; border-radius: 8px; border: 1px solid #30363d; font-family: -apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', sans-serif; }}
    @media (prefers-color-scheme: light) {{
      .litm-diagram {{ background-color: #ffffff; border: 1px solid #d0d7de; }}
      text {{ fill: #24292f !important; }}
      rect[fill="#161b22"] {{ fill: #f6f8fa !important; stroke: #d0d7de !important; }}
      rect[fill="#21262d"] {{ fill: #eaeef2 !important; stroke: #d0d7de !important; }}
    }}
  </style>
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#c9d1d9" />
    </marker>
  </defs>
  <!-- Titolo Diagramma -->
  <text x="40" y="50" font-size="18" font-weight="bold" fill="#ffffff">{title}</text>
  <line x1="40" y1="70" x2="920" y2="70" stroke="#30363d" stroke-width="1.5"/>
  {inner_svg}
</svg>'''
    (DIAGRAMS_DIR / f"{diag_id}.svg").write_text(svg_wrap, encoding="utf-8")

print(f"16 TECHNICAL SWISS-STYLE DIAGRAMS GENERATED IN assets/diagrams/")
