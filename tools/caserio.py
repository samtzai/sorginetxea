#!/usr/bin/env python3
"""Geometría única del caserío Goikoetxea y del signo de las siete piedras.

Unidades: milímetros a escala de mesa (A4), origen abajo a la izquierda, y hacia arriba.
La MISMA geometría alimenta:
  * plano_caserio.tex  (TikZ para main.pdf, escalado)
  * atrezzo/paginas/p09_plano.py   (plano de jugadores, escala 1:1 en A4)
  * atrezzo/paginas/p06_croquis.py (croquis del Dr. Salaverria, escala 1:1 en A4)
Así el croquis de la quemadura coincide punto por punto al superponerlo al plano.
"""
from pathlib import Path

W, H = 180.0, 185.0          # caja del dibujo
# (nombre, x0, y0, x1, y1, etiqueta corta para jugadores)
ESTANCIAS = [
    ("Dormitorio de Maddalen\\\\(velatorio)", 15, 120, 62, 145),
    ("Despacho\\\\de Maddalen", 62, 120, 112, 145),
    ("Pajar\\\\(heno y helecho)", 112, 120, 165, 145),
    ("Dormitorio\\\\de invitados", 15, 96, 55, 120),
    ("Dorm. de\\\\Carmen", 55, 96, 80, 120),
    ("Escalera\\\\al desván", 80, 96, 120, 120),
    ("Hueco del heno\\\\(baja a la cuadra)", 120, 96, 165, 120),
    ("Comedor", 15, 46, 65, 91),
    ("Cocina (sukaldea)", 65, 46, 118, 91),
    ("Cuadra (ukuilua)", 118, 46, 165, 91),
    ("Sótano · manantial (iturria)", 62, 0, 122, 20),
]
DESVAN = [(15, 150), (165, 150), (140, 177), (40, 177)]   # trapecio bajo cubierta
ZAGUAN = (40, 25, 140, 41)                                 # portal porticado (atari)
PLANTAS = [("Desván · ganbara", 178), ("Planta alta", 145.5), ("Planta baja", 91.5), ("Zaguán · atari", 41.5), ("Sótano", 20.5)]
# Siete piedras: número -> (x, y, lugar)
PIEDRAS = {
    1: (80, 36, "dintel de la puerta del portal"),
    2: (92, 72, "piedra del hogar, bajo el fuego bajo"),
    3: (152, 84, "pesebre del fondo de la cuadra"),
    4: (100, 10, "brocal del manantial"),
    5: (30, 140, "alféizar de la ventana norte del dormitorio"),
    6: (44, 64, "basa del poste maestro (habe nagusia)"),
    7: (118, 167, "muro norte del desván (rajada)"),
}
ARISTAS = [(7, 5), (7, 2), (5, 6), (6, 2), (2, 3), (2, 1), (1, 4)]
REGISTRO = [(4, 4), (176, 4), (4, 181), (176, 181)]       # cruces de registro para superponer
# Detalles del plano (x, y, texto) solo de mobiliario, sin spoilers
DETALLES = [
    (44, 70, "poste maestro"), (96, 64, "fuego bajo"), (110, 58, "trampilla ↓"),
    (22, 86, "reloj"), (150, 76, "pesebre"), (90, 27, "puerta"),
    (45, 104, ""),
]

LABEL_X = {"Cocina (sukaldea)": 104, "Sótano · manantial (iturria)": 84}

def tikz():
    L = [r"%% Generado por tools/caserio.py — no editar a mano",
         r"\newcommand{\sorginplano}[2][1]{% #1 = escala, #2 = 1 guardián / 0 jugadores",
         r"\begin{tikzpicture}[x=#1 mm,y=#1 mm,font=\liningfont\fontsize{5.6}{6.2}\selectfont,"
         r"lab/.style={fill=Papel,fill opacity=.9,text opacity=1,inner sep=.6pt,rounded corners=.5pt}]"]
    pts = " -- ".join(f"({x},{y})" for x, y in DESVAN)
    L.append(rf"\fill[Papel] {pts} -- cycle; \draw[Tinta,line width=.6pt] {pts} -- cycle;")
    labels = []
    for n, x0, y0, x1, y1 in ESTANCIAS:
        fill = "NieblaClaro" if "Sótano" in n else "Papel"
        L.append(rf"\filldraw[fill={fill},draw=Tinta,line width=.45pt] ({x0},{y0}) rectangle ({x1},{y1});")
        lx = LABEL_X.get(n.replace("\\\\", " "), (x0 + x1) / 2)
        labels.append(rf"\node[lab,align=center,anchor=south,text=Tinta{',fill=NieblaClaro' if 'Sótano' in n else ''}] at ({lx},{y0+1.2}) {{{n}}};")
    x0, y0, x1, y1 = ZAGUAN
    L.append(rf"\filldraw[fill=PapelOsc,draw=Tinta,line width=.45pt] ({x0},{y0}) rectangle ({x1},{y1});")
    for i in range(3):
        cx = x0 + 20 + i * 30
        L.append(rf"\draw[Sepia,line width=.4pt] ({cx-9},{y0}) -- ({cx-9},{y0+9}) arc(180:0:9) -- ({cx+9},{y0});")
    labels.append(rf"\node[lab,fill=PapelOsc,text=Tinta,anchor=south] at (118,{y0+1}) {{Zaguán y portal (atari)}};")
    labels.append(r"\node[lab,text=Tinta] at (62,157) {Desván (ganbara)};")
    L.append(r"\draw[Sepia,dashed,line width=.35pt] (100,96) -- (100,91);")
    L.append(r"\draw[Sepia,dashed,line width=.35pt] (112,46) -- (112,20);")
    L.append(r"\draw[Sepia,dashed,line width=.35pt] (128,145) -- (128,150);")
    for t, y in PLANTAS:
        labels.append(rf"\node[anchor=south west,text=Sepia,font=\displaymedium\fontsize{{5.4}}{{6}}\selectfont] at (-6,{y}) {{{t}}};")
    for x, y, t in DETALLES:
        if t: labels.append(rf"\node[lab,text=Sepia,font=\itshape\fontsize{{5}}{{6}}\selectfont] at ({x},{y}) {{{t}}};")
    labels.append(r"\node[text=Sepia,font=\itshape\fontsize{5}{6}\selectfont,anchor=west] at (141,30) {→ funicular (10 min)};")
    labels.append(r"\node[text=Sepia,font=\itshape\fontsize{5}{6}\selectfont,anchor=east] at (176,8) {N ↑ monte · SE ↓ Bilbao};")
    L.append(r"\ifnum#2=1")
    for a, b in ARISTAS:
        (xa, ya, _), (xb, yb, _) = PIEDRAS[a], PIEDRAS[b]
        L.append(rf"\draw[Borgona,line width=.7pt,dash pattern=on 2.2pt off 1.2pt,opacity=.85] ({xa},{ya}) -- ({xb},{yb});")
    L.append(r"\fi")
    L += labels
    L.append(r"\ifnum#2=1")
    for k, (x, y, _) in PIEDRAS.items():
        L.append(rf"\node[circle,fill=Tinta,draw=Borgona,line width=.7pt,text=white,inner sep=0pt,minimum size=3.8mm,font=\bfseries\liningfont\fontsize{{6}}{{6}}\selectfont] at ({x},{y}) {{{k}}};")
    L.append(r"\fi")
    L.append(r"\end{tikzpicture}}")
    L.append(r"\newcommand{\sorginsigno}[1][1]{\begin{tikzpicture}[x=#1 mm,y=#1 mm]")
    for a, b in ARISTAS:
        (xa, ya, _), (xb, yb, _) = PIEDRAS[a], PIEDRAS[b]
        L.append(rf"\draw[Borgona!80!Tinta,line width=1.1pt,line cap=round,decorate,decoration={{random steps,segment length=3pt,amplitude=.35pt}}] ({xa},{ya}) -- ({xb},{yb});")
    for k, (x, y, _) in PIEDRAS.items():
        L.append(rf"\fill[Borgona!70!Tinta] ({x},{y}) circle (2.4);")
    L.append(r"\end{tikzpicture}}")
    return "\n".join(L) + "\n"

if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "plano_caserio.tex"
    out.write_text(tikz(), encoding="utf-8")
    print("escrito", out)
