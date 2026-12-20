# ChatGPT
LEGI_WORK ?= /data/legi
.PHONY: install
install:
	@test -n "$(strip $(LEGI_WORK))" && test -d "$(LEGI_WORK)" || { echo "LEGI_WORK doit désigner un dossier existant" >&2; exit 1; }
	install -d "$(LEGI_WORK)/cmd"
	install -C -m 644 src/controle.jq src/ceseda.sql src/fetch-tar.mk -t "$(LEGI_WORK)/cmd"
	install -C -m 755 src/legi.mk src/textualize.py -t "$(LEGI_WORK)/cmd"

code := LEGITEXT000006070158

.PHONY: texte txt
texte txt: out/$(code).txt

out:
	mkdir -p $@

out/$(code).txt: data/$(code).pdf | out
	pdftotext -nopgbrk -layout $< $@.tmp
	mv $@.tmp $@

.PHONY: json
json: out/ceseda-text.json

out/ceseda-text.json: $(LEGI_WORK)/out/ceseda-text.json | out
	install -C -m 644 "$<" "$@"
	touch -r "$<" "$@"

.PHONY: check-links
check-links:
	python3 src/check-links.py
