# SPDX-FileCopyrightText: Copyright (c) 2020-2026 Yegor Bugayenko
# SPDX-License-Identifier: MIT

TEXS=$(wildcard *.tex)
PDFS=$(TEXS:.tex=.pdf)

all: $(PDFS)

%.pdf: %.tex
	latexmk -pdf $<
	mv $@ $@.bak
	gs -dNoOutputFonts -sDEVICE=pdfwrite -o $@ $@.bak
	convert $@.bak $@.jpeg

clean:
	for t in *.tex; do \
	  for e in dvi aux toc ind fdb_latexmk log ilg fls idx out pdf pdf.bak pdf.jpeg; do \
	    rm -f "$${t%.tex}.$${e}"; \
	  done; \
	done
