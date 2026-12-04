from common import dirnote, svg_plano, regla, PLANO_TOP
def html():
    slots = "".join(f'<div class="slot"><span class="o">○</span><span class="l"></span></div>' for _ in range(7))
    return f'''<section class="page p09">
<div class="bg" style="background-image:url(img/papel_vegetal.jpg);opacity:.55"></div>
<div class="cab"><div class="sc t">Caserío Goikoetxea · ladera de Artxanda</div>
<div class="s">Esquema por plantas, de memoria de los que conocen la casa. Escala de mesa: 1 mm del papel = 10 cm de la casa (aprox.).</div></div>
<div class="leyenda"><div class="lt">Notas de los investigadores — lo que hemos encontrado y dónde</div><div class="slots">{slots}</div></div>
{svg_plano()}
{regla(55, PLANO_TOP + 196)}
{dirnote(9, "Plano del caserío para los jugadores (sin piedras)", "Acto I, al llegar · imprimir al 100 %")}
</section>'''
CSS = """
.p09 .cab{position:absolute;left:14mm;right:14mm;top:13mm;border-bottom:.4mm solid var(--borgona);padding-bottom:1.4mm}
.p09 .cab .t{font-size:18pt;color:var(--borgona)}
.p09 .cab .s{font-size:9.4pt;font-style:italic;color:var(--sepia)}
.p09 .leyenda{position:absolute;left:14mm;right:14mm;top:33mm}
.p09 .lt{font-family:"Cormorant SC";font-size:10pt;color:var(--pizarra);letter-spacing:.05em;margin-bottom:1.2mm}
.p09 .slots{display:grid;grid-template-columns:repeat(4,1fr);gap:1.6mm 4mm}
.p09 .slot{display:flex;align-items:flex-end;gap:1.4mm;height:6mm}
.p09 .slot .o{font-family:"DejaVu";font-size:10pt;color:var(--sepia);line-height:1}
.p09 .slot .l{flex:1;border-bottom:.25mm solid #a8957a}
"""
