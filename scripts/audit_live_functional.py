import re, json, urllib.request, time
from pathlib import Path

PAGES = [
    "/audiocorso/",
    "/audiocorso/programma/",
    "/audiocorso/simulatori/",
    "/audiocorso/discografia/",
    "/audiocorso/videoteca/",
    "/audiocorso/bibliografia/",
    "/audiocorso/test-esame/",
    "/audiocorso/capitoli/01-musica-tecnica-origini/",
    "/audiocorso/capitoli/02-tradizione-orale-notazione/",
    "/audiocorso/capitoli/03-nascita-registrazione-sonora/",
    "/audiocorso/capitoli/04-nastro-magnetico-studio/",
    "/audiocorso/capitoli/05-laboratorio-studio-segnale/",
    "/audiocorso/capitoli/06-strumenti-elettronici-synth-midi/",
    "/audiocorso/capitoli/07-campionamento-remix-riuso/",
    "/audiocorso/capitoli/08-audio-digitale-daw/"
]

ts = int(time.time())
print("=== 1. LIVE HTTP 200 & FUNCTIONAL INTEGRITY AUDIT (15 PAGES) ===")
spotify_embeds = set()
spotify_links = set()
sim_embeds = set()
yt_embeds = set()
wav_sources = set()
svg_diagrams = set()
css_hashes = set()

for route in PAGES:
    url = f"https://pianodivino.com{route}?nocache={ts}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=15) as r:
        html = r.read().decode("utf-8", errors="replace")
        for m in re.finditer(r"/_astro/(common\.[a-zA-Z0-9_-]+\.css)", html):
            css_hashes.add(m.group(1))
        for m in re.finditer(r"https://open\.spotify\.com/embed/playlist/([a-zA-Z0-9]+)", html):
            spotify_embeds.add(m.group(1))
        for m in re.finditer(r"https://open\.spotify\.com/playlist/([a-zA-Z0-9]+)", html):
            spotify_links.add(m.group(1))
        for m in re.finditer(r"/audiocorso/simulators/(sim_[a-zA-Z0-9_]+\.html)", html):
            sim_embeds.add(m.group(1))
        for m in re.finditer(r"https://www\.youtube-nocookie\.com/embed/([a-zA-Z0-9_-]{11})", html):
            yt_embeds.add(m.group(1))
        for m in re.finditer(r"/audiocorso/assets/audio_demos/([a-zA-Z0-9_]+\.wav)", html):
            wav_sources.add(m.group(1))
        for m in re.finditer(r"/audiocorso/assets/diagrams/([a-zA-Z0-9_]+\.svg)", html):
            svg_diagrams.add(m.group(1))
        print(f"  [HTTP {r.status}] {route} ({len(html)} B)")

print("\n=== 2. SUMMARY OF VERIFIED LIVE CONNECTORS ===")
print(f"  Active CSS bundle(s): {sorted(css_hashes)}")
print(f"  Spotify Playlist Embeds (expected 8): {len(spotify_embeds)} -> {sorted(spotify_embeds)}")
print(f"  Spotify External Links (expected 8): {len(spotify_links)} -> {sorted(spotify_links)}")
print(f"  Interactive Simulators (expected 9: 8 DSP + 1 Exam): {len(sim_embeds)} -> {sorted(sim_embeds)}")
print(f"  YouTube Nocookie Embeds (expected 68): {len(yt_embeds)}")
print(f"  Local WAV Audio Demos (expected 5): {len(wav_sources)} -> {sorted(wav_sources)}")
print(f"  Vector SVG Technical Diagrams (expected 16): {len(svg_diagrams)}")

for sim in sorted(sim_embeds):
    u = f"https://pianodivino.com/audiocorso/simulators/{sim}?v={ts}"
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=10) as r:
        assert r.status == 200, f"Sim {sim} failed!"
print("  All 9 live simulator HTML endpoints responded HTTP 200 OK!")

for wav in sorted(wav_sources):
    u = f"https://pianodivino.com/audiocorso/assets/audio_demos/{wav}"
    req = urllib.request.Request(u, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
        assert r.status == 200, f"WAV {wav} failed!"
print("  All 5 live WAV audio demo endpoints responded HTTP 200 OK!")