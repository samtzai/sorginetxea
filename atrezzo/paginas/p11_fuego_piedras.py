from common import dirnote, signo_mini
ESTADOS = [("Vivo", "Su bizia", "Llama alta. La cocina huele a leña de roble y la casa está caliente.", "#c8782a", 4),
           ("Bajo", "Su baxua", "Llamas cortas sobre la piedra del hogar. El frío entra por las rendijas.", "#a8712a", 3),
           ("Brasas", "Txingarrak", "Solo rescoldo rojo. El aliento se ve. La niebla pega en los cristales.", "#7a3a22", 2),
           ("Apagado", "Itzalita", "Ceniza. Nadie quiere decirlo en voz alta.", "#3a3530", 0)]
OFR = [("I", "Gatza", "sal"), ("II", "Egurra", "leña seca"), ("III", "Esnea", "leche"), ("IV", "Ura", "agua fría"),
       ("V", "Argizaria", "vela"), ("VI", "Ogia", "pan y oración"), ("VII", "Odola", "sangre")]
FLAME = ('<svg viewBox="0 0 40 52" width="{w}mm" height="{h}mm"><defs><radialGradient id="fl{k}" cx=".5" cy=".75" r=".7">'
         '<stop offset="0" stop-color="#fff2b0"/><stop offset=".45" stop-color="#f0a83a"/><stop offset="1" stop-color="{c}"/></radialGradient></defs>'
         '<path d="M20 2 C24 14 36 20 34 34 C33 44 27 50 20 50 C12 50 6 44 6 35 C6 26 13 22 14 12 C18 18 18 22 20 26 C22 20 22 10 20 2 Z" fill="url(#fl{k})" stroke="#5b2a12" stroke-width=".8"/></svg>')
def html():
    est = ""
    for i, (n, e, t, c, f) in enumerate(ESTADOS):
        llamas = "".join(FLAME.format(w=5.6, h=7.2, k=f"s{i}{j}", c=c) for j in range(f)) or '<span class="ceniza">· · ·</span>'
        est += (f'<div class="est" style="--c:{c}"><div class="ll">{llamas}</div><div class="n sc">{n}</div>'
                f'<div class="e"><i>{e}</i></div><div class="t">{t}</div><div class="hueco">coloca aquí<br>la llama</div></div>')
        if i < 3: est += '<div class="fl">→</div>'
    fichas_llama = "".join(f'<div class="cut ficha llama" style="left:{14 + k*32}mm;top:96mm">{FLAME.format(w=17, h=22, k=f"t{k}", c="#a8712a")}</div>' for k in range(2))
    piedras = ""
    for k, (r, eus, cas) in enumerate(OFR):
        col, row = k % 2, k // 2
        L, T = 16 + col * 92, 132 + row * 37
        piedras += (f'<div class="cut par" style="left:{L}mm;top:{T}mm">'
                    f'<div class="cara a"><div class="bg" style="background-image:url(img/piedra.jpg);background-position:{k*13}% {k*29}%"></div>'
                    f'<div class="sig">{signo_mini(15, "#cfc6b8", 3.2)}</div><div class="num">{r}</div></div>'
                    f'<div class="pl"></div>'
                    f'<div class="cara b"><div class="of">{eus}</div><div class="oc">{cas}</div><div class="num2">{r}</div></div></div>')
    leyenda = ('<div class="ley"><b>Fichas de piedra.</b> Recorta cada pareja por fuera, dóblala por la línea de puntos y pégala: '
               'una cara es la piedra negra; la otra, la ofrenda ya hecha. Ponlas sobre el plano de jugadores (pieza 09) cuando se encuentren y dales la vuelta al hacer la ofrenda.</div>')
    return f'''<section class="page p11">
<div class="cut track" style="left:12mm;top:12mm;width:186mm;height:76mm">
 <div class="bg" style="background-image:url(img/papel_testamento.jpg)"></div>
 <div class="tt"><span class="sc">Sutondoa</span> · <i>el fuego bajo de la cocina</i></div>
 <div class="ests">{est}</div>
 <div class="pie">Baja un grado cada hora a partir de medianoche si nadie lo atiende. Avivarlo sube un grado: una acción con leña seca (en el portal, bajo los arcos).</div>
</div>
{fichas_llama}
<div class="nota-llama">Ficha de llama: muévela por el marcador.<br>(Dos copias, por si una acaba en la chimenea.)</div>
{piedras}
{leyenda}
{dirnote(11, "Marcador del fuego bajo, ficha de llama y siete fichas de piedra", "En la mesa desde el apagón (21:40) · imprimir en cartulina")}
</section>'''
CSS = """
.p11 .track{overflow:hidden}
.p11 .tt{position:absolute;left:0;right:0;top:4mm;text-align:center;font-size:12pt;color:var(--borgona)}
.p11 .tt .sc{font-size:17pt}
.p11 .ests{position:absolute;left:5mm;right:5mm;top:15mm;display:flex;align-items:stretch;gap:0}
.p11 .est{flex:1;border:.5mm solid var(--c);border-radius:2mm;background:rgba(255,250,240,.55);padding:1.6mm;text-align:center;height:47mm;position:relative}
.p11 .fl{width:6mm;display:flex;align-items:center;justify-content:center;font-family:"DejaVu";color:var(--sepia);font-size:11pt}
.p11 .ll{height:8mm;display:flex;justify-content:center;align-items:flex-end;gap:.4mm}
.p11 .ceniza{color:#777;font-size:10pt;letter-spacing:.2em}
.p11 .est .n{font-size:15pt;color:var(--c);line-height:1.05;margin-top:.6mm}
.p11 .est .e{font-size:8.6pt;color:var(--sepia)}
.p11 .est .t{font-size:7.8pt;line-height:1.22;margin-top:1mm;min-height:12mm}
.p11 .est .hueco{position:absolute;left:50%;bottom:1.8mm;width:15mm;height:9mm;margin-left:-7.5mm;border:.25mm dashed var(--c);border-radius:1.4mm;font-size:5.6pt;line-height:1.15;color:#8a7d6e;display:flex;align-items:center;justify-content:center}
.p11 .pie{position:absolute;left:8mm;right:8mm;bottom:3mm;font-size:8pt;font-style:italic;text-align:center;color:var(--tinta)}
.p11 .ficha.llama{width:26mm;height:26mm;border-radius:50%;outline-offset:1mm;background:radial-gradient(circle,#3b2d22 0,#1d1714 70%);display:flex;align-items:center;justify-content:center}
.p11 .ficha.llama::before{display:none}
.p11 .nota-llama{position:absolute;left:82mm;top:103mm;font-size:8.6pt;font-style:italic;color:var(--sepia)}
.p11 .par{width:62mm;height:30mm;display:flex;outline-offset:1.2mm}
.p11 .cara{position:relative;width:30mm;height:30mm;overflow:hidden;border-radius:1.4mm}
.p11 .cara.a{background:#2a2624}
.p11 .cara .sig{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;opacity:.8;filter:drop-shadow(0 .2mm 0 rgba(0,0,0,.8))}
.p11 .num{position:absolute;right:1.6mm;bottom:1mm;color:#cfc6b8;font-family:"Cormorant SC";font-size:9pt}
.p11 .pl{width:2mm;border-left:.25mm dotted #888;border-right:0;margin-left:1mm}
.p11 .cara.b{background:radial-gradient(circle at 50% 40%,#f3e3bd,#c99a52);color:#3b2414;text-align:center;border:.4mm solid #7a5a22}
.p11 .of{font-family:"Bad Script";font-size:13pt;margin-top:8mm}
.p11 .oc{font-style:italic;font-size:8.4pt}
.p11 .num2{position:absolute;left:1.6mm;top:.6mm;font-family:"Cormorant SC";font-size:8pt;color:#7a5a22}
.p11 .ley{position:absolute;left:108mm;top:243mm;width:88mm;font-size:8.4pt;line-height:1.3;color:var(--tinta)}
"""
