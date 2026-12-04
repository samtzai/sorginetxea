from common import dirnote
COLORES = ["#e9d8b4", "#d9e2cf", "#ead0c4", "#dcd8e6", "#e6dcc0"]
def billete(i, x, y):
    num = 4180 + i * 7
    return f'''<div class="cut bil" style="left:{x}mm;top:{y}mm;background:{COLORES[i]}">
 <div class="talon"><div class="sc t1">Talón</div><div class="type tn">N.º {num:05d}</div><div class="sc t2">Subida</div></div>
 <div class="cuerpo">
  <div class="sc emp">Compañía del Ferrocarril Funicular de Archanda</div>
  <div class="old lin">CASTAÑOS <span>→</span> ARCHANDA</div>
  <div class="old cls">Billete sencillo · Clase única · <b>Subida</b></div>
  <div class="type sello">21 DIC 1920 · 18·00</div>
  <div class="old pie">Precio: <b>15 céntimos</b> · Consérvese hasta la estación de llegada · N.º <span class="type">{num:05d}</span></div>
 </div>
 <div class="perf"></div>
</div>'''
def html():
    pos = [(14, 18), (110, 18), (14, 84), (110, 84), (14, 150)]
    b = "".join(billete(i, x, y) for i, (x, y) in enumerate(pos))
    horario = '''<div class="cut hor" style="left:110mm;top:150mm">
 <div class="sc h1">Funicular de Archanda</div>
 <div class="old h2">Horario de invierno · desde el 1.º de noviembre</div>
 <table class="old"><tr><td>Primer coche</td><td>7·30</td></tr><tr><td>Cada media hora hasta</td><td>17·30</td></tr>
 <tr><td><b>Último coche de subida</b></td><td><b>18·00</b></td></tr><tr><td>Último de bajada</td><td>18·20</td></tr></table>
 <div class="old h3">Con viento fuerte o temporal se suspende el servicio sin previo aviso.</div></div>'''
    return f'''<section class="page p02">
<div class="abs titp sc">Billetes del funicular · recortar por la línea discontinua</div>
{b}{horario}
<div class="abs nota old">Consejo: imprime en cartulina de colores claros y perfora el talón con una aguja. El cobrador corta el talón al subir.</div>
{dirnote(2, "Billetes del Funicular de Artxanda", "Prólogo · uno por investigador · el horario, a la vista")}
</section>'''
CSS = """
.p02 .titp{left:14mm;top:7mm;font-size:10pt;color:var(--sepia)}
.p02 .bil{width:86mm;height:52mm;display:flex;border-radius:1mm;overflow:hidden;box-shadow:inset 0 0 0 .5mm rgba(60,40,20,.35),inset 0 0 0 1.3mm rgba(255,255,255,.35),inset 0 0 0 1.6mm rgba(60,40,20,.3)}
.p02 .talon{width:17mm;border-right:.4mm dashed rgba(60,40,20,.55);display:flex;flex-direction:column;justify-content:center;align-items:center;gap:3mm;padding:2mm 0}
.p02 .t1{font-size:7pt;transform:rotate(-90deg);margin-bottom:3mm}
.p02 .tn{font-size:7pt;transform:rotate(-90deg);white-space:nowrap;margin:5mm 0}
.p02 .t2{font-size:7pt;transform:rotate(-90deg);color:var(--borgona)}
.p02 .cuerpo{flex:1;padding:2.6mm 3mm;display:flex;flex-direction:column;justify-content:space-between;text-align:center}
.p02 .emp{font-size:7.6pt;color:var(--ferro);line-height:1.1}
.p02 .lin{font-size:13pt;white-space:nowrap;letter-spacing:.06em;color:var(--borgona);font-weight:bold}
.p02 .lin span{font-family:"DejaVu";font-size:11pt}
.p02 .cls{font-size:8pt}
.p02 .sello{font-size:12pt;color:#3a2a66;border:.45mm solid #3a2a66;border-radius:1mm;display:inline-block;margin:0 auto;padding:.4mm 2.5mm;transform:rotate(-3deg);opacity:.85}
.p02 .pie{font-size:6.6pt;color:var(--ferro)}
.p02 .hor{width:86mm;height:52mm;background:#f2ead6;padding:3mm 4mm;border:.4mm solid var(--sepia)}
.p02 .h1{font-size:11pt;color:var(--borgona);text-align:center}
.p02 .h2{font-size:7.4pt;text-align:center;color:var(--sepia);margin-bottom:1.4mm}
.p02 .hor table{width:100%;font-size:8.4pt;border-collapse:collapse}
.p02 .hor td{border-bottom:.2mm dotted var(--sepia);padding:1mm 0}
.p02 .hor td:last-child{text-align:right}
.p02 .h3{font-size:7pt;font-style:italic;margin-top:1.4mm;color:var(--ferro)}
.p02 .nota{left:14mm;top:214mm;width:182mm;font-size:8.5pt;color:var(--sepia);font-style:italic}
"""
