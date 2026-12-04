from common import dirnote
from paginas.nanas_data import ERREPIKA, ESTROFAS, AZKEN, CABECERA, PIE
ORD = ["I", "II", "III", "IV", "V", "VI", "VII"]
def estrofa(i):
    eus, _, aco, _ = ESTROFAS[i]
    return (f'<div class="es"><div class="nn">{ORD[i]}</div><div class="vv">' + "<br>".join(eus) + '</div>'
            f'<div class="ac">{aco}</div></div>')
def html():
    izq = (f'<div class="cab">{CABECERA[0]}</div>'
           '<div class="lab">Errepika — estrofa bakoitzaren ondoren</div>'
           '<div class="es rep"><div class="vv">' + "<br>".join(e for e, _ in ERREPIKA) + '</div></div>'
           + "".join(estrofa(i) for i in range(3)))
    der = ("".join(estrofa(i) for i in range(3, 7))
           + '<div class="lab">Azken ahapaldia — sutondoan</div>'
           '<div class="es rep"><div class="vv">' + "<br>".join(e for e, _ in AZKEN) + '</div></div>'
           f'<div class="pie">{PIE[0]}</div>'
           '<div class="ult">Yo sola no puedo. Lo intentaré igual, por ganar un año.<br>Si fallo, que lo haga Carmen. <u>Que no la obliguen.</u>'
           '<div class="fe">18-XII-1920</div></div>')
    return f'''<section class="page land p05">
<div class="cut cuad" style="left:10mm;top:9mm;width:277mm;height:184mm">
 <div class="hoja izq"><div class="bg" style="background-image:url(img/papel_cuaderno.jpg)"></div><div class="rayas"></div><div class="mrg"></div><div class="tx hand">{izq}</div></div>
 <div class="hoja der"><div class="bg" style="background-image:url(img/papel_cuaderno.jpg)"></div><div class="rayas"></div><div class="mrg"></div><div class="tx hand">{der}</div></div>
 <div class="lomo"></div>
</div>
{dirnote(5, "Cuaderno de Maddalen: las nanas de Artxanda (Ayuda 3)", "Acto II · arca del despacho · la traducción (pieza 05b) solo con éxito en Euskera")}
</section>'''
CSS = """
.p05 .cuad{display:flex;background:#1d1a18;padding:2.4mm;border-radius:2mm}
.p05 .hoja{position:relative;flex:1;overflow:hidden}
.p05 .izq{border-radius:1.2mm 0 0 1.2mm;box-shadow:inset -6mm 0 6mm -4mm rgba(0,0,0,.35)}
.p05 .der{border-radius:0 1.2mm 1.2mm 0;box-shadow:inset 6mm 0 6mm -4mm rgba(0,0,0,.35)}
.p05 .rayas{position:absolute;inset:14mm 0 6mm 0;background:repeating-linear-gradient(to bottom,transparent 0,transparent 5.75mm,rgba(70,110,150,.33) 5.75mm,rgba(70,110,150,.33) 6mm)}
.p05 .mrg{position:absolute;top:0;bottom:0;left:14mm;width:.35mm;background:rgba(170,60,60,.45)}
.p05 .der .mrg{left:auto;right:14mm}
.p05 .tx{position:absolute;left:18mm;right:6mm;top:8.4mm;color:#2a2a4a;font-size:11.2pt;line-height:6mm}
.p05 .der .tx{left:7mm;right:17mm;top:2.4mm}
.p05 .der .es{margin-bottom:3mm}
.p05 .der .lab{margin-top:0}
.p05 .cab{font-size:12.6pt;text-decoration:underline double;text-underline-offset:1.2mm;margin-bottom:6mm;color:#1b1b3a}
.p05 .lab{font-size:9.4pt;color:#5a3d2a;margin-top:0;height:6mm}
.p05 .es{position:relative;margin-bottom:6mm;padding-left:9mm}
.p05 .es.rep{padding-left:9mm;margin-bottom:6mm}
.p05 .nn{position:absolute;left:0;top:0;font-size:12pt;color:#6b1e26}
.p05 .vv{white-space:nowrap}
.p05 .ac{position:absolute;left:62mm;top:6mm;width:52mm;font-family:"Shadows Two";color:#5b5148;font-size:9.6pt;line-height:4.6mm;transform:rotate(-2deg)}
.p05 .der .ac{left:66mm}
.p05 .pie{font-size:10pt;color:#1b1b3a;margin-top:-1mm;border-top:.3mm solid rgba(30,30,60,.4);padding-top:1mm;line-height:5mm}
.p05 .ult{margin-top:1.5mm;font-size:10.2pt;line-height:5.4mm;color:#3a2a20;transform:rotate(-1.4deg) skewX(-4deg);letter-spacing:.01em;position:relative}
.p05 .fe{text-align:right;font-size:8.6pt;color:#6b1e26;line-height:4mm}
.p05 .lomo{position:absolute;left:50%;top:2.4mm;bottom:2.4mm;width:.6mm;margin-left:-.3mm;background:rgba(0,0,0,.45)}
"""
