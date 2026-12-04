from common import dirnote, svg_signo, regla, PLANO_TOP
def html():
    return f'''<section class="page p06b">
<div class="bg" style="background-image:url(img/papel_vegetal.jpg);opacity:.9"></div>
<div class="memb"><span class="sc">Dr. F. Salaverría</span> · <span class="old">Ercilla, 14 · Bilbao</span></div>
<div class="nota pencil">Palma derecha de D.ª Magdalena — la quemadura, <u>aumentada</u>, de memoria.<br>Siete puntos. Las líneas, hundidas, como de hierro de marcar.</div>
{svg_signo()}
<div class="nota2 pencil">¿Por qué me parece que lo he visto en algún sitio?</div>
{regla(55, PLANO_TOP + 196)}
{dirnote(6, "Croquis de la quemadura, a escala de mesa (pieza 06b)", "Imprimir al 100 % · encaja sobre el plano 09 por las cruces")}
</section>'''
CSS = """
.p06b .memb{position:absolute;left:14mm;top:14mm;color:#2f4f6f;font-size:11pt;border-bottom:.3mm solid #2f4f6f;padding-bottom:1mm;right:14mm}
.p06b .nota{position:absolute;left:16mm;top:26mm;right:16mm;font-size:12pt;line-height:6mm;transform:rotate(-1deg)}
.p06b .nota2{position:absolute;left:18mm;top:232mm;font-size:11pt;transform:rotate(-3deg)}
"""
