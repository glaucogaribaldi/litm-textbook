import re
import shutil
from pathlib import Path

BASE = Path("/home/pianodivino/.openclaw/workspace/LITM-TEXTBOOK")
WEB_BOOK = BASE / "web_book"
DOCS = WEB_BOOK / "src" / "content" / "docs"
CAPITOLI = DOCS / "capitoli"
CHAPTERS_ROOT = BASE / "chapters"

READ_TIMES = {
    "01": "16 min",
    "02": "15 min",
    "03": "17 min",
    "04": "18 min",
    "05": "16 min",
    "06": "17 min",
    "07": "18 min",
    "08": "18 min",
}

def md_inline_to_html(text: str) -> str:
    # Convert basic inline markdown (**bold**, *italic*, `code`) cleanly to HTML for inside custom HTML cards
    s = text.strip()
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s

def upgrade_header(body: str, mod_num: str) -> str:
    # Upgrade .litm-chapter-banner to open Stitch editorial header with 3 metadata chips
    m = re.search(
        r'<div class="litm-chapter-banner">[\s\S]*?<span class="litm-chapter-eyebrow">([^<]+)</span><h1 class="litm-chapter-main-title">([^<]+)</h1><p class="litm-chapter-lead">([^<]+)</p></div></div>',
        body
    )
    if not m:
        return body
    eyebrow, title, lead = m.group(1), m.group(2), m.group(3)
    rt = READ_TIMES.get(mod_num, "16 min")
    new_header = (
        '<div class="litm-chapter-banner litm-stitch-hero">'
        f'<div class="litm-chapter-eyebrow">{eyebrow}</div>'
        f'<h1 class="litm-chapter-main-title">{title}</h1>'
        f'<p class="litm-chapter-lead">{lead}</p>'
        '<div class="litm-hero-chips">'
        f'<span class="litm-meta-chip"><span class="material-symbols-outlined is-primary">schedule</span> Tempo di lettura: {rt}</span>'
        '<span class="litm-meta-chip"><span class="material-symbols-outlined is-secondary">tune</span> 1 Laboratorio DSP Interattivo</span>'
        '<span class="litm-meta-chip"><span class="material-symbols-outlined is-tertiary">headphones</span> 3 Analisi d\'ascolto</span>'
        '<span class="litm-meta-chip"><span class="material-symbols-outlined is-spotify">queue_music</span> Playlist Spotify · 18 brani</span>'
        '</div>'
        '</div>'
    )
    return body[:m.start()] + new_header + body[m.end():]

def upgrade_section_kickers(body: str) -> str:
    # Add clean Stitch section eyebrow above each H2 (## 1. .. ## 8.) without breaking markdown heading anchors
    sec_labels = {
        "1": "SEZIONE 01 · IL PROBLEMA CREATIVO",
        "2": "SEZIONE 02 · LA STORIA E I PROTAGONISTI",
        "3": "SEZIONE 03 · PRINCIPI E STRUMENTI",
        "4": "SEZIONE 04 · CASI STUDIO: DALLA TECNICA ALLO STILE",
        "5": "SEZIONE 05 · GUIDA ALL'ASCOLTO",
        "6": "SEZIONE 06 · LA PLAYLIST DEL CAPITOLO",
        "7": "SEZIONE 07 · LABORATORIO INTERATTIVO",
        "8": "SEZIONE 08 · SINTESI E GLOSSARIO",
    }
    def repl(m):
        num = m.group(1)
        full_h2 = m.group(0)
        kicker = sec_labels.get(num, f"SEZIONE 0{num}")
        return f'<div class="litm-sec-kicker">{kicker}</div>\n\n{full_h2}'

    # Remove old kickers if re-running
    body = re.sub(r'<div class="litm-sec-kicker">[^<]+</div>\s*', '', body)
    return re.sub(r'^## ([1-8])\. .+$', repl, body, flags=re.M)

def upgrade_figures(body: str) -> str:
    # Add Stitch photo_library icon to <figcaption> if not already present
    def repl(m):
        cap = m.group(1)
        if "photo_library" in cap:
            return m.group(0)
        return f'<figcaption><span class="material-symbols-outlined litm-cap-icon">photo_library</span><span>{cap}</span></figcaption>'
    return re.sub(r'<figcaption>(.*?)</figcaption>', repl, body)

def upgrade_diagrams(body: str, mod_num: str) -> str:
    # Wrap raw diagram divs into Stitch .litm-diagram-card with top bar + SVG 1040x480 badge
    counter = [0]
    def repl(m):
        counter[0] += 1
        src = m.group(1)
        alt = m.group(2)
        return (
            f'<div class="litm-diagram-card">'
            f'<div class="litm-diagram-head">'
            f'<span class="litm-diagram-title">Diagramma {int(mod_num)}.{counter[0]} — {alt}</span>'
            f'<span class="litm-diagram-badge">SVG 1040×480</span>'
            f'</div>'
            f'<div class="litm-diagram-viewport">'
            f'<img src="{src}" alt="{alt}" loading="lazy" />'
            f'</div>'
            f'</div>'
        )
    # Only replace raw style-wrapped diagram blocks
    pat = r'<div style="[^"]*"><img src="(/audiocorso/assets/diagrams/[^"]+)" alt="([^"]+)"[^>]*/?></div>'
    return re.sub(pat, repl, body)

def upgrade_hardware_grid(body: str) -> str:
    # Group the 3 consecutive .litm-tech-spec cards in Section 3 into a Stitch 3-column hardware grid
    if 'class="litm-hardware-grid"' in body:
        return body
    spec_pat = r'<div class="litm-tech-spec"><h4>([^<]+)</h4><p>(.*?)</p></div>'
    matches = list(re.finditer(spec_pat, body))
    if len(matches) != 3:
        return body
    start_pos = matches[0].start()
    end_pos = matches[-1].end()
    accents = ["is-gold", "is-cyan", "is-blue"]
    cards_html = []
    for idx, m in enumerate(matches):
        h4 = m.group(1).strip()
        p_inner = m.group(2).strip()
        # Extract year/tag inside parentheses if present
        ym = re.search(r'\(([^)]+)\)', h4)
        badge_txt = ym.group(1).upper() if ym else f"SCHEDA 0{idx+1}"
        clean_h4 = re.sub(r'\s*\([^)]+\)\s*$', '', h4).strip()
        cards_html.append(
            f'<article class="litm-hw-card {accents[idx]}">'
            f'<span class="litm-hw-badge {accents[idx]}">{badge_txt}</span>'
            f'<h4>{clean_h4}</h4>'
            f'<p>{p_inner}</p>'
            f'</article>'
        )
    grid_html = '<div class="litm-hardware-grid">' + "".join(cards_html) + '</div>'
    return body[:start_pos] + grid_html + body[end_pos:]

def upgrade_listening_section(body: str) -> str:
    # Convert Section 5 (between ## 5. Guida all'Ascolto and ## 6.) into 3 sleek Stitch Listening Cards with tabular timestamp chips
    sec5_start = body.find("## 5. Guida all'Ascolto")
    sec6_kicker = body.find('<div class="litm-sec-kicker">SEZIONE 06')
    if sec5_start == -1 or sec6_kicker == -1:
        return body
    sec5_block = body[sec5_start:sec6_kicker]
    if 'class="litm-listening-list"' in sec5_block:
        return body

    # Split by ### headings inside Section 5
    parts = re.split(r'\n### ', sec5_block)
    if len(parts) < 4:
        return body
    header_part = parts[0]
    track_blocks = parts[1:]
    badge_colors = ["is-gold", "is-cyan", "is-blue"]
    rendered_cards = []
    for t_idx, tb in enumerate(track_blocks):
        lines = [l.strip() for l in tb.strip().splitlines() if l.strip()]
        if not lines:
            continue
        track_title = md_inline_to_html(lines[0])
        intro_paras = []
        cue_rows = []
        for ln in lines[1:]:
            if ln.startswith("- "):
                item_txt = ln[2:].strip()
                # Match patterns like: **0:00 – 0:15 (Label):** desc  OR  **0:00 - Label:** desc  OR  `0:00`: desc
                m1 = re.match(r'^(?:\*\*|`)(\d+:\d+(?:\s*[–-]\s*\d+:\d+)?)(?:\*\*|`)(.*)$', item_txt)
                if m1:
                    ts = m1.group(1).strip()
                    rest = m1.group(2).lstrip(" :–-").strip()
                    cue_rows.append((ts, md_inline_to_html(rest)))
                else:
                    m2 = re.match(r'^\*\*(\d+:\d+(?:\s*[–-]\s*\d+:\d+)?)\s*[–-]\s*([^*]+)\*\*:?\s*(.*)$', item_txt)
                    if m2:
                        ts = m2.group(1).strip()
                        lbl = m2.group(2).strip().rstrip(":")
                        desc = m2.group(3).strip()
                        cue_rows.append((ts, f"<strong>{md_inline_to_html(lbl)}:</strong> {md_inline_to_html(desc)}"))
                    else:
                        m3 = re.match(r'^\*\*(\d+:\d+(?:\s*[–-]\s*\d+:\d+)?)\s*(\([^)]+\)):?\*\*\s*(.*)$', item_txt)
                        if m3:
                            ts = m3.group(1).strip()
                            lbl = m3.group(2).strip("()")
                            desc = m3.group(3).strip()
                            cue_rows.append((ts, f"<strong>{md_inline_to_html(lbl)}:</strong> {md_inline_to_html(desc)}"))
                        else:
                            cue_rows.append(("CUE", md_inline_to_html(item_txt)))
            else:
                intro_paras.append(md_inline_to_html(ln))

        col_cls = badge_colors[t_idx % 3]
        intro_html = "".join(f'<p class="litm-listen-intro">{p}</p>' for p in intro_paras)
        cues_html = "".join(
            f'<div class="litm-cue-row">'
            f'<span class="litm-cue-time {col_cls} tabular-nums">{ts}</span>'
            f'<span class="litm-cue-desc">{desc}</span>'
            f'</div>'
            for ts, desc in cue_rows
        )
        rendered_cards.append(
            f'<article class="litm-listen-card">'
            f'<div class="litm-listen-head">'
            f'<span class="material-symbols-outlined litm-listen-icon {col_cls}">headphones</span>'
            f'<h3>{track_title}</h3>'
            f'</div>'
            f'{intro_html}'
            f'<div class="litm-cue-list">{cues_html}</div>'
            f'</article>'
        )

    new_sec5 = header_part + '\n\n<div class="litm-listening-list">' + "".join(rendered_cards) + '</div>\n\n'
    return body[:sec5_start] + new_sec5 + body[sec6_kicker:]

def upgrade_dsp_steps(body: str) -> str:
    # Convert the 3 experimentation steps in Section 7 into Stitch's 3-column PASSO 01 / PASSO 02 / PASSO 03 grid
    sec7_start = body.find("## 7. Laboratorio Interattivo")
    sec8_kicker = body.find('<div class="litm-sec-kicker">SEZIONE 08')
    if sec7_start == -1 or sec8_kicker == -1:
        return body
    sec7_block = body[sec7_start:sec8_kicker]
    if 'class="litm-steps-grid"' in sec7_block:
        return body

    # Find ordered list 1. ... 2. ... 3. ... after the iframe
    m_list = re.search(r'(?:### Percorso di Sperimentazione|\*\*Percorso di Sperimentazione:\*\*|Cosa provare subito:|Percorso di Sperimentazione:)?\s*\n(1\. .+\n2\. .+\n3\. .+)', sec7_block)
    if not m_list:
        return body

    raw_items = [ln.strip() for ln in m_list.group(1).strip().splitlines() if ln.strip()]
    step_cards = []
    for idx, item in enumerate(raw_items, start=1):
        clean_item = re.sub(r'^\d+\.\s*', '', item)
        step_cards.append(
            f'<div class="litm-step-card">'
            f'<span class="litm-step-kicker">PASSO 0{idx}</span>'
            f'<p>{md_inline_to_html(clean_item)}</p>'
            f'</div>'
        )
    steps_html = '\n<div class="litm-steps-grid">' + "".join(step_cards) + '</div>\n'
    new_sec7 = sec7_block[:m_list.start()] + steps_html + sec7_block[m_list.end():]
    # Also remove any stray "Cosa provare subito:" or "### Percorso di Sperimentazione"
    new_sec7 = re.sub(r'(?:### Percorso di Sperimentazione|\*\*Percorso di Sperimentazione:\*\*|Cosa provare subito:)\s*', '', new_sec7)
    return body[:sec7_start] + new_sec7 + body[sec8_kicker:]

def upgrade_glossary_grid(body: str) -> str:
    # Convert the 6-item bullet glossary under ### Glossario Essenziale into Stitch's 2-column Glossary Cards Grid
    g_start = body.find("### Glossario Essenziale")
    footer_sep = body.find('<div class="litm-bottom-reference">')
    if g_start == -1 or footer_sep == -1:
        return body
    g_block = body[g_start:footer_sep]
    if 'class="litm-glossary-grid"' in g_block:
        return body

    term_cards = []
    for ln in g_block.splitlines():
        s = ln.strip()
        if s.startswith("- "):
            m = re.match(r'^-\s*\*\*([^*:]+):?\*\*:?\s*(.+)$', s)
            if m:
                term = m.group(1).strip().rstrip(":")
                defn = md_inline_to_html(m.group(2).strip())
                term_cards.append(
                    f'<div class="litm-gloss-card">'
                    f'<h4>{term}</h4>'
                    f'<p>{defn}</p>'
                    f'</div>'
                )
    if not term_cards:
        return body

    new_g_block = '### Glossario Essenziale\n\n<div class="litm-glossary-grid">' + "".join(term_cards) + '</div>\n\n---\n\n'
    return body[:g_start] + new_g_block + body[footer_sep:]

for ch_file in sorted(CAPITOLI.glob("*.mdx")):
    mod_num = ch_file.stem[:2]
    txt = ch_file.read_text(encoding="utf-8")
    parts = txt.split("---", 2)
    fm, body = parts[1], parts[2]

    # Count critical connectors before transformation
    yt_before = len(re.findall(r'youtube-nocookie\.com/embed/', body))
    sp_before = len(re.findall(r'open\.spotify\.com/embed/playlist/', body))
    sim_before = len(re.findall(r'/audiocorso/simulators/sim_', body))
    wav_before = len(re.findall(r'/audiocorso/assets/audio_demos/', body))
    svg_before = len(re.findall(r'/audiocorso/assets/diagrams/', body))

    body = upgrade_header(body, mod_num)
    body = upgrade_section_kickers(body)
    body = upgrade_figures(body)
    body = upgrade_diagrams(body, mod_num)
    body = upgrade_hardware_grid(body)
    body = upgrade_listening_section(body)
    body = upgrade_dsp_steps(body)
    body = upgrade_glossary_grid(body)

    # Assert ZERO connectors lost!
    assert len(re.findall(r'youtube-nocookie\.com/embed/', body)) == yt_before, f"YT mismatch in {ch_file.name}"
    assert len(re.findall(r'open\.spotify\.com/embed/playlist/', body)) == sp_before, f"Spotify mismatch in {ch_file.name}"
    assert len(re.findall(r'/audiocorso/simulators/sim_', body)) == sim_before, f"Sim mismatch in {ch_file.name}"
    assert len(re.findall(r'/audiocorso/assets/audio_demos/', body)) == wav_before, f"WAV mismatch in {ch_file.name}"
    assert len(re.findall(r'/audiocorso/assets/diagrams/', body)) == svg_before, f"SVG mismatch in {ch_file.name}"

    new_txt = f"---{fm}---{body}"
    ch_file.write_text(new_txt, encoding="utf-8")
    (CHAPTERS_ROOT / ch_file.name).write_text(new_txt, encoding="utf-8")
    print(f"  [STITCH MODULE UPGRADED] {ch_file.name} | YT={yt_before} SP={sp_before} SIM={sim_before} WAV={wav_before} SVG={svg_before}")

# Purge Astro cache
for dname in (".astro", "dist"):
    dp = WEB_BOOK / dname
    if dp.exists():
        shutil.rmtree(dp)
print("ALL 8 CHAPTERS UPGRADED TO FAITHFUL STITCH MODULE LAYOUT!")
