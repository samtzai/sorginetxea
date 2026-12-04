from common import dirnote, signo_mini
MEMB = ('<div class="memb"><div class="n sc">Dr. F. Salaverría</div><div class="e">Medicina General · Ercilla, 14 · Bilbao'
        '<br>Consulta de 3 a 6 · Hospital Civil de Basurto</div><div class="rx">℞</div></div>')
H1 = '''<p><b>Dom. 19 dic. 1920.</b> Aviso de la criada (M. Arrizabalaga) a las 7:40 por teléfono. Llego a la casería Goicoechea a las 9:15.</p>
<p><b>Paciente:</b> Dña. Magdalena Goicoechea, 82 a. Hallada muerta en su cama hacia las 7:00. Hora prob. de la muerte: <u>entre las 3:00 y las 4:00</u>.</p>
<p>— <b>Temp. rectal a las 10:00: 36,2 °C.</b> <s>Error del termómetro</s> Repetida con el 2.º termómetro: <b>36,0 °C.</b> Habitación a unos 8 °C. A 6 h de la muerte debería estar muy por debajo. <u>No se explica.</u></p>
<p>— <b>Rigidez cadavérica: ausente.</b> Livideces: <b>ausentes.</b> Articulaciones blandas, como en un sueño.</p>
<p>— <b>Pupilas</b> dilatadas. El iris, opaco, <s>parece alargado en horizontal</s> — no. Cansancio mío.</p>'''
H2 = '''<div class="mini">{mini}<div class="mn">dibujo aprox., de memoria<br>(aumentado en hoja aparte)</div></div>
<p>— <b>Uñas de ambas manos: tierra negra, muy húmeda</b>, con olor a leche agria y a musgo. <u>No es tierra de la huerta</u> (la de la huerta es arcillosa, rojiza). Guardo muestra en frasco.</p>
<p>— <b>Palma derecha: quemadura de 2.º grado</b>, bordes nítidos, <u>dibujo geométrico</u>: siete puntos unidos por líneas. Como si hubiera apretado algo al rojo. No hay nada caliente en la habitación. El fuego de la cocina está en la planta baja.</p>
<p>— La criada dice que la señora «cantó toda la noche junto al fuego». No da más detalles. Miente o calla.</p>
<p><b>Causa que consigno en el certificado:</b> Parada cardíaca. Senilidad.</p>
<p class="real"><s>Causa real:</s></p>
<div class="pie">Lun. 20. — El frasco con la muestra está tibio. Lo he dejado toda la noche en la ventana de la consulta, a 4 °C. <u>Sigue tibio.</u> — Que Dios me perdone. No: que me perdone la ciencia.</div>'''
def hoja(top, body, folio):
    return (f'<div class="cut bloc h{folio}" style="left:13mm;top:{top}mm;width:184mm;height:133mm">'
            f'<div class="bg" style="background-image:url(img/papel_bloc.jpg)"></div>{MEMB}'
            f'<div class="folio">{folio}</div><div class="tx doc">{body}</div></div>')
def html():
    return f'''<section class="page p06">
{hoja(9, H1, "1")}
{hoja(152, H2.format(mini=signo_mini(24, "#30363f", 2.6)), "2")}
{dirnote(6, "Notas privadas del Dr. Salaverría (Ayuda 4)", "En el maletín del doctor · el croquis aumentado está en la pieza 06b")}
</section>'''
CSS = """
.p06 .bloc{overflow:hidden}
.p06 .memb{position:absolute;left:8mm;right:8mm;top:5mm;border-bottom:.4mm double #2f4f6f;color:#2f4f6f;padding-bottom:1.2mm}
.p06 .memb .n{font-size:15pt;letter-spacing:.08em}
.p06 .memb .e{font-family:"Old Standard";font-size:7.2pt;line-height:1.25;letter-spacing:.03em}
.p06 .memb .rx{position:absolute;right:0;top:0;font:22pt "DejaVu";color:#2f4f6f;opacity:.7}
.p06 .folio{position:absolute;right:9mm;bottom:4mm;font-family:"Old Standard";font-size:7pt;color:#2f4f6f}
.p06 .tx{position:absolute;left:10mm;right:10mm;top:24mm;color:#1f2c4a;font-size:10.4pt;line-height:6.9mm}
.p06 .tx p{margin:0 0 1.2mm 0}
.p06 .tx b{font-weight:normal;color:#0d1630;text-shadow:0 0 .15mm #0d1630}
.p06 .tx u{text-decoration:underline;text-decoration-thickness:.18mm;text-underline-offset:1.6mm}
.p06 .tx s{text-decoration-thickness:.35mm;color:#2a3550}
.p06 .mini{float:right;margin:8mm 0 2mm 4mm;display:flex;flex-direction:column;align-items:center;gap:1mm;transform:rotate(3deg)}
.p06 .mini .mn{text-align:center}
.p06 .mini .mn{font-family:"Shadows Two";font-size:7.4pt;line-height:3.4mm;color:#30363f}
.p06 .real{margin-top:1mm}
.p06 .pie{margin-top:1.6mm;color:#3d1d1d;font-family:"Bad Script";font-size:10pt;line-height:5mm;transform:rotate(-.8deg)}
"""
