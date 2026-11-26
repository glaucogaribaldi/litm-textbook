from pathlib import Path
import re

docs = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")

for f in docs.rglob("*.mdx"):
    txt = f.read_text(encoding="utf-8")
    
    # Sostituiamo le espressioni nei quiz
    txt = txt.replace(r"\lambda_n = \frac{2L}{n}", "λₙ = 2L / n")
    txt = txt.replace(r"f_n = n \cdot f_0", "fₙ = n · f₀")
    txt = txt.replace(r"f_n = f_0^n", "fₙ = f₀ⁿ")
    txt = txt.replace(r"f_n = \frac{f_0}{n}", "fₙ = f₀ / n")
    txt = txt.replace(r"f_n = n^2 \cdot f_0", "fₙ = n² · f₀")
    txt = txt.replace(r"\frac{2L}{n}", "2L / n")
    txt = txt.replace(r"\frac{f_0}{n}", "f₀ / n")
    txt = txt.replace(r"\cdot", "·")
    txt = txt.replace("$L$", "L")
    txt = txt.replace("$f_0$", "f₀")
    txt = txt.replace("$f_n$", "fₙ")
    txt = txt.replace("$", "") # rimuove eventuali delimitatori math isolati che confondono il parser JSX
    
    f.write_text(txt, encoding="utf-8")
    print(f"Fixed Quiz Math in: {f.name}")

print("Formule dei quiz completamente sanificate per MDX!")
