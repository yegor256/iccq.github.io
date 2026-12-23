# SPDX-FileCopyrightText: Copyright (c) 2020-2026 Yegor Bugayenko
# SPDX-License-Identifier: MIT

.DELETE_ON_ERROR:
.ONESHELL:
.SHELLFLAGS := -e -o pipefail -c
SHELL := bash

ifeq ($(filter clean,$(MAKECMDGOALS)),)
$(foreach v,AUTHOR TITLE DATE VENUE PHOTO,$(if $($(v)),,$(error The $(v) variable is not set, run make with $(v)='...')))
$(if $(wildcard $(PHOTO)),,$(error The photo file '$(PHOTO)' is not found))
endif

all: cover.png

details.tex: FORCE
	cat > $@.tmp <<'EOF'
	\def\speaker{$(AUTHOR)}
	\def\talk{$(TITLE)}
	\def\schedule{$(DATE)}
	\def\venue{$(VENUE)}
	\def\edition{$(lastword $(DATE))}
	% $(PHOTO)
	EOF
	if cmp -s $@.tmp $@; then rm $@.tmp; else mv $@.tmp $@; fi

photo.jpg: $(PHOTO) details.tex
	magick '$(PHOTO)' -colorspace Gray -resize '624x654^' -gravity center -extent 624x654 -quality 90 $@

colors.tex: ../_sass/_colors.scss ../scripts/make-colors.sh
	../scripts/make-colors.sh $< $@

cover.pdf: cover.tex details.tex photo.jpg colors.tex ../ads/ad.cls ../images/logo/logo.pdf
	TEXINPUTS=.:../ads: latexmk -pdf $<

cover.png: cover.pdf
	pdftoppm -singlefile -png -r 72 -scale-to-x 1280 -scale-to-y 720 $< $(basename $@)

clean:
	latexmk -C cover.tex
	rm -f cover.png colors.tex details.tex photo.jpg

FORCE:

.PHONY: all clean FORCE
