from common import dirnote, signo_mini
PIEZAS = [
 ("01", "Portada y guía de entrega", "Esta hoja. Solo para el Guardián.", "—"),
 ("02", "Cinco billetes del funicular", "Prólogo, en la estación de Castaños: uno por investigador.", "Cartulina 160–200 g"),
 ("03", "Testamento de Doña Magdalena (Ayuda 1)", "Acto I, cuando Don Sabino termina de leer.", "Papel crema 90–120 g"),
 ("04", "Nota reservada de Begoña, 1848 (Ayuda 2)", "Antes del Prólogo, al jugador de Don Mateo (va en su breviario).", "Papel crema, doblar en cuatro"),
 ("05", "Hoja del cuaderno: las nanas (Ayuda 3) + traducción", "Acto II, en el arca del despacho. La traducción, solo con éxito en Euskera.", "Papel normal; rasgar el borde"),
 ("06", "Notas clínicas del Dr. Salaverria (Ayuda 4) + croquis", "Antes del Prólogo, al jugador del doctor. El croquis, en papel vegetal si puedes.", "Papel vegetal / fino 60–80 g"),
 ("07", "Precontrato privado de Luis (Ayuda 5)", "Antes del Prólogo, al jugador de Luis. Imprimir a doble cara.", "Papel 90 g, doble cara"),
 ("08", "Recorte de prensa del 21-XII-1920", "Prólogo: alguien ha olvidado el periódico en el banco del vagón.", "Papel reciclado o normal"),
 ("09", "Plano del caserío para jugadores", "Acto I, al llegar a la casa. Sin piedras: las marcan ellos.", "Papel normal, al 100 %"),
 ("10", "Tarjetas de secreto + objetos personales", "Antes del Prólogo, en privado, a cada jugador.", "Cartulina 200 g"),
 ("11", "Marcador del fuego bajo + siete piedras", "En la mesa desde el apagón (21:40).", "Cartulina 200–300 g"),
]
def html():
    filas = "".join(f'<tr><td class="n">{n}</td><td><b>{t}</b></td><td>{c}</td><td class="pap">{p}</td></tr>' for n, t, c, p in PIEZAS)
    return f'''<section class="page p01">
<div class="abs hero"><img src="img/portada_mini.jpg"></div>
<div class="abs tit">
 <div class="sc pre">La Llamada de Cthulhu · 7.ª edición · Bilbao 1920</div>
 <div class="fellsc">Sorgin-etxea</div>
 <div class="fell sub"><i>la herencia de Artxanda</i></div>
 <div class="sc pk">Paquete de atrezzo imprimible · A4</div>
 <div class="sig">{signo_mini(16, "#6b1e26", 3.2)}</div>
</div>
<div class="abs guia">
 <h2 class="sc">Guía de entrega para el Guardián</h2>
 <table><tr><th>N.º</th><th>Pieza</th><th>Cuándo darla</th><th>Papel</th></tr>{filas}</table>
 <div class="consejos">
  <p><b>Sin spoilers dentro de las líneas de corte.</b> Todo lo que va dentro del marco discontinuo ✂ lo pueden ver los jugadores; las notas para ti están siempre fuera, en el pie de cada página (<span class="sc">Atrezzo nn</span>).</p>
  <p><b>Imprime al 100 %</b> («tamaño real», sin «ajustar a la página»). Las piezas 06 (croquis) y 09 (plano) comparten escala y posición en la hoja: superpuestas al trasluz o sobre una ventana, los siete puntos de la quemadura caen exactamente sobre las siete piedras de la casa. Cada una lleva una regla de control de 100 mm y cuatro cruces de registro.</p>
  <p><b>Envejecer el papel:</b> café frío con una brocha, secar al aire y planchar entre dos hojas. Para la nota de 1848, quema con cuidado una esquina; para la hoja del cuaderno, rasga el margen izquierdo.</p>
 </div>
</div>
{dirnote(1, "Portada y guía de entrega", "Solo para el Guardián · no repartir")}
</section>'''
CSS = """
.p01 .hero{left:0;top:0;width:78mm;height:110mm;overflow:hidden}
.p01 .hero img{width:100%;height:100%;object-fit:cover}
.p01 .tit{left:86mm;top:14mm;width:114mm}
.p01 .pre{font-size:9pt;color:var(--sepia)}
.p01 .fellsc{font-family:"IM Fell SC";font-size:40pt;color:var(--borgona);line-height:1.05;margin-top:3mm}
.p01 .sub{font-size:17pt;color:var(--pizarra);margin-top:1mm}
.p01 .pk{font-size:11pt;color:var(--tinta);margin-top:7mm;border-top:.3mm solid var(--sepia);border-bottom:.3mm solid var(--sepia);padding:1.6mm 0;display:inline-block}
.p01 .sig{margin-top:7mm}
.p01 .guia{left:12mm;right:12mm;top:118mm}
.p01 h2{font-size:14pt;color:var(--borgona);margin:0 0 2mm 0;font-weight:normal}
.p01 table{width:100%;border-collapse:collapse;font-size:9pt}
.p01 th{background:var(--borgona);color:#fff;font-family:"Cormorant SC";font-weight:normal;letter-spacing:.06em;text-align:left;padding:1mm 1.6mm}
.p01 td{padding:1.05mm 1.6mm;border-bottom:.2mm solid #d8cbb4;vertical-align:top}
.p01 tr:nth-child(even) td{background:#f6f1e7}
.p01 td.n{font-weight:bold;color:var(--borgona);width:9mm}
.p01 td.pap{color:var(--sepia);font-style:italic;width:42mm}
.p01 .consejos{margin-top:3.5mm;font-size:9pt;line-height:1.3;columns:2;column-gap:7mm}
.p01 .consejos p{margin:0 0 1.6mm 0}
"""
