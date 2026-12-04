import re, sys
from pathlib import Path
from common import dirnote, md, signo_mini
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import gen03
RET = {1: "mateo", 2: "luis", 3: "carmen", 4: "fermin", 5: "maialen"}
PIEZA = {"2": "pieza 04", "4": "pieza 06", "5": "pieza 07"}
def limpia(t):
    return re.sub(r"\(\*\*entrega la Ayuda (\d) a este jugador\*\*\)", lambda m: f"(<i>la tienes: atrezzo, {PIEZA[m.group(1)]}</i>)", t)
def carta(nombre, d, left, top):
    items = "".join(f"<li>{md(limpia(x))}</li>" for x in d["secreto"])
    return (f'<div class="cut carta" style="left:{left}mm;top:{top}mm;width:91mm;height:133mm">'
            f'<div class="bg" style="background-image:url(img/cartulina.jpg)"></div>'
            f'<div class="marco"></div>'
            f'<div class="hd"><img src="img/retrato_{RET[d["num"]]}.jpg"><div><div class="k sc">Secreto · solo para tus ojos</div>'
            f'<div class="nm">{nombre}</div><div class="ti">{d["titulo"]}</div></div></div>'
            f'<ul class="tx">{items}</ul><div class="sg">{signo_mini(6, "#b8a789", 2.6)}</div></div>')
CARTAS = list(gen03.NAR.items())
def pagina(idx, extra=""):
    pos = [(10, 10), (109, 10), (10, 152), (109, 152)]
    return "".join(carta(n, d, *pos[k]) for k, (n, d) in enumerate([CARTAS[i] for i in idx])) + extra
def html():
    return f'''<section class="page p10">
{pagina([0, 1, 2, 3])}
{dirnote(10, "Cartas de secreto de los personajes (1-4)", "Entregar boca abajo con la ficha · no se enseñan a los demás")}
</section>'''
CSS = """
.carta{overflow:hidden;color:#2b2420}
.carta .marco{position:absolute;inset:2.2mm;border:.35mm solid #6b1e26;outline:.2mm solid #6b1e26;outline-offset:-1.2mm}
.carta .hd{position:absolute;left:6mm;right:6mm;top:6mm;display:flex;gap:3mm;align-items:center;border-bottom:.3mm solid #b8a789;padding-bottom:2mm}
.carta .hd img{width:19mm;height:25.3mm;object-fit:cover;border:.35mm solid #3b2d22;box-shadow:0 0 0 .7mm #f5eedf,0 0 0 .95mm #7a6248}
.carta .k{font-size:7.4pt;color:#6b1e26;letter-spacing:.14em}
.carta .nm{font-family:"Cormorant SC";font-weight:bold;font-size:13.4pt;line-height:1.05;margin:.6mm 0}
.carta .ti{font-style:italic;font-size:8.4pt;color:#7a6248;line-height:1.15}
.carta .tx{position:absolute;left:6mm;right:6mm;top:38mm;margin:0;padding:0 0 0 3.2mm;font-size:8.9pt;line-height:1.3;text-align:justify}
.carta .tx li{margin-bottom:1.8mm}
.carta .tx li::marker{color:#6b1e26}
.carta .sg{position:absolute;right:6mm;bottom:5mm;opacity:.9}
"""
