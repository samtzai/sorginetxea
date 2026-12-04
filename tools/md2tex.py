#!/usr/bin/env python3
"""Convierte el manuscrito Markdown de Sorgin-etxea en capítulos LaTeX (chapters/*.tex).

Fuente de verdad del texto: 01-guia-guardian.md, 02-ayudas-de-juego.md y los datos de
tools/pjs.py + tools/gen03.py (fichas). Uso:  python3 tools/md2tex.py
"""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
CH = ROOT / "chapters"; CH.mkdir(exist_ok=True)

# ---------------------------------------------------------------- inline
SYM = {"→": r"{\symfont →}", "↓": r"{\symfont ↓}", "↑": r"{\symfont ↑}", "≤": r"{\symfont ≤}", "≈": r"{\symfont ≈}",
       "−": r"{\symfont −}", "✂": r"{\symfont ✂}", "½": r"\nicefrac{1}{2}", "⅕": r"\nicefrac{1}{5}"}

def esc(s):
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in [("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"), ("{", r"\{"), ("}", r"\}"),
                 ("~~", "\x00"), ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")]:
        s = s.replace(a, b)
    return s.replace("\x00", "~~")

def inline(s):
    s = esc(s.strip())
    s = re.sub(r"~~(.+?)~~", r"\\sout{\1}", s)
    s = re.sub(r"\*\*\*(.+?)\*\*\*", r"\\textbf{\\emph{\1}}", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\\emph{\1}", s)
    s = re.sub(r"`(.+?)`", r"\\texttt{\1}", s)
    for k, v in SYM.items(): s = s.replace(k, v)
    s = re.sub(r"(\d) (°C)", r"\1\\,°C", s)
    s = s.replace("  ", " ")
    return s

# ---------------------------------------------------------------- tablas
def split_row(l):
    l = l.strip()
    if l.startswith("|"): l = l[1:]
    if l.endswith("|"): l = l[:-1]
    return [c.strip() for c in l.split("|")]

def plain_len(s):
    return len(re.sub(r"[*_`]", "", s))

def table(lines, boxed=False):
    rows = [split_row(l) for l in lines if not re.match(r"^\s*\|?\s*:?-{3,}", l)]
    head, body = rows[0], rows[1:]
    n = len(head)
    body = [r + [""] * (n - len(r)) for r in body]
    # nanas: estrofa por estrofa
    if head[:3] == ["N.º", "Euskera", "Castellano"]:
        return nanas(body)
    lens = [max([plain_len(head[i])] + [plain_len(r[i]) for r in body]) for i in range(n)]
    avg = [sum(plain_len(r[i]) for r in body) / max(1, len(body)) for i in range(n)]
    allshort = max(lens) <= 14
    spec = []
    xs = []
    for i in range(n):
        if allshort: spec.append("C"); continue
        if lens[i] <= 9: spec.append("c" if i else "l")
        else: spec.append(None); xs.append(i)
    if xs:
        w = {i: max(4.0, avg[i]) ** 0.75 for i in xs}
        tot = sum(w.values())
        for i in xs:
            f = w[i] / tot * len(xs)
            spec[i] = rf">{{\hsize={f:.3f}\hsize\RaggedRight\arraybackslash}}X"
    colspec = "".join(spec)
    hdr = all(not h for h in head[:1]) and False
    out = [r"\begin{tabla}"]
    env = "tabularx" if (boxed or len(body) <= 7) else "xltabular"
    out.append(rf"\begin{{{env}}}{{\linewidth}}{{{colspec}}}")
    out.append(r"\rowcolor{Borgona}" + " & ".join(r"\cab{" + inline(h) + "}" for h in head) + r" \\")
    if env == "xltabular":
        out.append(r"\endfirsthead")
        out.append(r"\rowcolor{Borgona}" + " & ".join(r"\cab{" + inline(h) + "}" for h in head) + r" \\")
        out.append(r"\endhead")
    for r in body:
        out.append(" & ".join(inline(c) for c in r) + r" \\")
    out.append(r"\bottomrule")
    out.append(rf"\end{{{env}}}")
    out.append(r"\end{tabla}")
    return "\n".join(out)

def nanas(body):
    o = [r"\begin{nanas}"]
    for num, eus, cas, aco in body:
        eus = r" \\ ".join(inline(x) for x in eus.split(" / "))
        cas = r" \\ ".join(inline(x) for x in cas.split(" / "))
        o.append(rf"\estrofa{{{inline(num)}}}{{{eus}}}{{{cas}}}{{{inline(aco)}}}")
    o.append(r"\end{nanas}")
    return "\n".join(o)

# ---------------------------------------------------------------- bloques
SKIP_HEAD = ("Plano esquemático",)
IMG_AFTER = {  # encabezado (prefijo) -> imagen
    "Prólogo · El funicular": r"\escena{escena_funicular.jpg}",
    "Acto I · La cena": r"\escena{escena_cena_testamento.jpg}",
    "Pista 2 · La cuadra": r"\escena{escena_sotano_manantial.jpg}",
    "Pista 3 · El desván": r"\escena{escena_desvan_piedra.jpg}",
    "Acto III · La niebla": r"\escena{escena_niebla_retono.jpg}",
    "Don Sabino de Olabarria": r"\retratopnj{retrato_sabino.jpg}{Don Sabino de Olabarria, notario}",
}
PLANO = (r"\begin{figure}[p]\centering{\displayfont\color{Borgona}\normalsize Plano esquemático del caserío Goikoetxea\par}\vspace{2mm}\sorginplano[0.62]{1}\par\vspace{2mm}"
         r"\begin{guardian}[Cómo leer el plano]Esquema por plantas (no a escala arquitectónica): de arriba abajo, desván, planta alta, "
         r"planta baja, zaguán y sótano. Los círculos numerados son las \textbf{siete piedras}; la línea discontinua que las une es "
         r"el \textbf{signo} que Maddalen tiene quemado en la palma. En el atrezzo (piezas 6 y 9) el plano de jugadores y el croquis "
         r"del doctor están impresos a la \textbf{misma escala}: superpuestos al trasluz, los siete puntos caen sobre las siete piedras.\end{guardian}\end{figure}")
SIGNO = (r"\begin{center}\begin{tikzpicture}\node[fill=Papel,draw=Sepia,inner sep=3mm,line width=.4pt]{\sorginsigno[0.38]};\end{tikzpicture}\end{center}")

def convert(md, mode="guardian", skip_sections=()):
    lines = md.splitlines()
    out = []
    i = 0
    para = []
    def flush():
        if para:
            out.append(inline(" ".join(para)) + "\n")
            para.clear()
    while i < len(lines):
        l = lines[i]
        s = l.strip()
        if not s:
            flush(); i += 1; continue
        if s.startswith("```"):
            flush(); j = i + 1
            while not lines[j].strip().startswith("```"): j += 1
            code = "\n".join(lines[i + 1:j])
            out.append(PLANO if "DESVÁN" in code else SIGNO)
            i = j + 1; continue
        if s.startswith("<div"):
            flush()
            cls = re.search(r'class="([^"]+)"', s).group(1)
            if cls == "pagebreak": i += 1; continue
            depth, j = 1, i + 1
            while depth:
                if lines[j].strip().startswith("<div"): depth += 1
                if lines[j].strip().startswith("</div"): depth -= 1
                j += 1
            inner = "\n".join(lines[i + 1:j - 1])
            if cls == "guardian":
                inner = re.sub(r"^\*\*Para el Guardián[^*]*?\.\*\*\s*", "", inner.strip())
                out.append(r"\begin{guardian}" + "\n" + convert(inner, mode, boxed=True) + r"\end{guardian}")
            elif cls.startswith("ayuda"):
                kind = cls.split()[1]
                out.append(rf"\begin{{ayuda{kind}}}" + "\n" + convert(inner, mode, boxed=True) + rf"\end{{ayuda{kind}}}")
            i = j; continue
        if s.startswith("#"):
            flush()
            lvl = len(s) - len(s.lstrip("#")); t = s[lvl:].strip()
            if lvl == 1: i += 1; continue  # las partes las pone main.tex
            if any(t.startswith(k) for k in skip_sections):
                j = i + 1
                while j < len(lines) and not (lines[j].startswith("#") and len(lines[j]) - len(lines[j].lstrip("#")) <= lvl): j += 1
                i = j; continue
            if t in SKIP_HEAD: i += 1; continue
            cmd = {2: "chapter", 3: "section", 4: "subsection", 5: "subsubsection"}[lvl]
            out.append(rf"\{cmd}{{{inline(t)}}}")
            for k, v in IMG_AFTER.items():
                if t.startswith(k): out.append(v)
            i += 1; continue
        if s.startswith("|"):
            flush(); j = i
            while j < len(lines) and lines[j].strip().startswith("|"): j += 1
            out.append(table(lines[i:j], boxed=BOXED[0])); i = j; continue
        if s.startswith(">"):
            flush(); j = i
            while j < len(lines) and lines[j].strip().startswith(">"): j += 1
            inner = "\n".join(re.sub(r"^\s*> ?", "", x) for x in lines[i:j])
            m = re.match(r"\*\*(Para leer en voz alta|Leer en voz alta)\.\*\*\s*", inner)
            g = re.match(r"\*\*Para el Guardián\.\*\*\s*", inner)
            if m:
                out.append(r"\begin{leer}" + convert(inner[m.end():], mode, boxed=True) + r"\end{leer}")
            elif g:
                out.append(r"\begin{guardian}" + convert(inner[g.end():], mode, boxed=True) + r"\end{guardian}")
            else:
                verse = r"\\ ".join(inline(x.rstrip()) for x in inner.splitlines() if x.strip())
                out.append(r"\begin{epigrafe}" + verse + r"\end{epigrafe}")
            i = j; continue
        if re.match(r"^(-|\d+\.)\s", s):
            flush()
            ordered = bool(re.match(r"^\d+\.", s))
            env = "enumerate" if ordered else "itemize"
            out.append(rf"\begin{{{env}}}")
            j = i; sub = False
            while j < len(lines):
                x = lines[j]
                if re.match(r"^(-|\d+\.)\s", x):
                    if sub: out.append(r"\end{itemize}"); sub = False
                    out.append(r"\item " + inline(re.sub(r"^(-|\d+\.)\s", "", x)))
                elif re.match(r"^\s{2,}-\s", x):
                    if not sub: out.append(r"\begin{itemize}"); sub = True
                    out.append(r"\item " + inline(re.sub(r"^\s+-\s", "", x)))
                elif x.strip() and not x.strip().startswith(("|", ">", "#", "<", "```")) and x.startswith(" "):
                    out[-1] += " " + inline(x)
                else:
                    break
                j += 1
            if sub: out.append(r"\end{itemize}")
            out.append(rf"\end{{{env}}}")
            # una lista numerada seguida de un bloque (cita) dentro del mismo ítem: dejamos que siga
            i = j; continue
        if re.match(r"^-{3,}$", s):
            flush(); out.append(r"\separador"); i += 1; continue
        para.append(s); i += 1
    flush()
    return "\n".join(out) + "\n"

BOXED = [False]
_convert = convert
def convert(md, mode="guardian", boxed=False, skip_sections=()):
    prev = BOXED[0]; BOXED[0] = boxed or prev
    try: return _convert(md, mode, skip_sections)
    finally: BOXED[0] = prev

def extract(md, heading):
    """Devuelve la sección que empieza por el encabezado indicado (incluido) hasta el siguiente del mismo nivel."""
    lines = md.splitlines()
    for i, l in enumerate(lines):
        if l.startswith("#") and l.lstrip("#").strip().startswith(heading):
            lvl = len(l) - len(l.lstrip("#")); j = i + 1
            while j < len(lines) and not (lines[j].startswith("#") and len(lines[j]) - len(lines[j].lstrip("#")) <= lvl): j += 1
            return "\n".join(lines[i:j])
    raise KeyError(heading)

# ---------------------------------------------------------------- fichas
from pjs import PJ, check, db, mov, base
from gen03 import NAR
RETRATO = {"Don Mateo de Arana": "mateo", "Luis Goikoetxea-Urrutia": "luis", "Carmen Etxebarria": "carmen",
           "Dr. Fermín Salaverria": "fermin", "Maialen Arrizabalaga": "maialen"}
CHS = ["FUE", "CON", "TAM", "DES", "APA", "INT", "POD", "EDU"]

def ficha(p, jugadores=False):
    n = NAR[p["nombre"]]; c = p["ch"]
    final, ob, so, pb, sp = check(p)
    dbv, corp = db(c["FUE"] + c["TAM"]); m0, m, pen = mov(c, p["edad"])
    pv = (c["CON"] + c["TAM"]) // 10; pm = c["POD"] // 5
    keys = set(final) | {"Esquivar", "Combatir (Pelea)", "Descubrir", "Escuchar", "Mitos de Cthulhu", "Primeros auxilios",
                         "Psicología", "Buscar libros", "Sigilo", "Persuasión"}
    rows = sorted(((k, final.get(k, base(k, c))) for k in keys), key=lambda kv: kv[0].lower())
    o = [rf"\clearpage\fichapj{{{n['num']}}}{{{inline(p['nombre'])}}}{{{p['edad']}}}{{{inline(n['titulo'])}}}"
         rf"{{retrato_{RETRATO[p['nombre']]}.jpg}}{{{inline(p['ocup_regla'])}}}{{{inline(n['nacido'])}}}{{{inline(n['reside'])}}}{{{inline(n['retrato'])}}}"]
    o.append(r"\caracteristicas{" + "&".join(rf"\caja{{{k}}}{{{c[k]}}}{{{c[k]//2} · {c[k]//5}}}" for k in CHS) + "}")
    movsub = inline(f"base {m0}, −{pen} edad") if pen else "base " + str(m0)
    der = [("PV", pv, "(CON+TAM)/10"), ("PM", pm, "POD/5"), ("CORDURA", c["POD"], "máx. 99"), ("SUERTE", p["suerte"], ""),
           ("BD", inline(dbv), "FUE+TAM " + str(c["FUE"] + c["TAM"])), ("CORPUL.", inline(corp), "corpulencia"), ("MOV", m, movsub)]
    o.append(r"\derivados{" + "&".join(rf"\caja[15.6mm]{{{a}}}{{{b}}}{{{d}}}" for a, b, d in der) + "}")
    o.append(rf"\notaheridas{{{(pv + 1) // 2}}}{{{c['POD'] // 5}}}")
    half = (len(rows) + 1) // 2
    o.append(rf"\habilidades{{{so}/{ob}, {inline(p['pts'][0])}}}{{{sp}/{pb}, INT×2}}")
    o.append(r"\begin{tablahab}")
    for k in range(half):
        a = rows[k]; b = rows[k + half] if k + half < len(rows) else None
        la = f"{inline(a[0])} & {a[1]} & {a[1]//2} & {a[1]//5}"
        lb = f"{inline(b[0])} & {b[1]} & {b[1]//2} & {b[1]//5}" if b else " & & & "
        o.append(f"{la} & & {lb} \\\\")
    o.append(r"\end{tablahab}")
    o.append(r"\armas")
    o.append(r"\begin{tabla}\begin{tabularx}{\linewidth}{>{\RaggedRight\arraybackslash}Xcccc}")
    o.append(r"\rowcolor{Borgona}\cab{Arma} & \cab{Daño} & \cab{Alcance} & \cab{Ataques} & \cab{Mun. / Avería} \\")
    for a in n["armas"]:
        o.append(f"{inline(a[0])} & {inline(a[1])} & {inline(a[2])} & {inline(a[3])} & {inline(a[4])} / {inline(a[5])} \\\\")
    o.append(r"\bottomrule\end{tabularx}\end{tabla}")
    equipo, posesiones = n["equipo"], n["posesiones"]
    if jugadores:
        equipo = re.sub(r"\s*\((?:con )?la Ayuda \d(?: dentro)?\)", " (el Guardián te dará el documento)", equipo)
        equipo = re.sub(r"\(Ayuda \d\)", "(el Guardián te dará el documento)", equipo)
        # Sin pistas de los secretos de cada uno: el cuadernillo lo hojea toda la mesa
        equipo = re.sub(r"el precontrato doblado en el bolsillo interior \(el Guardián te dará el documento\)",
                        "unos papeles doblados en el bolsillo interior (el Guardián te los dará)", equipo)
        equipo = equipo.replace("sus notas privadas (el Guardián te dará el documento)", "sus notas privadas (el Guardián te las dará)")
        equipo = equipo.replace("un frasquito de cristal con tierra", "un frasquito de cristal")
        posesiones = posesiones.replace("(dentro guarda la nota de 1848)", "(dentro guarda un papel antiguo que el Guardián te dará)")
    o.append(r"\begingroup\fontsize{8.9}{10.6}\setlist{itemsep=0pt,topsep=2pt}\selectfont\subsection{Trasfondo}" + inline(n["trasfondo"]))
    o.append(r"\begin{itemize}")
    for lab, key in [("Ideología / Creencias", "ideologia"), ("Allegados", "allegados"), ("Lugares significativos", "lugares"),
                     ("Posesiones preciadas", None), ("Rasgos", "rasgos"), ("Por qué sube esta noche", "motivo")]:
        val = posesiones if key is None else n[key]
        o.append(rf"\item \textbf{{{lab}:}} {inline(val)}")
    o.append(r"\end{itemize}")
    o.append(r"\subsection{Lazos con el resto del grupo}\begin{itemize}")
    for l in n["lazos"]: o.append(r"\item " + inline(l))
    o.append(r"\end{itemize}")
    o.append(r"\subsection{Equipo}" + inline(equipo))
    o.append(r"\par\endgroup")
    return "\n".join(o)

def secretos():
    o = [r"\chapter{Hojas de secreto recortables}",
         r"Recorta por la línea de puntos y entrega cada hoja \textbf{en privado} al jugador correspondiente antes del Prólogo. "
         r"En \texttt{atrezzo.pdf} (pieza 10) tienes las mismas hojas en formato tarjeta, con retrato, para imprimir en A4.\par"]
    for p in PJ:
        n = NAR[p["nombre"]]
        o.append(rf"\begin{{secreto}}{{{inline(p['nombre'])}}}\emph{{Solo para tus ojos. Revélalo cuando quieras… o cuando no te quede más remedio.}}")
        o.append(r"\begin{itemize}")
        for x in n["secreto"]: o.append(r"\item " + inline(x))
        o.append(r"\end{itemize}\end{secreto}")
    return "\n".join(o) + "\n"

# ---------------------------------------------------------------- salida
def main():
    g = (ROOT / "01-guia-guardian.md").read_text(encoding="utf-8")
    a = (ROOT / "02-ayudas-de-juego.md").read_text(encoding="utf-8")
    p3 = (ROOT / "03-personajes-pregenerados.md").read_text(encoding="utf-8")
    # Ajuste editorial: la nota del Guardián sobre la quemadura describe el signo del plano vectorial
    a = re.sub(r"El dibujo de la quemadura es el mismo signo.*?entrega la clave B completa\.",
               "El dibujo de la quemadura es el mismo signo de las siete piedras y, a la vez, un esquema de su posición en la casa "
               "(compáralo con el plano del capítulo «El caserío Goikoetxea»): el punto más alto es el desván (7); arriba a la izquierda, "
               "la ventana del dormitorio (5); en la fila central, de izquierda a derecha, el poste maestro (6), el fuego bajo (2), "
               "del que salen casi todas las líneas, y la cuadra (3); abajo, el portal (1) y, en lo más hondo, el manantial (4). "
               "Si un jugador compara el dibujo con el caserío y supera *Descubrir* o INT, entrega la clave B completa. "
               "En el atrezzo, el croquis del doctor (pieza 6) y el plano de jugadores (pieza 9) están a la misma escala: "
               "superpuestos al trasluz, coinciden punto por punto.", a, flags=re.S)
    (CH / "01_guia.tex").write_text(convert(g), encoding="utf-8")
    (CH / "02_ayudas.tex").write_text(convert(a), encoding="utf-8")
    intro3 = p3.split("\n## 1.")[0]
    (CH / "03_pregenerados.tex").write_text(
        r"\chapter{Los cinco investigadores}" + "\n" + convert(intro3.replace("## Tabla de lazos cruzados", "### Tabla de lazos cruzados")) + "\n"
        + "\n".join(ficha(p) for p in PJ) + "\n", encoding="utf-8")
    (CH / "04_secretos.tex").write_text(secretos(), encoding="utf-8")
    # jugadores: Bilbao 1920 + reglas + lazos + fichas (sin spoilers)
    bil = extract(g, "Bilbao en diciembre de 1920")
    reg = extract(g, "Recordatorio de reglas").replace("### Recordatorio", "## Recordatorio")
    reg = re.sub(r"\n- \*\*Suerte:\*\*.*", "\n- **Suerte:** la decide el Guardián cuando el azar manda (quién tiene la leña más cerca, si un farol sigue encendido…).", reg)
    lazos = extract(p3, "Tabla de lazos cruzados").replace("## Tabla", "### Tabla")
    lazos = lazos.split("**Reparto con menos")[0]
    (CH / "j02_bilbao.tex").write_text(convert(bil), encoding="utf-8")
    (CH / "j03_reglas.tex").write_text(convert(reg), encoding="utf-8")
    (CH / "j04_pregenerados.tex").write_text(
        r"\chapter{Los cinco investigadores}" + "\nCinco personas suben esta noche al caserío. Cada una tiene su ficha completa en las páginas siguientes; "
        "lo que tu personaje \\emph{no} quiere contar te lo dará el Guardián en una hoja aparte.\n" + convert(lazos) + "\n"
        + "\n".join(ficha(p, jugadores=True) for p in PJ) + "\n", encoding="utf-8")
    print("capítulos escritos en", CH)

if __name__ == "__main__":
    main()
