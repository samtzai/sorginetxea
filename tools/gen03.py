from pjs import PJ, check, db, mov, LP, base
NAR = {
"Don Mateo de Arana": dict(
 num=1, titulo="Párroco de Begoña", nacido="Bermeo, 1868", reside="Casa cural de Begoña (anteiglesia de Begoña)",
 retrato="Alto, encorvado, sotana raída por los bajos y manteo empapado; gafas redondas de montura de acero y voz de púlpito que baja a susurro cuando confiesa. Huele a cera y a tabaco de pipa.",
 trasfondo="Hijo de un patrón de bajura de Bermeo, entró en el seminario de Vitoria (Bizkaia pertenece en 1920 a la diócesis de Vitoria) y lleva quince años en Begoña, a la sombra de la basílica de la Amatxu. Es confesor discreto de media burguesía del Ensanche y conoce los pecados, las deudas y los miedos de muchas familias. En otoño de 1918 enterró a cuarenta feligreses en dos semanas de gripe. Desde entonces reza con la misma constancia, pero ya no está seguro de que alguien le escuche.",
 ideologia="«La fe es una lámpara: no ilumina todo el monte, pero basta para no despeñarse». Defiende a la Iglesia frente al materialismo, pero desprecia la superstición y la beatería.",
 allegados="Doña Rosario, su hermana viuda, que le lleva la casa cural; el sacristán Patxi, que le sigue a todas partes.",
 lugares="La sacristía de Begoña y su archivo parroquial; el puerto de Bermeo al amanecer.",
 posesiones="Un breviario heredado de su maestro de seminario, con estampas y notas entre las páginas (dentro guarda la nota de 1848).",
 rasgos="Paciente, irónico, escucha más de lo que habla. Cuando tiene miedo, reza en latín en voz baja sin darse cuenta.",
 motivo="Rezar el responso por Maddalen y abrir el cofre que la difunta legó «para la parroquia de Begoña», tal y como exige el testamento.",
 lazos=["**Carmen:** fue confesor de su madre, ya fallecida; la conoce desde niña y la protege con una ternura un poco paternalista.",
        "**Luis:** sabe por confesión y por rumores de la Sociedad Bilbaína que está lleno de deudas. No puede revelarlo (secreto de confesión), pero le mira de cierta manera.",
        "**Dr. Salaverria:** viejos rivales de tertulia; fe contra ciencia, siempre con respeto. Se cuidaron mutuamente en 1918.",
        "**Maialen:** la conoce de la misa de Begoña; sospecha que sabe mucho más de lo que dice."],
 equipo="Estola morada, agua bendita, crucifijo de plata, rosario, breviario (con la Ayuda 2 dentro), santos óleos, caja de cerillas, linterna de petaca, pipa y tabaco, 15 pesetas.",
 armas=[("Combatir (Pelea)","1D3 + BD","—","1","—","—")],
 secreto=["Hace tres semanas, buscando la partida de bautismo de Maddalen, encontraste en el archivo parroquial de Begoña una **nota reservada de 1848** firmada por tu antecesor, Don José Joaquín de Uribarri. Prohíbe celebrar misa en la casería Goicoechea porque «allí ya se reza a otra cosa». La llevas dentro de tu breviario (**entrega la Ayuda 2 a este jugador**).",
          "En octubre de 1918, tras el entierro número cuarenta, subiste solo a rezar al pórtico de Begoña de madrugada. Pediste una señal y Dios calló. Pero desde la niebla que subía de Artxanda **algo te contestó en euskera**: *«Nik entzuten zaitut»* («Yo sí te oigo»). Nunca se lo has contado a nadie.",
          "**Lo que quieres:** saber qué hay en el cofre antes que nadie, evitar un escándalo que manche a la parroquia y, en el fondo, recuperar la fe… o confirmar que la has perdido.",
          "**Tu baza:** tienes autoridad moral sobre todos los presentes y la Iglesia hereda si nadie firma antes del alba. Eso te convierte en sospechoso para Luis."]),
"Luis Goikoetxea-Urrutia": dict(
 num=2, titulo="Heredero y corredor de fletes (Ensanche)", nacido="Bilbao, 1884", reside="Piso principal en la Gran Vía, Ensanche de Bilbao",
 retrato="Elegante y algo hinchado de cara, bigote recortado, abrigo inglés de pelo de camello, polainas y un alfiler de corbata con una perla. Sonríe demasiado y mira la hora demasiado.",
 trasfondo="Nieto del Goikoetxea que bajó del monte en 1860 con un dinero de origen incierto y lo convirtió en acciones navieras. Educado en Deusto y en Londres, vivió la Gran Guerra como un sueño de oro: fletes, seguros y champán en la Sociedad Bilbaína. En 1919 apostó todo a un flete de carbón desde Cardiff que se hundió con la bajada de los precios de posguerra. Ahora vive de apariencias y de préstamos. Su tía abuela Maddalen era el último cabo suelto del pasado aldeano de la familia, y nunca la quiso visitar.",
 ideologia="«El dinero no tiene patria, pero tiene apellido». Cree en el progreso, la electricidad y los chalets con jardín; el caserío le parece una vergüenza de alpargata y humo.",
 allegados="Su esposa, Mercedes Urquijo, que no sabe nada de la ruina; su hijo Luisito (7 años), al que adora.",
 lugares="Su mesa del Café Iruña; el salón de la Sociedad Bilbaína; el muelle de Uribitarte.",
 posesiones="Un reloj de oro con tapa grabada que fue de su padre; está empeñado en secreto y lo que lleva es una copia.",
 rasgos="Encantador cuando quiere algo, desagradable cuando se siente acorralado. Bebe cuando está nervioso.",
 motivo="Heredar el caserío, conseguir las escrituras y venderlo.",
 lazos=["**Carmen:** la «prima de la rama pobre». Le irrita que escriba en euskera y que defienda «este montón de piedras».",
        "**Maialen:** la trata como «el servicio». Teme que la vieja le haya dejado algo.",
        "**Don Mateo:** sospecha que el cura sabe lo de sus deudas y que quiere la herencia para la Iglesia.",
        "**Dr. Salaverria:** médico de su familia; le debe 400 pesetas de honorarios desde el verano."],
 equipo="Pistola automática FN Browning M1910 de 7,65 mm con cargador lleno (7 balas) y otro de repuesto, encendedor de plata, pitillera, cartera con 230 pesetas, un frasco de coñac, el precontrato doblado en el bolsillo interior (Ayuda 5), guantes de cabritilla.",
 armas=[("Combatir (Pelea)","1D3 + BD","—","1","—","—"),("Pistola FN M1910 7,65 mm (Arma corta)","1D8","15 m","1 (3)","7","100")],
 secreto=["**Estás arruinado.** El flete de 1919 te dejó con deudas de más de 60.000 pesetas. Para tapar el agujero firmaste el 1 de diciembre un **precontrato privado de venta del caserío** con la Sociedad Urbanizadora de Archanda y cobraste 25.000 pesetas de señal… vendiendo algo que todavía no era tuyo (**entrega la Ayuda 5 a este jugador**).",
          "Si el **22 de diciembre a mediodía** no entregas las escrituras en la notaría de la calle Bidebarrieta, tendrás que devolver el doble de la señal (50.000 pesetas que no tienes) y el comprador presentará una querella por estafa. Eso significa la cárcel y la deshonra de Mercedes y de Luisito.",
          "Sabes por tu padre que las escrituras originales están en el arca del despacho de Maddalen, en la planta alta.",
          "**Lo que quieres:** firmar lo que haga falta, coger las escrituras y bajar a Bilbao en el primer funicular. Si alguien firma la custodia antes que tú, estás perdido.",
          "**Nota para el jugador:** no eres el villano, eres un hombre desesperado. El Guardián puede ofrecerte tratos durante la noche: decide tú cuánto vale tu familia."]),
"Carmen Etxebarria": dict(
 num=3, titulo="Maestra y cronista cultural (Casco Viejo / Deusto)", nacido="Bilbao, 1893", reside="Pisito de alquiler en la calle Somera, Casco Viejo; da clases en una escuela de Deusto",
 retrato="Pelo corto a lo garçon recogido bajo una boina, falda por la pantorrilla, botines embarrados, gafas que se empañan. Lleva siempre un lápiz detrás de la oreja.",
 trasfondo="Nieta de la hermana pobre de Maddalen, la que se casó con un tipógrafo del Casco Viejo. Estudió en la Escuela Normal de Maestras y enseña en Deusto; firma artículos de costumbres en la prensa bilbaína con el seudónimo «Itsasne» y recopila cantos y cuentos viejos de los caseríos, como hacen los folcloristas de la época. Para la familia rica es «la prima rara». Para Maddalen era la única que subía al monte a verla cada mes.",
 ideologia="«Lo que no se escribe, se pierde». Moderna, sufragista de corazón, defiende el euskera y la cultura popular, pero cree que las brujas son un invento de inquisidores aburridos.",
 allegados="Su padre, Andoni, tipógrafo jubilado; su amiga Begoña Larrea, maestra y compañera de piso.",
 lugares="La biblioteca de la Universidad de Deusto; el Arenal un domingo de música; la cocina del caserío Goikoetxea.",
 posesiones="Un cuaderno de hule con los cantos que ha ido recogiendo, entre ellos tres estrofas sueltas de una nana que le cantaba Maddalen.",
 rasgos="Curiosa, tozuda, con mucho humor; se pone en pie cuando discute.",
 motivo="Salvar los cuadernos de cantos y cuentos de Maddalen antes de que Luis lo venda todo.",
 lazos=["**Luis:** rivales desde niños; él la llama «la maestrita». Ella cree que es capaz de cualquier cosa por dinero.",
        "**Maialen:** su aliada natural; la única que la trata como de casa.",
        "**Dr. Salaverria:** la curó de niña de un garrotillo (difteria) que casi la mata. Le tiene un cariño enorme.",
        "**Don Mateo:** confesor de su difunta madre. Ella ya no se confiesa, y él lo sabe."],
 equipo="Cámara Vest Pocket Kodak con un carrete, cuaderno de hule y lápices, linterna eléctrica de petaca, paraguas, un ejemplar de *Euskalzale* atrasado, 18 pesetas.",
 armas=[("Combatir (Pelea)","1D3 + BD","—","1","—","—")],
 secreto=["En el invierno de 1901, con ocho años, enfermaste de garrotillo en el caserío y el Dr. Salaverria, entonces un médico joven, dijo que no pasarías de esa noche. Maddalen te llevó junto al fuego bajo de la cocina y **cantó toda la noche una nana que no has vuelto a oír entera**.",
          "Aquella noche oíste, desde la niebla de fuera, una voz de mujer dulcísima que te llamaba por un nombre que nadie más conoce: ***«Lainotxo, zatoz…»*** («Nieblecita, ven…»). Al amanecer estabas curada. Todavía sueñas con esa voz cada invierno.",
          "Recuerdas a medias la melodía y tres estrofas de la nana (la de la sal en el portal, la del fuego y la de la leche en la cuadra). Si alguien encuentra la letra completa, **tú sabes cantarla**.",
          "**Lo que quieres:** salvar la memoria de la casa y de Maddalen. Y, aunque no lo digas, saber qué te pasó en 1901."]),
"Dr. Fermín Salaverria": dict(
 num=4, titulo="Médico de familia (Basurto / Abando)", nacido="Durango, 1876", reside="Consulta y vivienda en la calle Ercilla, Abando; pasa visita en el Hospital de Basurto",
 retrato="Barba entrecana muy cuidada, chaleco con cadena de reloj, maletín de cuero gastado. Ojeras permanentes desde 1918. Habla despacio y con precisión, como si dictara.",
 trasfondo="Estudió Medicina en Madrid y amplió estudios en París. Positivista convencido, durante la gripe de 1918 dirigió una sala del Hospital de Basurto y vio morir a cientos de personas, entre ellas a su mujer, Pilar. Desde entonces trabaja más que nunca y duerme menos. Es médico de cabecera de los Goikoetxea desde hace veinte años y fue él quien subió al caserío el domingo 19 a certificar la muerte de Maddalen.",
 ideologia="«Todo tiene una causa; si no la encuentro, es que no he mirado bien». Desconfía por igual de los curas, los curanderos y las leyendas del monte.",
 allegados="Su hija Amaia (16 años), interna en un colegio de Durango; su ayudante de consulta, el practicante Ignacio Berrojalbiz.",
 lugares="La sala de San Juan del Hospital de Basurto; la tumba de Pilar en el cementerio de Vista Alegre (Derio).",
 posesiones="El reloj de bolsillo que le regaló Pilar, parado a la hora en que ella murió. No lo ha vuelto a dar cuerda.",
 rasgos="Frío en apariencia, compasivo en el fondo; humor muy seco. Cuando algo no le cuadra, se calla y toma notas.",
 motivo="Acude como testigo médico, a petición del notario, para certificar que Maddalen estaba en su sano juicio cuando cambió el testamento en noviembre.",
 lazos=["**Don Mateo:** viejo adversario de tertulia; se respetan y se ayudaron en 1918.",
        "**Carmen:** la salvó de niña de la difteria… o eso cree. Nunca entendió aquella curación.",
        "**Luis:** médico de su familia; le debe 400 pesetas y le esquiva.",
        "**Maialen:** fue ella quien le avisó de la muerte. Le pareció que la mujer ocultaba algo."],
 equipo="Maletín médico (estetoscopio, termómetro, bisturís, pinzas, vendas, alcohol, yodo, láudano, morfina, jeringuilla, sales aromáticas), una lupa, el certificado de defunción (copia), sus notas privadas (Ayuda 4), un frasquito de cristal con tierra, una linterna de petaca, 60 pesetas.",
 armas=[("Combatir (Pelea)","1D3 + BD","—","1","—","—"),("Bisturí (Combatir (Pelea))","1D4 + BD","—","1","—","—")],
 secreto=["El domingo 19 de diciembre **mentiste en el certificado de defunción**: escribiste «parada cardíaca por senilidad». Omitiste que el cadáver tenía **tierra húmeda y oscura bajo las uñas**, una **quemadura geométrica en la palma derecha** (siete puntos unidos por líneas) y que **seis horas después de morir el cuerpo seguía tibio**, a 36 °C (**entrega la Ayuda 4 a este jugador**).",
          "Lo callaste por miedo al ridículo y porque falsear un documento público es un delito: si ahora sale a la luz, tu carrera está acabada.",
          "Guardaste en un frasquito una muestra de la tierra de las uñas. Esta tarde, en el funicular, te ha parecido que **el frasco estaba caliente**.",
          "**Lo que quieres:** encontrar una explicación natural (envenenamiento, una fiebre rara, un gas del manantial…) y que nadie sepa lo que firmaste. Y no volver a fallar como en 1918."]),
"Maialen Arrizabalaga": dict(
 num=5, titulo="Ama de llaves del caserío (Artxanda / Sondika)", nacido="Sondika, 1889", reside="El propio caserío Goikoetxea, ladera de Artxanda",
 retrato="Fuerte, manos grandes, pañuelo negro a la cabeza por el luto, delantal y abarcas. Mira a los señores a los ojos y les contesta lo justo.",
 trasfondo="Hija de caseros de Sondika, al otro lado del monte. A los veintiún años entró a servir en el caserío Goikoetxea y lleva diez años cuidando sola de Maddalen, de las vacas, de la huerta y del fuego de la cocina, que **jamás** se ha apagado en todo ese tiempo porque la vieja lo prohibía. Para la familia del Ensanche es «el servicio», pero conoce cada viga, cada llave y cada sendero del monte.",
 ideologia="«La casa no es de quien la hereda, es de quien la cuida». Católica de misa de domingo y de costumbres viejas a la vez: pone sal en el umbral, deja leche en la cuadra y no ve contradicción alguna.",
 allegados="Su madre, Josefa, viuda en Sondika; su hermano Iñaki, mozo en las obras del funicular.",
 lugares="La cocina del caserío; la ermita de San Roque en el monte; el camino de Sondika.",
 posesiones="La llave de hierro del desván que le dio Maddalen la última noche. La lleva colgada del cuello con un cordón.",
 rasgos="Callada, desconfiada, leal hasta la tozudez. Cuando se pone nerviosa, se pone a trabajar.",
 motivo="Atender a los invitados con la cena mientras arrecia la galerna y cumplir lo que prometió a Maddalen.",
 lazos=["**Luis:** desconfía de él; sabe que quiere vender la casa y echarla.",
        "**Carmen:** la aprecia como a una hermana pequeña; Maddalen le dijo que «los cuadernos son para la niña».",
        "**Don Mateo:** le respeta, con cautela; no le gusta que el cura husmee por la casa.",
        "**Dr. Salaverria:** fue ella quien le avisó de la muerte. Vio cómo el doctor se ponía blanco y no escribía lo que veía."],
 equipo="Llave de hierro del desván (al cuello), escopeta de caza de dos cañones del caserío (colgada sobre el fuego, con 6 cartuchos en un cajón), cuchillo de cocina, farol de aceite, cerillas, rosario de su madre, el delantal con sal en el bolsillo.",
 armas=[("Combatir (Pelea)","1D3 + BD","—","1","—","—"),("Escopeta de dos cañones cal. 12 (Fusil/Escopeta)","4D6 / 2D6 / 1D6","10 / 20 / 50 m","1 o 2","2","100"),("Cuchillo de cocina mediano (Combatir (Pelea))","1D4 + 2 + BD","—","1","—","—")],
 secreto=["La noche del sábado 18, Maddalen te llamó a la cocina, te puso en la mano **una llave de hierro** y te hizo jurar por tu madre que **no dejarías entrar a nadie en el desván si cambiaba el viento**. Esa noche la oíste cantar sola junto al fuego hasta muy tarde. Por la mañana la encontraste muerta en su cama, con las manos sucias de tierra.",
          "Hoy el viento ha rolado al noroeste. **Hace una hora has oído pasos en el desván**, lentos, como de alguien descalzo. No te has atrevido a abrir.",
          "Maddalen te enseñó tres cosas que repites cada noche sin saber por qué: echar **sal** en el umbral, dejar un cuenco de **leche** junto al pesebre y **no dejar morir el fuego** de la cocina.",
          "Maddalen te prometió en vida «un palmo de tierra y la casita del horno» para tu vejez. Si Luis vende, te quedas en la calle.",
          "**Lo que quieres:** cumplir tu juramento, proteger a Carmen y que el fuego no se apague esta noche."]),
}
CH = ["FUE","CON","TAM","DES","APA","INT","POD","EDU"]
def hf(v): return f"{v} | {v//2} | {v//5}"
out=[]
out.append("""# Parte 3 · Personajes pregenerados

> **Para el Guardián.** Las cinco fichas siguen las reglas de *La Llamada de Cthulhu* 7.ª edición: características obtenidas por tirada y ajustadas por edad; **PV** = (CON + TAM) / 10 redondeado hacia abajo; **PM** = POD / 5; **Cordura inicial** = POD; **BD y Corpulencia** según la suma FUE + TAM; **MOV** según la comparación de FUE y DES con TAM, menos el ajuste por edad (−1 por la década de los 40, −2 por la de los 50). Los puntos de ocupación y de interés personal (INT × 2) están comprobados y no superan el presupuesto de cada ocupación. Todas las habilidades que no aparecen en la ficha están a su valor base.
>
> Cada ficha tiene una parte **pública** (lo que el jugador puede contar en voz alta) y una **hoja de secreto recortable** al final de esta parte. Repártelas por separado.

## Tabla de lazos cruzados

| | Don Mateo | Luis | Carmen | Dr. Salaverria | Maialen |
|---|---|---|---|---|---|
| **Don Mateo** | — | Conoce sus deudas (confesión) | Confesor de su madre | Rival de tertulia, respeto | Sospecha que sabe más |
| **Luis** | Teme que hable | — | «La maestrita», rival | Le debe 400 pts | «El servicio» |
| **Carmen** | Ya no se confiesa con él | Le cree capaz de todo | — | La salvó de niña | Su aliada |
| **Dr. Salaverria** | Fe contra ciencia | Paciente moroso | Curación que no entiende | — | Oculta algo |
| **Maialen** | Respeto cauteloso | Desconfianza | Como una hermana | Vio que callaba | — |

**Reparto con menos de 5 jugadores:** Carmen y Maialen son imprescindibles (son quienes pueden reconstruir la nana). Con 4 jugadores, Luis pasa a PNJ (sigue siendo la tentación). Con 3, el Dr. Salaverria también pasa a PNJ y entrega la Ayuda 4 al examinar de nuevo el cadáver.
""")
cut=["\n# Hojas de secreto recortables\n\n> Recorta por la línea de puntos y entrega cada hoja **en privado** al jugador correspondiente antes del Prólogo.\n"]
for p in PJ:
    n=NAR[p["nombre"]]; c=p["ch"]
    final,ob,so,pb,sp=check(p)
    dbv,corp=db(c["FUE"]+c["TAM"]); m0,m,pen=mov(c,p["edad"])
    pv=(c["CON"]+c["TAM"])//10; pm=c["POD"]//5
    o=[]
    o.append(f'\n<div class="pagebreak"></div>\n\n## {n["num"]}. {p["nombre"]} ({p["edad"]}) — {n["titulo"]}\n')
    o.append(f'**Ocupación (reglas):** {p["ocup_regla"]} · **Nacido en:** {n["nacido"]} · **Residencia:** {n["reside"]}\n')
    o.append(f'*{n["retrato"]}*\n')
    o.append("| | " + " | ".join(CH) + " |\n|---|" + "---|"*8)
    o.append("| **Valor** | " + " | ".join(str(c[k]) for k in CH) + " |")
    o.append("| Mitad | " + " | ".join(str(c[k]//2) for k in CH) + " |")
    o.append("| Quinto | " + " | ".join(str(c[k]//5) for k in CH) + " |\n")
    o.append(f'| Puntos de Vida | Puntos de Magia | Cordura (inicial / máx.) | Suerte | Bonificación al Daño | Corpulencia | Movimiento |\n|---|---|---|---|---|---|---|\n| **{pv}** ({c["CON"]}+{c["TAM"]})/10 | **{pm}** ({c["POD"]}/5) | **{c["POD"]}** / 99 | **{p["suerte"]}** | **{dbv}** (FUE+TAM = {c["FUE"]+c["TAM"]}) | **{corp}** | **{m}** (base {m0}{", −%d por edad"%pen if pen else ""}) |\n')
    o.append(f'*Herida grave:* {(pv+1)//2} PV o más en un solo golpe. *Locura temporal:* perder 5 COR o más de una sola vez y superar una tirada de INT. *Locura indefinida:* perder {c["POD"]//5} COR o más en un mismo día (una quinta parte de la COR inicial).\n')
    # habilidades
    keys=set(final.keys())|{"Esquivar","Combatir (Pelea)","Descubrir","Escuchar","Mitos de Cthulhu","Primeros auxilios","Psicología","Buscar libros","Sigilo","Persuasión"}
    rows=[]
    for k in sorted(keys, key=lambda s:s.lower()):
        v=final.get(k, base(k,c))
        rows.append((k,v))
    o.append(f'**Habilidades** (ocupación: {so}/{ob} pts, {p["pts"][0]}; interés personal: {sp}/{pb} pts, INT×2)\n')
    o.append("| Habilidad | % | ½ | ⅕ | | Habilidad | % | ½ | ⅕ |\n|---|---|---|---|---|---|---|---|---|")
    half=(len(rows)+1)//2
    for i in range(half):
        a=rows[i]; b=rows[i+half] if i+half<len(rows) else None
        la=f"{a[0]} | {a[1]} | {a[1]//2} | {a[1]//5}"
        lb=f"{b[0]} | {b[1]} | {b[1]//2} | {b[1]//5}" if b else " | | | "
        o.append(f"| {la} | | {lb} |")
    o.append("\n*Resto de habilidades a su valor base (p. ej. Trepar 20, Saltar 20, Nadar 20, Lanzar 20).*\n")
    o.append("**Armas**\n\n| Arma | Daño | Alcance | Ataques/asalto | Munición | Avería |\n|---|---|---|---|---|---|")
    for a in n["armas"]: o.append("| " + " | ".join(a) + " |")
    o.append("")
    o.append(f'**Trasfondo.** {n["trasfondo"]}\n')
    o.append(f'- **Ideología / Creencias:** {n["ideologia"]}\n- **Allegados:** {n["allegados"]}\n- **Lugares significativos:** {n["lugares"]}\n- **Posesiones preciadas:** {n["posesiones"]}\n- **Rasgos:** {n["rasgos"]}\n- **Por qué sube esta noche:** {n["motivo"]}\n')
    o.append("**Lazos con el resto del grupo**\n")
    for l in n["lazos"]: o.append(f"- {l}")
    o.append(f'\n**Equipo:** {n["equipo"]}\n')
    out.append("\n".join(o))
    s=[f'\n<div class="secreto" markdown="1">\n\n✂ · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · · ·\n\n### Secreto personal — {p["nombre"]}\n\n*Solo para tus ojos. Revélalo cuando quieras… o cuando no te quede más remedio.*\n']
    for x in n["secreto"]: s.append(f"- {x}")
    s.append("\n</div>\n")
    cut.append("\n".join(s))
if __name__ == "__main__":  # importable desde md2tex.py sin reescribir el Markdown
    open(__import__("pathlib").Path(__file__).resolve().parent.parent / "03-personajes-pregenerados.md", "w", encoding="utf-8").write("\n".join(out)+"\n".join(cut))
    print("ok")
