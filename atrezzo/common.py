"""Piezas comunes del atrezzo de Sorgin-etxea (SVG del plano/signo, notas de pie, utilidades)."""
import math, random, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
import caserio as C  # geometría única del caserío y de las siete piedras

# Posición fija del dibujo en la hoja A4 (idéntica en el plano de jugadores y en el croquis del médico)
PLANO_LEFT, PLANO_TOP = 10.0, 62.0     # mm desde la esquina superior izquierda de la página
VB_X0, VB_Y1, VB_W, VB_H = -8.0, 188.0, 190.0, 192.0   # caja del dibujo en coordenadas de caserio.py

def md(s):
    """Negritas/cursivas Markdown -> HTML."""
    s = s.replace("&", "&amp;")
    s = re.sub(r"\*\*\*(.+?)\*\*\*", r"<b><i>\1</i></b>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
    return s

def dirnote(num, nombre, cuando):
    return (f'<div class="dirnote"><span><b>ATREZZO {num:02d}</b> · {nombre}</span>'
            f'<span>{cuando}</span><span>Sorgin-etxea · Bilbao 1920</span></div>')

def P(x, y):
    """Coordenadas del caserío -> coordenadas SVG (y hacia abajo)."""
    return x - VB_X0, VB_Y1 - y

def wobble(points, amp=0.5, seed=0, step=5):
    r = random.Random(seed); out = []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / step))
        for i in range(n):
            t = i / n
            out.append((x0 + (x1 - x0) * t + r.uniform(-amp, amp), y0 + (y1 - y0) * t + r.uniform(-amp, amp)))
    out.append(points[-1])
    return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in out)

def svg_open(extra=""):
    return (f'<svg class="abs" style="left:{PLANO_LEFT}mm;top:{PLANO_TOP}mm" width="{VB_W}mm" height="{VB_H}mm" '
            f'viewBox="0 0 {VB_W} {VB_H}" xmlns="http://www.w3.org/2000/svg" {extra}>')

def registro(color="#8a7d6e"):
    s = ""
    for x, y in C.REGISTRO:
        X, Y = P(x, y)
        s += (f'<g stroke="{color}" stroke-width=".25" fill="none"><circle cx="{X}" cy="{Y}" r="1.8"/>'
              f'<line x1="{X-3.2}" y1="{Y}" x2="{X+3.2}" y2="{Y}"/><line x1="{X}" y1="{Y-3.2}" x2="{X}" y2="{Y+3.2}"/></g>')
    return s

def svg_plano():
    """Plano de jugadores, escala de mesa 1:1 respecto a caserio.py, sin piedras."""
    s = [svg_open('font-family="Crimson Text, serif"')]
    pts = " ".join("%.1f,%.1f" % P(x, y) for x, y in C.DESVAN)
    s.append(f'<polygon points="{pts}" fill="#f6efdf" stroke="#2b2420" stroke-width=".55"/>')
    # vigas del desván
    for k in range(1, 6):
        x = 15 + k * 25
        yt = 150 + 27 * min(1, (x - 15) / 25) if x < 40 else (177 if x <= 140 else 150 + 27 * (165 - x) / 25)
        X0, Y0 = P(x, 150); X1, Y1 = P(x, yt)
        s.append(f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y1}" stroke="#b9a98f" stroke-width=".25" stroke-dasharray="1.2 1.2"/>')
    for n, x0, y0, x1, y1 in C.ESTANCIAS:
        X, Y = P(x0, y1)
        fill = "#e6ece9" if "Sótano" in n else "#f6efdf"
        s.append(f'<rect x="{X}" y="{Y}" width="{x1-x0}" height="{y1-y0}" fill="{fill}" stroke="#2b2420" stroke-width=".45"/>')
        lines = n.split("\\\\")
        lx = C.LABEL_X.get(n.replace("\\\\", " "), (x0 + x1) / 2)
        LX, LY = P(lx, y0 + 2.2)
        for k, t in enumerate(reversed(lines)):
            s.append(f'<text x="{LX}" y="{LY - k*3.4}" font-size="3.1" text-anchor="middle" fill="#2b2420">{t}</text>')
    x0, y0, x1, y1 = C.ZAGUAN
    X, Y = P(x0, y1)
    s.append(f'<rect x="{X}" y="{Y}" width="{x1-x0}" height="{y1-y0}" fill="#eadfc8" stroke="#2b2420" stroke-width=".45"/>')
    for i in range(2):
        cx = x0 + 20 + i * 30
        a, b = P(cx - 9, y0); c, d = P(cx + 9, y0); _, top = P(cx, y0 + 9)
        s.append(f'<path d="M{a},{b} L{a},{top} A9,9 0 0 1 {c},{top} L{c},{d}" fill="none" stroke="#7a6248" stroke-width=".4"/>')
    X, Y = P(121, y0 + 2.2); s.append(f'<text x="{X}" y="{Y}" font-size="3.1" text-anchor="middle" fill="#2b2420">Zaguán y portal (atari)</text>')
    X, Y = P(62, 156); s.append(f'<text x="{X}" y="{Y}" font-size="3.4" text-anchor="middle" fill="#2b2420">Desván (ganbara)</text>')
    for t, y in C.PLANTAS:
        X, Y = P(-6, y + 0.8)
        s.append(f'<text x="{X}" y="{Y}" font-size="2.6" letter-spacing=".4" fill="#7a6248" font-family="Cormorant SC">{t.upper()}</text>')
    for x, y, t in C.DETALLES:
        if t:
            X, Y = P(x, y); s.append(f'<text x="{X}" y="{Y}" font-size="2.6" font-style="italic" text-anchor="middle" fill="#7a6248">{t}</text>')
    for (xa, ya, xb, yb) in [(100, 96, 100, 91), (112, 46, 112, 20), (128, 145, 128, 150)]:
        A, B = P(xa, ya); Cx, D = P(xb, yb)
        s.append(f'<line x1="{A}" y1="{B}" x2="{Cx}" y2="{D}" stroke="#7a6248" stroke-width=".3" stroke-dasharray="1 .8"/>')
    X, Y = P(141, 30); s.append(f'<text x="{X}" y="{Y}" font-size="2.6" font-style="italic" fill="#7a6248">→ funicular (10 min)</text>')
    X, Y = P(176, 8); s.append(f'<text x="{X}" y="{Y}" font-size="2.6" font-style="italic" text-anchor="end" fill="#7a6248">N ↑ monte · SE ↓ Bilbao</text>')
    s.append(registro()); s.append("</svg>")
    return "".join(s)

def svg_signo():
    """Croquis de la quemadura: los siete puntos del signo en la MISMA posición que las piedras del plano."""
    s = [svg_open()]
    s.append('<defs><filter id="lapiz"><feTurbulence type="fractalNoise" baseFrequency="1.8" numOctaves="2" result="n"/>'
             '<feDisplacementMap in="SourceGraphic" in2="n" scale=".9"/></filter></defs>')
    for k, (a, b) in enumerate(C.ARISTAS):
        (xa, ya, _), (xb, yb, _) = C.PIEDRAS[a], C.PIEDRAS[b]
        d = wobble([P(xa, ya), P(xb, yb)], amp=.35, seed=k)
        s.append(f'<path d="{d}" fill="none" stroke="#3a3530" stroke-width=".55" stroke-linecap="round" opacity=".85" filter="url(#lapiz)"/>')
        d2 = wobble([P(xa, ya), P(xb, yb)], amp=.5, seed=k + 50)
        s.append(f'<path d="{d2}" fill="none" stroke="#3a3530" stroke-width=".25" opacity=".5"/>')
    for k, (x, y, _) in C.PIEDRAS.items():
        X, Y = P(x, y)
        s.append(f'<circle cx="{X}" cy="{Y}" r="2.3" fill="#3a3530" opacity=".85" filter="url(#lapiz)"/>'
                 f'<circle cx="{X}" cy="{Y}" r="3.4" fill="none" stroke="#3a3530" stroke-width=".22" opacity=".55"/>')
    s.append(registro("#9a948c")); s.append("</svg>")
    return "".join(s)

def signo_mini(size_mm=20, color="#d9cbb0", sw=3.0):
    """Signo de las siete piedras a tamaño de ficha (misma forma, escalada)."""
    xs = [p[0] for p in C.PIEDRAS.values()]; ys = [p[1] for p in C.PIEDRAS.values()]
    x0, x1, y0, y1 = min(xs) - 6, max(xs) + 6, min(ys) - 6, max(ys) + 6
    w, h = x1 - x0, y1 - y0
    s = f'<svg width="{size_mm*w/h:.2f}mm" height="{size_mm}mm" viewBox="{x0} {-y1} {w} {h}">'
    for a, b in C.ARISTAS:
        (xa, ya, _), (xb, yb, _) = C.PIEDRAS[a], C.PIEDRAS[b]
        s += f'<line x1="{xa}" y1="{-ya}" x2="{xb}" y2="{-yb}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>'
    for x, y, _ in C.PIEDRAS.values():
        s += f'<circle cx="{x}" cy="{-y}" r="{sw*1.9}" fill="{color}"/>'
    return s + "</svg>"

def regla(left, top, color="#7a6248"):
    """Regla de control de 100 mm para comprobar que se imprimió al 100 %."""
    ticks = "".join(f'<line x1="{i}" y1="0" x2="{i}" y2="{2.4 if i % 10 == 0 else 1.2}" stroke="{color}" stroke-width=".2"/>' for i in range(0, 101, 5))
    return (f'<svg class="abs" style="left:{left}mm;top:{top}mm" width="104mm" height="7mm" viewBox="-2 -1 104 7">'
            f'<line x1="0" y1="0" x2="100" y2="0" stroke="{color}" stroke-width=".3"/>{ticks}'
            f'<text x="50" y="5.6" font-size="2.4" text-anchor="middle" fill="{color}" font-family="Crimson Text">100 mm · si no mide 10 cm, imprime al 100 % (sin ajustar a la página)</text></svg>')
