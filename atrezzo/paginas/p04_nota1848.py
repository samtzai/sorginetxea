from common import dirnote
def html():
    return f'''<section class="page p04">
<div class="cut nota" style="left:16mm;top:14mm;width:178mm;height:262mm">
 <div class="bg" style="background-image:url(img/papel_hilo_1848.jpg)"></div>
 <div class="quem"></div>
 <div class="arch"><div>ARCHIVO PARROQUIAL</div><div class="g">STA. MARÍA DE BEGOÑA</div><div>Libro de Finados · 1848</div></div>
 <div class="lapiz">f.º 112 v.º — suelta</div>
 <div class="fell body">
  <div class="jmj">J. M. J.</div>
  <div class="tit"><i>Nota reservada para el que me suceda en este curato.</i></div>
  <p>En la noche del veintiuno de diciembre de este año de mil ochocientos cuarenta y ocho, fui llamado a la casería de Goicoechea, en el monte de Archanda, a bendecir la casa por el luto de Juana de Goicoechea, que Dios tenga en su gloria, finada el día once de noviembre.</p>
  <p>Llegué pasadas las once, con niebla tan cerrada que el monaguillo hubo de llevarme de la mano. Hallé a las mujeres de la casa, y a la hija de la difunta, Mari Josepa, sentadas a ras del fuego bajo, que en esa casa no se apaga nunca, cantando en vascuence una canción de cuna. <u>No era canción de cuna.</u> Cantaban a las piedras negras que hay en la casa, que son siete, y a cada estrofa iba una de ellas con sal, o con leche, o con pan, o con agua, a una de las piedras. Cuando la hija se abrió la mano con un cuchillo y puso su sangre en la piedra que bajaron del desván, se oyó fuera respirar al monte entero, y vi por la ventana, en la niebla, una figura de mujer tan alta como los castaños, que se inclinaba sobre el tejado como se inclina una madre sobre la cuna.</p>
  <p>Confieso que no tuve valor para interrumpirlo. Recé en silencio hasta el alba.</p>
  <p>Por lo cual dispongo: que <u>no se celebre misa en esa casa</u>, porque allí ya se reza a otra cosa. Pero dispongo también que no se les niegue sacramento ni sepultura, ni se les denuncie, ni se les estorbe; porque he comprendido que lo que hacen no lo hacen para atraer aquello, sino <u>para dormirlo</u>. Y temo, Dios me perdone, que si ese fuego se apagara alguna vez, aquello que vi bajaría a la anteiglesia y a la villa, y no habría agua bendita bastante en todo el Señorío.</p>
  <p class="ora"><i>Ora pro nobis, Sancta Dei Genitrix.</i></p>
  <p class="fecha">Begoña, a veintitrés de diciembre de 1848.</p>
  <div class="firma f1848">José Joaquín de Uribarri</div>
  <div class="cargo"><i>Cura beneficiado de Santa María de Begoña</i></div>
 </div>
 <div class="dorso">No se copie en los libros.</div>
</div>
{dirnote(4, "Nota reservada del archivo de Begoña, 1848 (Ayuda 2)", "Al jugador de Don Mateo antes del Prólogo · doblar en cuatro y meter en el breviario")}
</section>'''
CSS = """
.p04 .nota{overflow:hidden;outline-offset:1.6mm}
.p04 .quem{position:absolute;right:-14mm;top:-14mm;width:42mm;height:42mm;border-radius:50%;background:radial-gradient(circle,#fff 0 46%,rgba(60,30,10,.9) 52%,rgba(120,70,30,.5) 60%,rgba(0,0,0,0) 70%)}
.p04 .arch{position:absolute;left:8mm;top:8mm;border:.5mm solid rgba(77,63,120,.75);color:rgba(77,63,120,.8);font-family:"Old Standard";font-size:6.8pt;text-align:center;padding:1mm 2.4mm;transform:rotate(-4deg);letter-spacing:.06em}
.p04 .arch .g{font-weight:bold;font-size:7.6pt}
.p04 .lapiz{position:absolute;left:52mm;top:10mm;font-family:"Shadows Two";color:#666;font-size:10pt;transform:rotate(-2deg)}
.p04 .body{position:absolute;left:16mm;right:16mm;top:28mm;color:#3b2414;font-size:12.1pt;line-height:1.42;text-align:justify}
.p04 .body p{margin:0 0 2.6mm 0;text-indent:8mm}
.p04 .jmj{text-align:center;font-size:13pt;letter-spacing:.3em;margin-bottom:2mm}
.p04 .tit{text-align:center;font-size:13.6pt;margin-bottom:4mm}
.p04 u{text-decoration-thickness:.25mm;text-underline-offset:.8mm}
.p04 .ora{text-align:center;text-indent:0!important}
.p04 .fecha{text-align:right}
.p04 .f1848{font-size:22pt;color:#3b2414;text-align:right;margin-right:6mm;line-height:1}
.p04 .cargo{text-align:right;font-size:10.5pt}
.p04 .dorso{position:absolute;left:12mm;bottom:9mm;font-family:"IM Fell";font-style:italic;font-size:12pt;color:#22305a;transform:rotate(180deg);opacity:.8}
"""
