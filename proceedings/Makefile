# SPDX-FileCopyrightText: Copyright (c) 2020-2026 Yegor Bugayenko
# SPDX-License-Identifier: MIT

.DELETE_ON_ERROR:
.PHONY: all test clean install texsc texqc ieee

all: book.pdf cover.pdf texsc texqc ieee booklet.pdf book-cmyk.pdf cover-cmyk.pdf

test: all

install:
	gem install qbash
	gem install texsc
	gem install texqc

texsc:
	texsc *.tex $(wildcard parts/*.tex)

texqc:
	texqc book cover

clean:
	for e in toc ilg idx ind aux bbl bcf blg fdb_latexmk fls log run.xml pdf out; do rm -f "book.$${e}" "cover.$${e}"; done
	rm -f book.pages book-cmyk.pdf cover-cmyk.pdf booklet.pdf "$$(cat ieee-record.txt)_$$(cat ieee-part.txt).zip"
	rm -rf ieee-package-list svg-inkscape

%.pdf: %.tex *.tex $(wildcard parts/*.tex) papers/*.pdf \
	isbn.txt ieee-part.txt ../iccq.sty \
	../images/*.pdf ../../images/logo/logo.pdf ../../images/partners/*.svg ../../cfp/*.pdf
	latexmk -pdf $<

%-cmyk.pdf: %.pdf
	gs -dSAFER -dBATCH -dNOPAUSE -dNOCACHE -sDEVICE=pdfwrite \
		-sColorConversionStrategy=CMYK -dProcessColorModel=/DeviceCMYK \
		-sOutputFile=$@ $<

ieee_zip = $(file <ieee-record.txt)_$(file <ieee-part.txt).zip

ieee: $(ieee_zip) ieee-package-list/package.txt

# The packaging script creates both outputs in one invocation.
$(ieee_zip) ieee-package-list/package.txt &: book.pdf cover.pdf Makefile \
	date.txt location.txt ieee-record.txt ieee-part.txt issn.txt isbn.txt \
	../make-ieee-package-list.rb ../make-ieee-package.sh
	../make-ieee-package.sh

booklet.pdf: ieee
	qpdf --empty --pages ieee-package-list/*.pdf -- $@
