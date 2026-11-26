import glob
from pathlib import Path

chunks = glob.glob(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\dist\.prerender\chunks\01-musica*.mjs")
if chunks:
    txt = open(chunks[0], encoding="utf-8").read()
    lines = txt.splitlines()
    for i, l in enumerate(lines[:60]):
        if "m" in l:
            print(f"{i+1}: {l[:140]}")
else:
    print("Chunk not found")
