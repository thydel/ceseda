# ChatGPT
LEGI_WORK ?= /data/legi
.PHONY: install
install:
	@test -n "$(strip $(LEGI_WORK))" && test -d "$(LEGI_WORK)" || { echo "LEGI_WORK doit désigner un dossier existant" >&2; exit 1; }
	install -d "$(LEGI_WORK)/cmd"
	install -C -m 644 src/controle.jq src/ceseda.sql src/fetch-tar.mk -t "$(LEGI_WORK)/cmd"
	install -C -m 755 src/legi.mk src/textualize.py -t "$(LEGI_WORK)/cmd"

code := LEGITEXT000006070158
PDF_URL ?= https://www.legifrance.gouv.fr/download/file/pdf/$(code).pdf/LEGI

.PHONY: pdf txt
pdf: out/$(code).pdf
txt: out/$(code).txt

out:
	mkdir -p $@

out/$(code).pdf: | out
	curl -fsSL "$(PDF_URL)" -o $@.tmp
	pdfinfo $@.tmp >/dev/null
	mv $@.tmp $@

out/$(code).txt: out/$(code).pdf
	pdftotext -nopgbrk -layout $< $@.tmp
	mv $@.tmp $@
