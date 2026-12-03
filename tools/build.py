import markdown, re, pathlib
from weasyprint import HTML, CSS
D=pathlib.Path(__file__).resolve().parent.parent
portada = """# Sorgin-etxea: la herencia de Artxanda

*Una aventura para* La Llamada de Cthulhu *(7.ª edición) · Bilbao, 21 de diciembre de 1920*

**3–5 investigadores pregenerados · 1 sesión larga (4–5 h) o 2 sesiones (2,5 h)**

> *Lo, lo, lo, haurtxo ederra,*  
> *lo, lo, lo, laino artean;*  
> *Andrea dator menditik behera,*  
> *lo egizu amaren altzoan.*

**Contenido**

1. Guía del Guardián: resumen, tono y ritmo · Bilbao en diciembre de 1920 · La verdad de los hechos · El caserío Goikoetxea · Guion escena por escena · PNJs y bestiario
2. Ayudas de juego (5 documentos)
3. Personajes pregenerados (5 fichas completas y hojas de secreto)

*Borrador de trabajo para Artzai · diciembre de 2026*
"""
parts=[portada]+[(D/f).read_text() for f in ["01-guia-guardian.md","02-ayudas-de-juego.md","03-personajes-pregenerados.md"]]
full="\n\n<div class=\"pagebreak\"></div>\n\n".join(parts)
(D/"sorgin-etxea-completa.md").write_text(full)
html=markdown.markdown(full, extensions=["tables","md_in_html","fenced_code","sane_lists"])
html=html.replace("<h1>Sorgin-etxea: la herencia de Artxanda</h1>","<h1 class='titulo'>Sorgin-etxea: la herencia de Artxanda</h1>",1)
F="/workspace/texlive/current/texmf-dist/fonts/opentype/public/tex-gyre/texgyrepagella-"
css=f"""
@font-face {{font-family:Pag; src:url(file://{F}regular.otf);}}
@font-face {{font-family:Pag; font-weight:bold; src:url(file://{F}bold.otf);}}
@font-face {{font-family:Pag; font-style:italic; src:url(file://{F}italic.otf);}}
@font-face {{font-family:Pag; font-weight:bold; font-style:italic; src:url(file://{F}bolditalic.otf);}}
@page {{ size:A4; margin:2cm 1.9cm 2.2cm 1.9cm;
  @bottom-center {{ content: counter(page); font-family:'TeX Gyre Pagella'; font-size:9pt; color:#555; }}
  @top-right {{ content: "Sorgin-etxea · La Llamada de Cthulhu 7.ª ed."; font-family:'TeX Gyre Pagella'; font-size:8pt; color:#888; font-style:italic; }} }}
@page :first {{ @top-right {{content:none}} @bottom-center {{content:none}} }}
body {{ font-family: 'TeX Gyre Pagella', 'DejaVu Serif', 'DejaVu Sans', serif; font-size:10.3pt; line-height:1.38; color:#1d1b18; text-align:justify; hyphens:auto; }}
h1 {{ font-size:22pt; color:#5a1a14; border-bottom:2px solid #5a1a14; padding-bottom:4pt; margin-top:0; page-break-after:avoid; }}
h1.titulo {{ font-size:34pt; text-align:center; border:none; margin-top:5cm; }}
h2 {{ font-size:15pt; color:#5a1a14; margin-top:16pt; page-break-after:avoid; border-bottom:0.6pt solid #c9a78f; }}
h3 {{ font-size:12.5pt; color:#3c2a20; margin-top:12pt; page-break-after:avoid; }}
h4 {{ font-size:11pt; color:#3c2a20; margin-top:10pt; page-break-after:avoid; }}
table {{ hyphens:manual; border-collapse:collapse; width:100%; margin:6pt 0 9pt; font-size:8.8pt; text-align:left; page-break-inside:auto; }}
th {{ hyphens:manual; background:#5a1a14; color:#fff; padding:3pt 4pt; }}
td {{ border-bottom:0.4pt solid #d8c8bb; padding:2.5pt 4pt; vertical-align:top; }}
tr:nth-child(even) td {{ background:#f7f1ea; }}
tr {{ page-break-inside:avoid; }}
blockquote {{ background:#f3ebe0; border-left:4pt solid #8a3a2a; margin:8pt 0; padding:6pt 10pt; page-break-inside:avoid; }}
pre {{ font-family:'DejaVu Sans Mono', monospace; font-size:7.1pt; line-height:1.2; background:#faf7f2; border:0.5pt solid #ccb; padding:6pt; page-break-inside:avoid; white-space:pre; text-align:left; }}
code {{ font-family:'DejaVu Sans Mono', monospace; font-size:8.5pt; }}
.pagebreak {{ page-break-after:always; }}
.ayuda {{ background:#f6efdf; border:1pt solid #9c8455; padding:12pt 16pt; margin:8pt 0; box-shadow: none; }}
.documento {{ font-size:10pt; }}
.cuaderno table {{ font-size:8.4pt; }}
.notas {{ font-size:10pt; }}
.guardian {{ border:1pt dashed #5a1a14; background:#fff; padding:8pt 12pt; margin:10pt 0; font-size:9.5pt; }}
.secreto {{ border:1pt dashed #444; padding:4pt 12pt 8pt; margin:14pt 0; page-break-inside:avoid; font-size:9.8pt; }}
ul, ol {{ margin-top:3pt; }} li {{ margin-bottom:2pt; }}
"""
doc="<html lang='es'><head><meta charset='utf-8'><title>Sorgin-etxea</title></head><body>"+html+"</body></html>"
(D/"tools"/"preview.html").write_text(doc)
HTML(string=doc, base_url=str(D)).write_pdf(D/"sorgin-etxea-borrador.pdf", stylesheets=[CSS(string=css)])
print("pdf ok")
