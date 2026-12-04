# SORGIN-ETXEA · la herencia de Artxanda
### *Una aventura para La Llamada de Cthulhu (7.ª edición)*

> Aventura de horror gótico para 3–5 investigadores y un Guardián, en el Bilbao de diciembre de 1920: ría, funicular, caserío y una herencia que hay que firmar esta misma noche.
> **Sistema:** *La Llamada de Cthulhu* (7.ª edición, Chaosium) · **Autor:** Samtzai · **Idioma:** español
> *Fan-made y no oficial: no está afiliada a Chaosium Inc. ni a sus editores.*
> 🛡️ **Aviso sin spoilers:** Este README no desvela los secretos de la aventura. `main.pdf` es el libro del Guardián; los jugadores no deberían leerlo.

<p align="center">
  <a href="https://github.com/samtzai/sorginetxea/raw/main/main.pdf">
    <img src="images/portada.jpg" alt="Portada de Sorgin-etxea: la herencia de Artxanda" width="55%"/>
  </a>
</p>

---

## Descargas

Enlaces de **descarga directa** de los PDF compilados (rama `main`):

| Documento | Contenido | Descarga |
| :--- | :--- | :--- |
| Libro del Guardián | Edición completa A5: cubiertas a sangrado, guía, plano del caserío, ayudas, listado del atrezzo, estadísticas de 7.ª edición, cinco pregenerados con retrato y hojas de secreto | [**main.pdf**](https://github.com/samtzai/sorginetxea/raw/main/main.pdf) (72 pp., 7,9 MiB) |
| Cuadernillo de jugadores | Sin spoilers, A5: gancho, Bilbao 1920, recordatorio de reglas y las cinco fichas con retrato | [**jugadores.pdf**](https://github.com/samtzai/sorginetxea/raw/main/jugadores.pdf) (24 pp., 4,6 MiB) |
| Atrezzo imprimible | Once piezas recortables en A4, con guía de cuándo entregar cada una | [**atrezzo.pdf**](https://github.com/samtzai/sorginetxea/raw/main/atrezzo.pdf) (15 pp., 4,9 MiB) |
| Borrador anterior | Conservado solo como referencia | [**sorgin-etxea-borrador.pdf**](https://github.com/samtzai/sorginetxea/raw/main/sorgin-etxea-borrador.pdf) (45 pp., 0,3 MiB) |

---

## La historia en una frase

El martes 21 de diciembre de 1920, solsticio de invierno, cinco personas suben en el funicular de Artxanda hasta el caserío Goikoetxea para la lectura del testamento de Maddalen Goikoetxea, la última *etxekoandre* de la casa, muerta dos días antes. Una galerna de invierno deja el monte a oscuras, corta el teléfono y para el funicular: nadie puede bajar a Bilbao hasta el alba. Lo que empieza como un drama familiar de herencias, deudas y clases sociales se convierte en otra cosa.

## Cómo se juega (en cuatro líneas)

1. Cada jugador lleva uno de los cinco investigadores pregenerados, con ficha de *La Llamada de Cthulhu* 7.ª edición.
2. La partida empieza en el funicular de las seis, no en la casa. La primera hora es una cena con testamento: se habla en voz de personaje; se tira cuando hay riesgo.
3. Cada investigador recibe en privado una hoja de secreto y, a lo largo de la noche, una pieza del rompecabezas. Nadie puede resolverlo solo.
4. Una sesión larga (4–5 h) o dos de 2,5 h. El Guardián dirige el reloj de la noche; el final lo deciden los jugadores.

## Los cinco investigadores

- **Don Mateo de Arana** (52), párroco de Begoña.
- **Luis Goikoetxea-Urrutia** (36), heredero y corredor de fletes del Ensanche.
- **Carmen Etxebarria** (27), maestra y cronista cultural del Casco Viejo.
- **Dr. Fermín Salaverria** (44), médico de familia (Basurto / Abando).
- **Maialen Arrizabalaga** (31), ama de llaves del caserío.

El cuadernillo de jugadores lleva las cinco fichas con retrato. Los secretos y los documentos de las ayudas no van ahí: cada investigador los recibe en privado, con el atrezzo.

## Contenido de la edición

El libro del Guardián reúne la guía completa (tono, Bilbao 1920, caserío, guion escena por escena, PNJ y bestiario), el plano vectorial de la casa, las ayudas, el listado del atrezzo, las estadísticas y los cinco pregenerados. El cuadernillo de jugadores contiene solo lo que la mesa puede ver: ambientación, gancho inicial y fichas.

## Compilar

Hace falta XeLaTeX (TeX Live 2023 o posterior), Python 3 con Pillow y NumPy, y Google Chrome o Chromium para el atrezzo. Las fuentes tipográficas (Crimson Text, Cormorant SC, IM Fell, Old Standard TT; todas bajo licencia OFL) van en `fonts/`.

```bash
make                # main.pdf + jugadores.pdf + atrezzo.pdf
make main           # solo la edición del Guardián (3 pasadas)
make jugadores      # solo el cuadernillo
make atrezzo        # texturas + HTML + Chrome → atrezzo.pdf
make imagenes       # regenera images/ y images/pdf/ desde images/gen/
make clean          # borra auxiliares, no los PDF finales
```

Las portadas usan `remember picture`, de modo que hacen falta tres pasadas de XeLaTeX. No dejes un `TEXINPUTS` recursivo (con `//`) al compilar: XeLaTeX acabaría embebiendo los maestros de `images/` en vez de los derivados de `images/pdf/`, y los PDF se dispararían de tamaño. El `Makefile` anula esa variable solo para XeLaTeX.

La opción de formato es A5 a dos caras, múltiplo de 4 páginas, para imprentas de pliego. El plano del caserío es un esquema apilado por plantas (desván, planta alta, planta baja, zaguán, sótano), no un alzado arquitectónico.

## Atrezzo imprimible

`atrezzo.pdf` (15 páginas A4) reúne 11 piezas para imprimir y recortar: guía del Guardián, billetes del funicular de Artxanda, testamento notarial, apunte de Begoña de 1848, nanas de Artxanda, notas clínicas del Dr. Salaverria y croquis a la misma escala, precontrato de Luis, recorte de prensa, plano de jugadores, cartas de secreto con retrato, objetos de época y marcador del *Sutondoa* con las siete piedras. La primera página indica cuándo se entrega cada una.

El plano de jugadores (pieza 09) y el croquis de la quemadura (pieza 06b) comparten la geometría de `tools/caserio.py`, la misma posición en la hoja, cruces de registro y una regla de 100 mm: superpuestos al trasluz, los siete puntos caen sobre las siete piedras.

```bash
make atrezzo   # HTML + CSS → PDF con Google Chrome sin cabeza (Python 3, Pillow y NumPy)
```

El código está en `atrezzo/paginas/*.py` (una página por archivo), `atrezzo/atrezzo.css` y `atrezzo/build_atrezzo.py`; `atrezzo/prepare_assets.py` regenera las texturas. Las fuentes tipográficas extra van en `atrezzo/fonts/`.

## Estructura

```text
main.tex · jugadores.tex            libros A5
sorgin.sty                          identidad tipográfica (XeLaTeX)
chapters/                           créditos, guía, ayudas, pregenerados, secretos, atrezzo
                                    y los capítulos del cuadernillo de jugadores
plano_caserio.tex                   plano vectorial del caserío
atrezzo/                            generador del paquete A4
images/ · images/pdf/ · fonts/
01-guia-guardian.md · 02-ayudas-de-juego.md · 03-personajes-pregenerados.md
sorgin-etxea-completa.md            texto íntegro en Markdown
```

Las ilustraciones (`images/`) son de novela gráfica gótica europea, aguada e tinta; paleta de pizarra húmeda, verde de niebla atlántica, ámbar de lumbre y sepia. Ninguna lleva texto. Los derivados para el PDF están en `images/pdf/` (se generan con `make imagenes`).

## Créditos

- **Texto y edición:** Samtzai
- **Ilustraciones:** acuarela y tinta digital para esta edición
- **Tipografías:** Crimson Text, Cormorant SC, IM Fell, Old Standard TT (OFL)

*La Llamada de Cthulhu* es una marca registrada de Chaosium Inc. Esta es una aventura no oficial, para uso personal y de mesa, no afiliada a Chaosium ni a sus editores.
