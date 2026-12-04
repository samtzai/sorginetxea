from common import dirnote
def html():
    return f'''<section class="page p07">
<div class="cut pliego" style="left:15mm;top:12mm;width:180mm;height:265mm">
 <div class="bg" style="background-image:url(img/papel_timbrado.jpg)"></div>
 <div class="timbre"><div class="t1">TIMBRE DEL ESTADO</div><div class="t2">CLASE 8.ª</div><div class="t3">3 PTAS.</div><div class="t1">1920</div></div>
 <div class="serie">Serie B · N.º 0.418.227</div>
 <div class="type tx">
  <div class="h">DOCUMENTO PRIVADO DE PROMESA DE COMPRAVENTA</div>
  <p>En Bilbao, a uno de diciembre de mil novecientos veinte.</p>
  <p class="s">REUNIDOS:</p>
  <p>De una parte, DON LUIS GOICOECHEA Y URRUTIA, mayor de edad, casado, del comercio, vecino de esta villa, con domicilio en la Gran Vía, número 23, principal, quien interviene <u>en concepto de heredero presunto y único</u> de su tía Doña Magdalena de Goicoechea y Arteaga.</p>
  <p>De otra, DON TEODORO LANDALUZE Y BASTERRA, mayor de edad, vecino de esta villa, quien interviene en nombre y representación de la SOCIEDAD URBANIZADORA DE ARCHANDA, S. A. (en constitución).</p>
  <p class="s">EXPONEN:</p>
  <p>Que el señor Goicoechea manifiesta ser dueño, <u>o haber de serlo en breve por título de herencia</u>, de la casería denominada «Goicoechea», sita en el monte de Archanda, término de Begoña, con su casa, cuadra, horno, manantial y unas catorce hectáreas de prado, monte y castañal.</p>
  <p class="s">ESTIPULACIONES:</p>
  <p><b>1.ª</b> Don Luis Goicoechea promete vender, y la Sociedad comprar, dicha casería, libre de cargas, por precio de TRESCIENTAS OCHENTA MIL PESETAS (380.000 ptas.).</p>
  <p><b>2.ª</b> En este acto el vendedor recibe, en concepto de señal y arras, la cantidad de VEINTICINCO MIL PESETAS (25.000 ptas.), de cuyo recibo da carta de pago.</p>
  <p><b>3.ª</b> La escritura pública de compraventa se otorgará <span class="rojo">antes de las doce horas del día veintidós de diciembre de mil novecientos veinte</span>, en la notaría de Don Ignacio de Zabala, calle Bidebarrieta, de esta villa, debiendo el vendedor aportar los títulos de propiedad.</p>
  <p><b>4.ª</b> El vendedor garantiza que la finca queda libre de toda carga, servidumbre, uso o costumbre, y que la Sociedad podrá derribar la casa y sus muros, piedras y edificaciones para la construcción de la CIUDAD JARDÍN DE ARCHANDA, así como canalizar las aguas del manantial para el abastecimiento de los nuevos hotelitos.</p>
  <p><b>5.ª</b> Si por cualquier causa imputable al vendedor no se otorgase la escritura en el plazo señalado, devolverá la señal duplicada (50.000 ptas.), sin perjuicio de las acciones civiles y criminales que a la Sociedad correspondan.</p>
  <p>Y en prueba de conformidad, firman por duplicado en el lugar y fecha indicados.</p>
 </div>
 <div class="fir f1"><div class="firma">Luis Goicoechea</div><div class="cl">El vendedor</div></div>
 <div class="fir f2"><div class="firma g">T. Landaluze</div><div class="cl">Por la Sociedad</div></div>
 <div class="sello"><svg viewBox="0 0 60 36" width="40mm" height="24mm"><rect x="1" y="1" width="58" height="34" rx="3" fill="none" stroke="#3a4e7a" stroke-width="1.1"/><rect x="3.4" y="3.4" width="53.2" height="29.2" rx="2" fill="none" stroke="#3a4e7a" stroke-width=".4"/><text x="30" y="12" font-size="4.4" text-anchor="middle" fill="#3a4e7a" font-family="Old Standard" letter-spacing=".3">SOCIEDAD URBANIZADORA</text><text x="30" y="20.5" font-size="6.6" text-anchor="middle" fill="#3a4e7a" font-family="Old Standard" font-weight="bold">DE ARCHANDA</text><text x="30" y="28" font-size="3.6" text-anchor="middle" fill="#3a4e7a" font-family="Old Standard">S. A. · (en constitución) · BILBAO</text></svg></div>
 <div class="mancha"></div>
</div>
{dirnote(7, "Precontrato de Luis, anverso (Ayuda 5)", "En el bolsillo interior de Luis · doblar en cuatro y arrugar un poco")}
</section>'''
CSS = """
.p07 .pliego{overflow:hidden}
.p07 .timbre{position:absolute;left:10mm;top:9mm;width:26mm;height:31mm;border:.6mm solid #6b4a2a;outline:.25mm solid #6b4a2a;outline-offset:.8mm;color:#6b4a2a;text-align:center;font-family:"Old Standard";padding-top:2mm;background:rgba(214,190,140,.35)}
.p07 .timbre .t1{font-size:5.4pt;letter-spacing:.05em}.p07 .timbre .t2{font-size:8pt;margin:1mm 0}.p07 .timbre .t3{font-size:13pt;font-weight:bold;margin:1.6mm 0}
.p07 .serie{position:absolute;right:12mm;top:12mm;font-family:"Old Standard";font-size:8pt;color:#6b4a2a}
.p07 .tx{position:absolute;left:16mm;right:14mm;top:46mm;font-size:9.1pt;line-height:1.42;color:#1d1d24;text-align:justify}
.p07 .tx p{margin:0 0 1.7mm 0}
.p07 .h{text-align:center;font-size:11.4pt;letter-spacing:.05em;margin-bottom:4mm;text-decoration:underline}
.p07 .s{letter-spacing:.12em;margin-top:2.4mm!important}
.p07 .tx b{font-weight:normal}
.p07 .tx u{text-decoration-thickness:.15mm}
.p07 .rojo{color:#7a1c1c}
.p07 .fir{position:absolute;bottom:20mm;text-align:center;width:60mm}
.p07 .f1{left:18mm}.p07 .f2{left:104mm}
.p07 .fir .firma{font-size:20pt;color:#1e2a52;line-height:1;transform:rotate(-3deg)}
.p07 .fir .firma.g{font-family:"Great Vibes";font-size:22pt;color:#2b2420}
.p07 .fir .cl{font-family:"Special Elite";font-size:8pt;border-top:.25mm solid #333;margin-top:1mm;padding-top:.6mm}
.p07 .sello{position:absolute;left:118mm;bottom:12mm;transform:rotate(-9deg);opacity:.78}
.p07 .mancha{position:absolute;right:16mm;top:130mm;width:30mm;height:30mm;border-radius:50%;border:2.2mm solid rgba(120,80,40,.12);filter:blur(.5mm)}
"""
