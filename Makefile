# Sorgin-etxea: la herencia de Artxanda — compilación
# Uso:  make            -> main.pdf + jugadores.pdf + atrezzo.pdf
#       make main | make jugadores | make atrezzo | make imagenes | make capitulos | make previews | make clean
# Requiere XeLaTeX (TeX Live 2023+; p. ej. source /workspace/neobilbao-pdf/env.sh),
# Python 3 con Pillow y numpy, y Google Chrome/Chromium (atrezzo).
# Las portadas usan «remember picture»: hacen falta 3 pasadas de XeLaTeX.
# No heredar un TEXINPUTS recursivo (p. ej. «//»): haría que se embeban
# los maestros de images/ en vez de los derivados de images/pdf/.
ENGINE ?= xelatex
FLAGS   = -interaction=nonstopmode -halt-on-error -file-line-error
PY     ?= python3
XELATEX = env -u TEXINPUTS $(ENGINE) $(FLAGS)

all: main jugadores atrezzo

capitulos: plano_caserio.tex
	$(PY) tools/md2tex.py

plano_caserio.tex: tools/caserio.py
	$(PY) tools/caserio.py

imagenes:
	$(PY) tools/prepare_images.py

main jugadores: capitulos
	for i in 1 2 3; do $(XELATEX) $@.tex > $@.build$$i.log || { tail -40 $@.build$$i.log; exit 1; }; done
	@pdfinfo $@.pdf | grep Pages; ls -lh $@.pdf

atrezzo: plano_caserio.tex
	cd atrezzo && $(PY) prepare_assets.py && $(PY) build_atrezzo.py

previews: main.pdf jugadores.pdf atrezzo.pdf
	$(PY) tools/previews.py

clean:
	rm -f *.aux *.log *.out *.toc *.xdv *.fls *.fdb_latexmk *.synctex.gz *.build*.log
	rm -f atrezzo/atrezzo.html atrezzo_prueba.pdf tools/preview.html
	rm -rf tools/__pycache__ atrezzo/__pycache__ atrezzo/paginas/__pycache__

.PHONY: all capitulos imagenes main jugadores atrezzo previews clean
