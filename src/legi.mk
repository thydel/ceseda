#!/usr/bin/make -f
# ChatGPT — depuis la racine du dossier de travail
SHELL := /bin/bash
.SHELLFLAGS := -eo pipefail -c
.DEFAULT_GOAL := texte

.PHONY: texte structure extraction
texte: out/ceseda-text.json
structure: out/ceseda-sql-structure.json
extraction: out/ceseda-sql.json

out:
	mkdir -p $@

out/ceseda-sql.json: legi.sqlite cmd/ceseda.sql | out
	sqlite3 -bail -readonly -json $< < cmd/ceseda.sql | jq -e . > $@.tmp
	mv $@.tmp $@

out/ceseda-sql-structure.json: out/ceseda-sql.json | out
	jq -e 'map(.chemin |= fromjson)' $< > $@.tmp
	mv $@.tmp $@

out/ceseda-text.json: out/ceseda-sql-structure.json cmd/textualize.py | out
	python3 cmd/textualize.py < $< | jq -e . > $@.tmp
	mv $@.tmp $@

# Le jour de validité et le journal SQLite peuvent changer sans toucher la base.
ifneq ($(shell date +%F),$(shell date -r out/ceseda-sql.json +%F 2>/dev/null))
.PHONY: out/ceseda-sql.json
endif
out/ceseda-sql.json: $(wildcard legi.sqlite-wal)

.PHONY: controle export
controle: out/ceseda-text.json
	jq -e --arg jour "$$(date +%F)" -f cmd/controle.jq $<

export: controle
	@test -f "$(CESEDA_REPO)/src/ceseda.sql" && test -n "$(strip $(CESEDA_REPO))" || { echo "Vérifier CESEDA_REPO" >&2; exit 1; }
	install -C -D -m 644 out/ceseda-text.json "$(CESEDA_REPO)/out/ceseda-text.json"
