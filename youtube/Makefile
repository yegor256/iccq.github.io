# SPDX-FileCopyrightText: Copyright (c) 2020-2026 Yegor Bugayenko
# SPDX-License-Identifier: MIT

.ONESHELL:
.SHELLFLAGS := -e -o pipefail -c
SHELL := bash

all: cover.png

colors.tex: ../_sass/_colors.scss ../scripts/make-colors.sh
	../scripts/make-colors.sh $< $@

cover.pdf: cover.tex colors.tex speaker.jpg ../ads/ad.cls ../images/logo/logo.pdf
	TEXINPUTS=.:../ads: latexmk -pdf $<

cover.png: cover.pdf
	pdftoppm -singlefile -png -r 72 -scale-to-x 1280 -scale-to-y 720 $< $(basename $@)

clean:
	latexmk -C cover.tex
	rm -f cover.png colors.tex
