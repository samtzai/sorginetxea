from common import dirnote
NOTAS = ["Escrituras → arca del despacho (papá). ¿Llave?",
         "¿Y si la vieja cambió el testamento? → hablar con Olabarría. Ofrecerle algo.",
         "Troncalidad: ¿llamamientos? Landaluze dice que «eso se arregla».",
         "Mercedes <u>NO</u> debe saber nada."]
def html():
    li = "".join(f'<div class="n n{i}">{t}</div>' for i, t in enumerate(NOTAS))
    return f'''<section class="page p07b">
<div class="cut pliego" style="left:15mm;top:12mm;width:180mm;height:265mm">
 <div class="bg" style="background-image:url(img/papel_timbrado.jpg);transform:scaleX(-1)"></div>
 <div class="pliegue v"></div><div class="pliegue h"></div>
 <div class="pencil notas">{li}</div>
 <div class="cuentas pencil">25.000<br>− 18.400 (Naviera Ugalde)<br>− 4.000 (Sr. Arrúe)<br><span class="tot">2.600 → ¿?</span></div>
 <div class="hora pencil">22-XII · <u>12 h</u> · Bidebarrieta</div>
</div>
{dirnote(7, "Precontrato de Luis, reverso con anotaciones a lápiz (Ayuda 5)", "Imprimir a doble cara con la pieza 07 o pegarlas dorso con dorso")}
</section>'''
CSS = """
.p07b .pliego{overflow:hidden}
.p07b .pliegue{position:absolute;background:rgba(80,60,40,.18)}
.p07b .pliegue.v{left:50%;top:0;bottom:0;width:.4mm}.p07b .pliegue.h{top:50%;left:0;right:0;height:.4mm}
.p07b .notas{position:absolute;left:18mm;top:24mm;width:120mm;font-size:14pt;line-height:9mm;color:#3e3e3e}
.p07b .n{margin-bottom:5mm}
.p07b .n0{transform:rotate(-2deg)}.p07b .n1{transform:rotate(1deg);margin-left:6mm}.p07b .n2{transform:rotate(-1deg)}
.p07b .n3{transform:rotate(-4deg);font-size:17pt;margin-left:20mm;margin-top:8mm}
.p07b .cuentas{position:absolute;right:18mm;bottom:36mm;font-size:12pt;line-height:6.6mm;text-align:right;color:#4a4a4a;transform:rotate(3deg)}
.p07b .tot{border-top:.3mm solid #555;display:inline-block;padding-top:.5mm}
.p07b .hora{position:absolute;left:24mm;bottom:40mm;font-size:13pt;color:#4a4a4a;transform:rotate(-6deg);border:.3mm solid #777;border-radius:50%;padding:3mm 6mm}
"""
