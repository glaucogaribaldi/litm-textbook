from pathlib import Path
import re

docs = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK\web_book\src\content\docs")

for f in docs.rglob("*.mdx"):
    txt = f.read_text(encoding="utf-8")
    
    # Sostituiamo le formule con blocchi matematici standard che non innescano il parser JSX
    # Equazione d'Alembert
    txt = re.sub(
        r'\$\$\s*\\nabla\^2[\s\S]*?\$\$',
        '<div class="callout" style="font-family: monospace; font-size: 1.1rem; text-align: center; padding: 1.2rem; background: var(--sl-color-gray-6); border: 1px solid var(--sl-color-gray-5); border-radius: 8px;">∇² p - (1 / c²) · (∂² p / ∂t²) = 0</div>',
        txt
    )
    # Equazione Fourier
    txt = re.sub(
        r'\$\$\s*x\(t\)[\s\S]*?\$\$',
        '<div class="callout" style="font-family: monospace; font-size: 1.05rem; text-align: center; padding: 1.2rem; background: var(--sl-color-gray-6); border: 1px solid var(--sl-color-gray-5); border-radius: 8px;">x(t) = a₀ + ∑ [ aₙ · cos(2π n f₀ t) + bₙ · sin(2π n f₀ t) ]</div>',
        txt
    )
    # Equazione Weber-Fechner
    txt = re.sub(
        r'\$\$\s*L_p[\s\S]*?\$\$',
        '<div class="callout" style="font-family: monospace; font-size: 1.05rem; text-align: center; padding: 1.2rem; background: var(--sl-color-gray-6); border: 1px solid var(--sl-color-gray-5); border-radius: 8px;">L_p = 20 · log₁₀ ( p_RMS / p₀ )  [con p₀ = 20 µPa]</div>',
        txt
    )
    
    f.write_text(txt, encoding="utf-8")
    print(f"Fixed Math in: {f.name}")

print("Tutte le formule matematiche sanificate per il build MDX!")
