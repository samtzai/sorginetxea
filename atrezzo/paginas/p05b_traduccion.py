from common import dirnote
from paginas.nanas_data import ERREPIKA, ESTROFAS, AZKEN, CABECERA, PIE, ULTIMA
def html():
    est = "".join(f'<div class="e"><b>{i+1}.</b> ' + " / ".join(c) + f'<div class="a">Nota al margen: <i>{a}</i></div></div>'
                  for i, (_, c, _, a) in enumerate(ESTROFAS))
    return f'''<section class="page p05b">
<div class="cut tr" style="left:16mm;top:14mm;width:178mm;height:256mm">
 <div class="sc h">Transcripción y traducción</div>
 <div class="sub">Lo que entiende quien sabe leer el euskera vizcaíno de Maddalen.</div>
 <div class="blk"><div class="t">Encabezamiento</div>«{CABECERA[1]}»</div>
 <div class="blk"><div class="t">Estribillo (entre estrofa y estrofa)</div>{" / ".join(c for _, c in ERREPIKA)}</div>
 <div class="blk"><div class="t">Las siete estrofas</div>{est}</div>
 <div class="blk"><div class="t">Última estrofa, junto al fuego</div>{" / ".join(c for _, c in AZKEN)}</div>
 <div class="blk"><div class="t">Al pie</div>«{PIE[1]}»</div>
 <div class="blk"><div class="t">Última línea (en castellano, letra temblorosa, 18-XII-1920)</div>«{ULTIMA}»</div>
</div>
{dirnote(5, "Traducción de las nanas (pieza 05b)", "Entregar solo con éxito en Otras lenguas (Euskera) o Lengua propia (Euskera)")}
</section>'''
CSS = """
.p05b .tr{background:#fbf8f1;border:.3mm solid #c9bba2;padding:9mm 11mm;font-size:10.6pt;line-height:1.36}
.p05b .h{font-size:17pt;color:var(--borgona);text-align:center}
.p05b .sub{text-align:center;font-style:italic;color:var(--sepia);margin:1mm 0 5mm 0}
.p05b .blk{margin-bottom:4mm}
.p05b .t{font-family:"Cormorant SC";letter-spacing:.06em;color:var(--pizarra);font-size:11pt;border-bottom:.2mm solid #d2c4ab;margin-bottom:1.2mm}
.p05b .e{margin-bottom:1.8mm}
.p05b .a{color:var(--sepia);font-size:9.6pt;margin-left:5mm}
"""
