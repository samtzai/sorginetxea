#!/usr/bin/env python3
"""Texturas de papel y fotos tratadas del atrezzo de Sorgin-etxea (reproducible, semilla fija)."""
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
from pathlib import Path
HERE = Path(__file__).resolve().parent
IMG = HERE / "img"; REPO = HERE.parent
IMG.mkdir(exist_ok=True)
rng = np.random.default_rng(1920)
W, H = 1240, 1754  # A4 a 150 ppp

def lowfreq(w, h, scale, octaves=4):
    out = np.zeros((h, w)); amp = 1.0
    for o in range(octaves):
        s = max(2, int(scale / (2 ** o)))
        small = rng.random((h // s + 2, w // s + 2))
        im = Image.fromarray((small * 255).astype(np.uint8)).resize((w + 2 * s, h + 2 * s), Image.BICUBIC)
        out += amp * (np.asarray(im, float)[:h, :w] / 255 - .5); amp *= .5
    return out

def save(arr, name, q=80):
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(IMG / name, quality=q, optimize=True)

def paper(name, base, stain=18, grain=6, vig=36, foxing=0, folds=(), w=W, h=H, fibres=0):
    lf = lowfreq(w, h, 260); n = rng.normal(0, 1, (h, w))
    yy, xx = np.mgrid[0:h, 0:w]
    edge = np.minimum.reduce([xx, yy, w - xx, h - yy]) / 90.0
    v = np.clip(1 - edge, 0, 1) ** 2
    img = np.zeros((h, w, 3))
    for c in range(3):
        k = [1.0, 1.15, 1.7][c]
        img[..., c] = base[c] + lf * stain * k - v * vig * k + n * grain
    for _ in range(foxing):  # manchas de óxido del papel viejo
        cx, cy, r = rng.integers(0, w), rng.integers(0, h), rng.uniform(3, 16)
        d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
        m = np.exp(-(d / r) ** 2) * rng.uniform(.25, .7)
        for c, k in enumerate([40, 62, 95]): img[..., c] -= m * k
    for ax, pos in folds:  # dobleces
        d = (xx if ax == "x" else yy) - pos
        img -= (np.exp(-(d / 2.2) ** 2) * 26 - np.exp(-((d - 4) / 5) ** 2) * 8)[..., None]
    if fibres:
        f = np.zeros((h, w))
        for _ in range(fibres):
            x0, y0 = rng.uniform(0, w), rng.uniform(0, h); a = rng.uniform(0, np.pi); L = rng.uniform(8, 30)
            for t in np.linspace(0, 1, 30):
                xi, yi = int(x0 + np.cos(a) * L * t), int(y0 + np.sin(a) * L * t)
                if 0 <= xi < w and 0 <= yi < h: f[yi, xi] = 1
        img -= (np.asarray(Image.fromarray((f * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)), float) / 255 * 18)[..., None]
    save(img, name)

paper("papel_testamento.jpg", (242, 234, 214), stain=14, grain=5, vig=30, foxing=6)
paper("papel_hilo_1848.jpg", (232, 214, 172), stain=30, grain=8, vig=70, foxing=70, folds=[("x", W // 2), ("y", H // 2)], fibres=220)
paper("papel_cuaderno.jpg", (238, 233, 218), stain=16, grain=5, vig=40, foxing=12)
paper("papel_bloc.jpg", (244, 242, 234), stain=10, grain=4, vig=26, foxing=4)
paper("papel_vegetal.jpg", (236, 238, 232), stain=6, grain=3, vig=10)
paper("papel_prensa.jpg", (226, 216, 190), stain=22, grain=9, vig=40, foxing=20)
paper("papel_timbrado.jpg", (240, 236, 224), stain=12, grain=5, vig=28, foxing=3, folds=[("y", H // 4), ("y", H // 2), ("y", 3 * H // 4)])
paper("cartulina.jpg", (236, 224, 196), stain=10, grain=5, vig=0, w=620, h=877)

# Piedra negra pulida (fichas)
n = lowfreq(400, 400, 80) * 60 + rng.normal(0, 6, (400, 400)) + 46
save(np.stack([n, n * 1.02, n * 1.06], -1), "piedra.jpg", q=85)

# Retratos virados a sepia para tarjetas y credencial
def sepia(im, tone=(112, 84, 56)):
    g = ImageOps.grayscale(im); g = ImageOps.autocontrast(g, cutoff=1)
    return ImageOps.colorize(g, black=(28, 20, 14), white=(246, 236, 214), mid=tone)
for k in ["mateo", "luis", "carmen", "fermin", "maialen", "sabino"]:
    im = Image.open(REPO / "images" / f"retrato_{k}.jpg").convert("RGB")
    im.thumbnail((520, 693), Image.LANCZOS)
    sepia(im).save(IMG / f"retrato_{k}.jpg", quality=82, optimize=True)

# Foto de prensa en semitono (el funicular)
a = Image.open(REPO / "images" / "contraportada.jpg").convert("L")
a = a.crop((int(a.width * .12), int(a.height * .30), int(a.width * .92), int(a.height * .86)))
a = ImageEnhance.Contrast(ImageOps.autocontrast(a, cutoff=2)).enhance(1.15)
a = ImageEnhance.Brightness(a).enhance(1.35)
a = a.resize((900, int(900 * a.height / a.width)), Image.LANCZOS)
g = (np.asarray(a, float) / 255) ** 0.8
hh, ww = g.shape; yy, xx = np.mgrid[0:hh, 0:ww].astype(float)
pitch = 5.0; th = np.deg2rad(45)
u = (xx * np.cos(th) + yy * np.sin(th)) / pitch; v = (-xx * np.sin(th) + yy * np.cos(th)) / pitch
dist = np.sqrt((u - np.round(u)) ** 2 + (v - np.round(v)) ** 2) / 0.7071
ht = (dist > np.sqrt(1 - g) * 1.05).astype(float)
ht = np.clip(ht * 0.9 + rng.normal(0, .04, ht.shape) + 0.06, 0, 1)
Image.fromarray((ht * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.5)).convert("RGB").save(IMG / "prensa_funicular.jpg", quality=80)
# Miniatura de la portada para la guía
p = Image.open(REPO / "images" / "portada.jpg").convert("RGB"); p.thumbnail((700, 933), Image.LANCZOS)
p.save(IMG / "portada_mini.jpg", quality=82)
# Estampa de la Virgen de Begoña (ilustración propia, sin texto) para el breviario de Don Mateo
e = Image.open(REPO / "images" / "gen" / "estampa_begona.jpg").convert("RGB"); e.save(IMG / "estampa_begona.jpg", quality=86)
print("texturas e imágenes listas en", IMG)
