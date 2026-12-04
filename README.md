# Sorgin-etxea: la herencia de Artxanda

Aventura de rol para *La Llamada de Cthulhu* (7.ª edición), ambientada en el Bilbao de diciembre de 1920. Edición de mesa A5 (guardián y jugadores) y paquete de atrezzo imprimible A4.

## Qué hay en este repositorio

### Ediciones listas para imprimir
- `main.pdf` — edición del Guardián (A5, 72 páginas): cubiertas a sangrado, guía completa, plano vectorial del caserío, ayudas, listado del atrezzo, estadísticas CoC 7e, cinco pregenerados con retrato y hojas de secreto.
- `jugadores.pdf` — cuadernillo sin spoilers (A5, 24 páginas): gancho, Bilbao 1920, recordatorio de reglas y las cinco fichas con retrato.
- `atrezzo.pdf` — once piezas de mesa en A4 (15 páginas): guía, billetes del funicular, testamento, nota de 1848, nanas y traducción, notas del médico y croquis a escala, precontrato, prensa del 21-XII-1920, plano de jugadores, cartas de secreto y objetos, marcador del *sutondoa* y fichas de las siete piedras.

### Texto fuente
- `sorgin-etxea-completa.md` — texto íntegro en Markdown.
- `01-guia-guardian.md`, `02-ayudas-de-juego.md`, `03-personajes-pregenerados.md` — las tres partes, editables.
- `sorgin-etxea-borrador.pdf` — borrador anterior, conservado como referencia.

### Tipografía y arte
- `sorgin.sty`, `main.tex`, `jugadores.tex`, `chapters/`, `plano_caserio.tex` — identidad tipográfica (Crimson Text, Cormorant SC, IM Fell, Old Standard) y maquetación XeLaTeX.
- `fonts/` — fuentes OFL empaquetadas con la edición.
- `images/` — ilustraciones maestras (novela gráfica gótica europea, aguada e tinta; paleta de pizarra húmeda, verde de niebla atlántica, ámbar de lumbre y sepia). **Ninguna lleva texto.**
- `images/pdf/` — derivados para el PDF (portadas 1860×2480, escenas 2480×1395, retratos 1240×1653, JPEG q84, 300 ppp). Se generan con `make imagenes`.
- `images/gen/` — originales de la generación, por si hay que rehacer un derivado.

Las imágenes se ampliaron con **Lanczos**, no con ESRGAN: el reescalado neuronal resultó demasiado lento en esta máquina y aplanaba la textura de la aguada.

### Atrezzo
- `atrezzo/` — generador reproducible (HTML/CSS + Chrome sin cabeza). `make atrezzo` escribe `atrezzo.pdf`.
- El plano de jugadores (pieza 09) y el croquis de la quemadura (pieza 06b) comparten la geometría de `tools/caserio.py`, la misma posición en la hoja, cruces de registro y una regla de 100 mm: superpuestos al trasluz, los siete puntos caen sobre las siete piedras.

## Cómo compilar

Hace falta XeLaTeX (TeX Live 2023 o posterior), Python 3 con Pillow y numpy, y Google Chrome o Chromium para el atrezzo. En esta máquina:

```bash
source /workspace/neobilbao-pdf/env.sh   # pone TeX Live en el PATH
cd /workspace/sorginetxea
make                # main.pdf + jugadores.pdf + atrezzo.pdf
make main           # solo la edición del Guardián (3 pasadas)
make jugadores      # solo el cuadernillo
make atrezzo        # texturas + HTML + Chrome → atrezzo.pdf
make imagenes       # regenera images/ y images/pdf/ desde images/gen/
make previews       # montajes en /workspace/rpg-art/final-previews/
make clean          # borra auxiliares, no los PDF finales
```

No dejes un `TEXINPUTS` recursivo (con `//`) al compilar: XeLaTeX acabaría embebiendo los maestros de `images/` en vez de los derivados de `images/pdf/`, y los PDF se dispararían de tamaño. El `Makefile` anula esa variable solo para XeLaTeX.

## Notas de diseño

- Formato A5 a dos caras, múltiplo de 4 páginas, para imprentas de pliego.
- El plano del caserío es un esquema apilado por plantas (desván, planta alta, planta baja, zaguán, sótano), no un alzado arquitectónico.
- El cuadernillo de jugadores no incluye secretos ni documentos de las ayudas: cada investigador los recibe en privado con el atrezzo.
