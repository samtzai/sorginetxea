#!/usr/bin/env python3
"""Montajes de vista previa para Sorgin-etxea (arte y atrezzo)."""
import subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = Path("/workspace/rpg-art/final-previews")
OUT.mkdir(parents=True, exist_ok=True)
GAP, BG, FRAME = 18, (28, 25, 23), (232, 222, 204)

def fit(im, w, h):
    im = im.convert("RGB")
    r = min(w / im.width, h / im.height)
    return im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)

def pastes(canvas, items):
    """items: (im, x, y, w, h) — centra la imagen en la caja y dibuja un filete claro."""
    for im, x, y, w, h in items:
        t = fit(im, w, h)
        px, py = x + (w - t.width) // 2, y + (h - t.height) // 2
        canvas.paste(t, (px, py))
        d = ImageDraw.Draw(canvas)
        d.rectangle([px - 1, py - 1, px + t.width, py + t.height], outline=FRAME, width=1)

def art():
    img = ROOT / "images"
    port = Image.open(img / "portada.jpg")
    back = Image.open(img / "contraportada.jpg")
    scenes = [Image.open(img / n) for n in [
        "escena_funicular.jpg", "escena_cena_testamento.jpg", "escena_sotano_manantial.jpg",
        "escena_desvan_piedra.jpg", "escena_niebla_retono.jpg"]]
    retr = [Image.open(img / n) for n in [
        "retrato_mateo.jpg", "retrato_luis.jpg", "retrato_carmen.jpg",
        "retrato_fermin.jpg", "retrato_maialen.jpg", "retrato_sabino.jpg"]]
    # Lienzo apaisado: cubiertas a la izquierda, cinco escenas al centro, retratos abajo
    W, H = 3600, 2400
    c = Image.new("RGB", (W, H), BG)
    pw, ph = 820, 1090
    pastes(c, [
        (port, GAP, GAP, pw, ph),
        (back, GAP, GAP + ph + GAP, pw, ph),
    ])
    x0, y0 = GAP + pw + GAP, GAP
    sw = W - x0 - GAP
    sh = int(sw * scenes[0].height / scenes[0].width)
    # dos filas de escenas: 3 + 2
    colw = (sw - 2 * GAP) // 3
    row_h = int(colw * scenes[0].height / scenes[0].width)
    boxes = []
    for i, sc in enumerate(scenes[:3]):
        boxes.append((sc, x0 + i * (colw + GAP), y0, colw, row_h))
    # segunda fila, centrada (2 escenas)
    y1 = y0 + row_h + GAP
    off = (sw - 2 * colw - GAP) // 2
    for i, sc in enumerate(scenes[3:]):
        boxes.append((sc, x0 + off + i * (colw + GAP), y1, colw, row_h))
    # retratos en una sola fila al pie
    y2 = y1 + row_h + GAP
    n = len(retr)
    rw = (sw - (n - 1) * GAP) // n
    rh = H - y2 - GAP
    for i, r in enumerate(retr):
        boxes.append((r, x0 + i * (rw + GAP), y2, rw, rh))
    pastes(c, boxes)
    dest = OUT / "sorgin_art_preview.jpg"
    c.save(dest, "JPEG", quality=88, optimize=True, dpi=(150, 150))
    print(dest, dest.stat().st_size // 1024, "KB", c.size)

def atrezzo():
    pdf = ROOT / "atrezzo.pdf"
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        subprocess.run(["pdftoppm", "-jpeg", "-r", "90", str(pdf), str(td / "p")], check=True)
        pages = sorted(td.glob("p-*.jpg"))
        ims = [Image.open(p).convert("RGB") for p in pages]
        cols, gap = 5, 14
        rows = (len(ims) + cols - 1) // cols
        # las páginas apaisadas (nanas) son más anchas
        cell_w, cell_h = 420, 594
        W = cols * cell_w + (cols + 1) * gap
        H = rows * cell_h + (rows + 1) * gap
        c = Image.new("RGB", (W, H), BG)
        for i, im in enumerate(ims):
            r, col = divmod(i, cols)
            x = gap + col * cell_w
            y = gap + r * cell_h
            t = fit(im, cell_w - 4, cell_h - 4)
            c.paste(t, (x + (cell_w - t.width) // 2, y + (cell_h - t.height) // 2))
        dest = OUT / "sorgin_atrezzo_preview.jpg"
        c.save(dest, "JPEG", quality=86, optimize=True, dpi=(120, 120))
        print(dest, dest.stat().st_size // 1024, "KB", c.size, "pages", len(ims))

if __name__ == "__main__":
    art()
    atrezzo()
