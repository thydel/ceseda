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
