from common import dirnote, signo_mini
from paginas.p10_secretos import pagina
def html():
    obj = '''
<div class="cut tarjeta luis" style="left:112mm;top:12mm;width:85mm;height:52mm"><div class="bg" style="background-image:url(img/cartulina.jpg)"></div>
 <div class="nm">Luis Goicoechea y Urrutia</div><div class="ac">Fletes · Seguros marítimos · Consignaciones</div>
 <div class="dir">Gran Vía, 23, principal · Bilbao<br>Teléfono 2.817 · Telegramas: GOIFLET</div><div class="esq">Bolsa de Bilbao</div></div>
<div class="cut tarjeta med" style="left:112mm;top:72mm;width:85mm;height:52mm"><div class="bg" style="background-image:url(img/cartulina.jpg)"></div>
 <div class="nm">Dr. Fermín Salaverría y Orueta</div><div class="ac">Médico-cirujano · Medicina general y de niños</div>
 <div class="dir">Ercilla, 14, 1.º · Bilbao · Consulta de 3 a 6<br>Hospital Civil de Basurto · Teléfono 1.533</div>
 <div class="lap pencil">Lun. 20 — que me llamen si sube la fiebre.</div></div>
<div class="cut estampa" style="left:112mm;top:134mm;width:56mm;height:86mm"><div class="ei"><img src="img/estampa_begona.jpg"></div>
 <div class="et fell"><i>Ntra. Sra. de Begoña</i></div><div class="es">«Amatxu, ruega por nosotros»</div><div class="ep">Recuerdo de la Basílica · 1920</div></div>
<div class="cut estampa dorso" style="left:172mm;top:134mm;width:26mm;height:86mm"><div class="dt">Breviario de D. Mateo de Arana<br>Pbro. · Begoña</div><div class="sello">PARROQUIA DE<br>STA. M.ª DE<br>BEGOÑA</div></div>
<div class="cut pase" style="left:12mm;top:160mm;width:92mm;height:60mm"><div class="bg" style="background-image:url(img/papel_bloc.jpg)"></div>
 <div class="ph"><img src="img/retrato_carmen.jpg"></div>
 <div class="pt"><div class="m fraktur">El Eco del Nervión</div><div class="k">PASE DE COLABORADORA · 1920</div>
 <div class="r">Nombre: <b>D.ª Carmen Echebarría</b></div><div class="r">Firma en el diario: <b>«Itsasne»</b></div><div class="r">Sección: <b>Crónica de costumbres</b></div>
 <div class="r">N.º 0137 · Válido hasta 31-XII-1920</div><div class="fi">El Director</div></div></div>
<div class="cut llave" style="left:12mm;top:228mm;width:92mm;height:46mm">
 <svg viewBox="0 0 92 46" width="92mm" height="46mm"><defs><radialGradient id="lat" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#ecd28a"/><stop offset=".6" stop-color="#b98d3c"/><stop offset="1" stop-color="#7a5a22"/></radialGradient></defs>
 <path d="M8 6 H74 L88 23 L74 40 H8 Q4 40 4 36 V10 Q4 6 8 6 Z" fill="url(#lat)" stroke="#5b4218" stroke-width=".8"/>
 <circle cx="78" cy="23" r="3.4" fill="#fff" stroke="#5b4218" stroke-width=".8"/>
 <text x="38" y="21" font-family="Old Standard" font-size="11" font-weight="bold" text-anchor="middle" fill="#4a3412" letter-spacing="1.2">GANBARA</text>
 <text x="38" y="31" font-family="Old Standard" font-size="5" text-anchor="middle" fill="#4a3412" letter-spacing=".6">DESVÁN · NO ABRIR</text>
 <path d="M10 10 L16 10 M10 36 L16 36" stroke="#5b4218" stroke-width=".5"/></svg></div>
'''
    return f'''<section class="page p10b">
{pagina([4])}
{obj}
{dirnote(10, "Carta de secreto 5 y objetos personales", "Tarjetas: Luis y el doctor · estampa: Don Mateo · pase: Carmen · chapa de la llave: Maialen")}
</section>'''
CSS = """
.p10b .tarjeta{overflow:hidden;text-align:center;color:#2b2420}
.p10b .tarjeta .nm{position:relative;font-family:"Petit Formal";font-size:12.4pt;margin-top:11mm}
.p10b .tarjeta .ac{position:relative;font-family:"Old Standard";font-size:7.2pt;letter-spacing:.08em;margin-top:1.4mm;text-transform:uppercase}
.p10b .tarjeta .dir{position:absolute;left:4mm;right:4mm;bottom:5mm;font-family:"Old Standard";font-size:7pt;line-height:1.3}
.p10b .tarjeta .esq{position:absolute;left:4mm;top:3mm;font-family:"Old Standard";font-size:6pt;font-style:italic}
.p10b .tarjeta .lap{position:absolute;left:6mm;right:4mm;top:25mm;font-size:10pt;transform:rotate(-3deg);color:#444}
.p10b .estampa{background:#f7f1e3;border:.25mm solid #b8a789}
.p10b .estampa .ei{position:absolute;left:3mm;right:3mm;top:3mm;height:58mm;overflow:hidden;border:.5mm solid #a8712a}
.p10b .estampa .ei img{width:100%;height:100%;object-fit:cover;}
.p10b .estampa .et{position:absolute;left:0;right:0;top:63.5mm;text-align:center;font-size:12pt;color:#6b1e26}
.p10b .estampa .es{position:absolute;left:0;right:0;top:70mm;text-align:center;font-size:8pt;font-style:italic}
.p10b .estampa .ep{position:absolute;left:0;right:0;bottom:3mm;text-align:center;font-family:"Old Standard";font-size:6pt;letter-spacing:.1em}
.p10b .estampa.dorso .dt{position:absolute;left:2mm;right:2mm;top:8mm;font-family:"Bad Script";font-size:8pt;line-height:1.3;color:#22305a;text-align:center}
.p10b .estampa.dorso .sello{position:absolute;left:2mm;right:2mm;top:46mm;border:.5mm solid rgba(77,63,120,.75);border-radius:50%;height:20mm;display:flex;align-items:center;justify-content:center;text-align:center;font-family:"Old Standard";font-size:5.4pt;line-height:1.2;color:rgba(77,63,120,.85);transform:rotate(-12deg)}
.p10b .pase{overflow:hidden;border:.4mm solid #38444c}
.p10b .pase .ph{position:absolute;left:5mm;top:7mm;width:24mm;height:32mm;border:.3mm solid #333}
.p10b .pase .ph img{width:100%;height:100%;object-fit:cover;filter:grayscale(.9) contrast(1.05)}
.p10b .pase .pt{position:absolute;left:33mm;right:4mm;top:4mm;font-family:"Old Standard";font-size:7.6pt;line-height:1.45}
.p10b .pase .m{font-family:"Fraktur";font-size:15pt;line-height:1.1}
.p10b .pase .k{font-size:6.6pt;letter-spacing:.12em;border-bottom:.25mm solid #333;margin-bottom:1.2mm}
.p10b .pase .fi{margin-top:3mm;border-top:.25mm solid #333;width:30mm;text-align:center;font-size:6.4pt}
.p10b .llave{outline-offset:1mm}
"""
