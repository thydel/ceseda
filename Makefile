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

# Projection légère, à partir de la fusion P2 déjà produite.
p2_manifest := codex/2026-12-21-scores-p2/manifest.json
.PHONY: p2-light
p2-light: out/ceseda-p2.json

out/ceseda-p2.json: out/ceseda-text+local-p2.json src/p2-light.jq $(p2_manifest) Makefile
	jq -e --slurpfile manifest $(p2_manifest) -f src/p2-light.jq $< > $@.tmp
	mv $@.tmp $@

# Premier deck : livre IV, titre II.
.PHONY: deck-extract deck
deck-extract: out/ceseda-deck-001-extract.json
deck: out/ceseda-deck-001.json

out/ceseda-deck-001-extract.json: out/ceseda-p2.json src/deck-001-extract.jq
	jq -e -f src/deck-001-extract.jq $< > $@.tmp
	mv $@.tmp $@

out/ceseda-deck-001.json: out/ceseda-deck-001-extract.json src/deck-001.jq
	jq -e -f src/deck-001.jq $< > $@.tmp
	mv $@.tmp $@

.PHONY: deck-csv
deck-csv: out/ceseda-deck-001.csv

out/ceseda-deck-001.csv: out/ceseda-deck-001.json src/deck-001-csv.jq
	jq -er -f src/deck-001-csv.jq $< > $@.tmp
	mv $@.tmp $@

# Second deck : toutes les entrées de la projection P2.
.PHONY: deck-002-csv
deck-002-csv: out/ceseda-deck-002.csv

out/ceseda-deck-002.csv: out/ceseda-p2.json src/deck-002-csv.jq
	jq -er -f src/deck-002-csv.jq $< > $@.tmp
	mv $@.tmp $@
