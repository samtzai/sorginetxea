from common import dirnote
SELLO = '''<svg width="34mm" height="34mm" viewBox="0 0 100 100"><defs><path id="cs" d="M50,50 m-38,0 a38,38 0 1,1 76,0 a38,38 0 1,1 -76,0"/></defs>
<g fill="none" stroke="#4d3f78" opacity=".78"><circle cx="50" cy="50" r="47" stroke-width="2.2"/><circle cx="50" cy="50" r="30" stroke-width="1.2"/></g>
<text font-family="Old Standard" font-size="8.4" fill="#4d3f78" opacity=".8" letter-spacing="1.2"><textPath href="#cs">NOTARÍA DE D. SABINO DE OLABARRÍA · BILBAO ·</textPath></text>
<g fill="#4d3f78" opacity=".78"><path d="M50 26 l4 9 h9 l-7 6 3 9 -9 -6 -9 6 3 -9 -7 -6 h9z"/><rect x="38" y="55" width="24" height="3"/><rect x="41" y="60" width="18" height="2"/>
<text x="50" y="72" font-family="Old Standard" font-size="7" text-anchor="middle">1920</text></g></svg>'''
SIGNO = '''<svg width="22mm" height="26mm" viewBox="0 0 60 70"><g fill="none" stroke="#2a2018" stroke-width="1.3" stroke-linecap="round">
<path d="M30 6 C10 14 10 34 30 36 C50 38 50 58 30 64"/><path d="M30 6 C50 14 50 34 30 36 C10 38 10 58 30 64"/>
<path d="M8 36 H52"/><circle cx="30" cy="36" r="5"/><path d="M22 66 h16"/><path d="M26 2 l4 4 4 -4"/></g></svg>'''
def html():
    return f'''<section class="page p03">
<div class="bg" style="background-image:url(img/papel_testamento.jpg)"></div>
<div class="cut noscis doc03" style="left:12mm;top:10mm;width:186mm;height:272mm">
 <div class="timbre old"><div>SELLO 4.º</div><div class="pz">3 PESETAS</div><div>AÑO DE 1920</div></div>
 <div class="hdr old"><div class="num">NÚMERO MIL CUATROCIENTOS DOCE</div><div class="tt">TESTAMENTO ABIERTO</div></div>
 <div class="txt old">
 <p>En la casería Goicoechea, término de la anteiglesia de Begoña, provincia de Vizcaya, a dos de noviembre de mil novecientos veinte.</p>
 <p>Ante mí, <b>DON SABINO DE OLABARRÍA Y ECHEVARRÍA</b>, Abogado, Notario del Ilustre Colegio de Burgos, con residencia en la villa de Bilbao, y en presencia de los testigos idóneos que al final se expresarán,</p>
 <p><b>COMPARECE:</b> Doña <b>MAGDALENA DE GOICOECHEA Y ARTEAGA</b>, de ochenta y dos años de edad, soltera, propietaria, natural y vecina de esta anteiglesia, a quien juzgo, así como los testigos y el facultativo presente, con la capacidad legal necesaria para otorgar este testamento, y</p>
 <p><b>DISPONE:</b></p>
 <p><b>PRIMERA.</b> Encomienda su alma a Dios y quiere ser enterrada en el camposanto de Begoña, con funeral de tercera y responso en su casa.</p>
 <p><b>SEGUNDA.</b> Lega a la Iglesia parroquial de Santa María de Begoña el cofre de nogal sellado que se halla en el arca de su despacho, con la carga de que el señor cura párroco lo abra en la misma casa, la noche de la lectura de este testamento, y no en otro lugar.</p>
 <p><b>TERCERA.</b> Usando de la libertad que el Fuero de Vizcaya concede a los vizcaínos de la tierra llana, instituye heredero universal de la casería Goicoechea, con sus tierras, montes, ganado y piedras, a aquel de sus parientes o allegados que, hallándose en la casa la noche del veintiuno de diciembre siguiente a su fallecimiento, firme ante el notario, antes de que raye el alba, el compromiso de custodiar la casa y sus piedras, no venderla ni enajenarla, ni dejar que se apague su fuego. Si el así instituido vendiere o enajenare la casa o parte de sus tierras, perderá la herencia, que pasará a la parroquia de Begoña.</p>
 <p><b>CUARTA.</b> Aparta de su herencia a los demás parientes con un real y un palmo de tierra, según la costumbre de esta tierra. Si nadie firmare el dicho compromiso antes del alba, pase todo a la Iglesia parroquial de Begoña, con la carga de que el señor cura no consienta que se venda la casa, se derribe ni se cieguen sus piedras.</p>
 <p><b>QUINTA.</b> Lega a su sobrina nieta Doña Carmen Echebarría sus cuadernos, «que ella sabrá leer», y a su criada María Magdalena Arrizabalaga la casita del horno con un palmo de tierra alrededor, «por diez años de fuego».</p>
 <p><b>SEXTA.</b> Ruega a quien herede que, «lo que se ha de cantar, que se cante».</p>
 <p>Así lo otorga y firma, siendo testigos Don Fermín Salaverría y Orueta, médico, que asegura la capacidad de la testadora, Don Patricio Uría, sacristán de Begoña, y Don Pedro Arteche, labrador, vecinos de Bilbao y de Begoña. De todo lo cual, y de quedar extendido este testamento en el presente pliego, yo, el Notario, doy fe.</p>
 </div>
 <div class="firmas">
  <div class="f f1"><span class="firma tremula">Magdalena de Goicoechea</span><small class="old">la otorgante</small></div>
  <div class="f f2"><span class="firma">Fermín Salaverría</span><small class="old">testigo facultativo</small></div>
  <div class="f f3"><span class="firma">Patricio Uría</span><small class="old">testigo</small></div>
  <div class="f f4"><span class="firma">Pedro Arteche</span><small class="old">testigo</small></div>
 </div>
 <div class="antemi"><div class="old am">Ante mí:</div><div class="sg">{SIGNO}</div><div class="firma nf">Sabino de Olabarría</div></div>
 <div class="sello">{SELLO}</div>
 <div class="margen">La otorgante insiste en que la lectura sea en su casa y de noche. Accedo por no contrariarla. — S. de O.</div>
</div>
{dirnote(3, "Testamento de Doña Magdalena (Ayuda 1)", "Acto I · tras la lectura de Don Sabino · la cláusula TERCERA es la que importa")}
</section>'''
CSS = """
.p03 .doc03{outline-color:#b7a98f}
.p03 .timbre{position:absolute;right:4mm;top:3mm;width:28mm;height:30mm;border:.5mm double #6b1e26;color:#6b1e26;text-align:center;font-size:6.6pt;display:flex;flex-direction:column;justify-content:space-around;padding:1.5mm;background:rgba(255,250,240,.4)}
.p03 .timbre .pz{font-size:10pt;font-weight:bold;letter-spacing:.05em}
.p03 .hdr{margin:9mm 36mm 0 18mm;text-align:center}
.p03 .num{font-size:9.6pt;letter-spacing:.14em}
.p03 .tt{font-size:15pt;font-weight:bold;letter-spacing:.28em;margin-top:1.5mm;border-bottom:.3mm solid #2a2018;display:inline-block;padding-bottom:.6mm}
.p03 .txt{margin:6mm 14mm 0 18mm;font-size:9.55pt;line-height:1.36;text-align:justify;color:#221a14;border-left:.25mm solid rgba(107,30,38,.45);padding-left:4mm}
.p03 .txt p{margin:0 0 1.5mm 0;text-indent:6mm}
.p03 .firmas{position:absolute;left:20mm;right:16mm;top:226mm;display:flex;justify-content:space-between}
.p03 .f{display:flex;flex-direction:column;align-items:center;width:38mm}
.p03 .f1{width:46mm}
.p03 .f .firma{font-size:12pt;color:#1e2a52;line-height:1.1;white-space:nowrap}
.p03 .f small{font-size:6.6pt;color:#5d5045;border-top:.2mm solid #5d5045;width:100%;text-align:center;margin-top:.5mm}
.p03 .tremula{display:inline-block;transform:rotate(-2deg) skewX(-6deg);filter:url(#none);letter-spacing:.02em}
.p03 .antemi{position:absolute;left:70mm;top:246mm;display:flex;align-items:center;gap:2mm}
.p03 .am{font-size:8.4pt}
.p03 .nf{font-size:17pt;color:#1e2a52}
.p03 .sello{position:absolute;left:146mm;top:242mm;transform:rotate(-12deg)}
.p03 .margen{position:absolute;left:1.5mm;top:120mm;width:12mm;height:96mm;writing-mode:vertical-rl;transform:rotate(180deg);font-family:"Shadows Two";font-size:9.6pt;color:#5a5a5a;line-height:1.05}
"""
