#!/usr/bin/env python3
"""Reescala las ilustraciones generadas (images/gen/) a resolución de imprenta A5.

* images/<nombre>.jpg      -> másteres: portadas/retratos 1860x2480, escenas 2880x1620 (>=250 ppp en A5)
* images/pdf/<nombre>.jpg  -> derivados ligeros que usan main.tex y jugadores.tex (PDF < 20 MB)

Reescalado Lanczos limpio + máscara de enfoque suave. Se probó Real-ESRGAN (rpg-art/upscaler):
aplana el grano de papel de la acuarela y tarda ~7 min por imagen en CPU, así que no se usa.
"""
from pathlib import Path
from PIL import Image, ImageFilter
ROOT = Path(__file__).resolve().parent.parent
GEN, OUT, PDF = ROOT / "images/gen", ROOT / "images", ROOT / "images/pdf"
PDF.mkdir(parents=True, exist_ok=True)
VERT = (1860, 2480)
HORZ = (2880, 1620)
PDF_SIZE = {"portada": (1860, 2480), "contraportada": (1860, 2480), "escena": (2480, 1395), "retrato": (1240, 1653)}

def fit(im, size):
    w, h = size
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))

for src in sorted(GEN.glob("*.jpg")):
    im = Image.open(src).convert("RGB")
    size = HORZ if im.width > im.height else VERT
    m = fit(im, size).filter(ImageFilter.UnsharpMask(radius=1.6, percent=55, threshold=2))
    m.save(OUT / src.name, quality=90, optimize=True, progressive=True, subsampling=0, dpi=(300, 300))
    kind = next(k for k in PDF_SIZE if src.stem.startswith(k))
    fit(m, PDF_SIZE[kind]).save(PDF / src.name, quality=84, optimize=True, progressive=True, dpi=(300, 300))
    print(f"{src.name:32s} {m.size} -> pdf {PDF_SIZE[kind]}")
