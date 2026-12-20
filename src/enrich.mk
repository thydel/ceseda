# ChatGPT — depuis le dépôt, sans accès à LEGI_WORK.
SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
.DEFAULT_GOAL := local
.DELETE_ON_ERROR:

base := out/ceseda-text.json
merger := src/merge-local.py
manifest := codex/2026-12-20-resume/manifest.mk

# La fiche merge-001 fera renseigner RESUME_LOTS dans l'ordre source.
-include $(manifest)

.PHONY: resume local p2
resume: out/resume.json
local: out/ceseda-text+local.json
p2: tmp/ceseda-p2-resume.json

out/resume.json: $(base) $(manifest) $(RESUME_LOTS) $(merger) src/enrich.mk
	test "$$(git hash-object $(base))" = "$(RESUME_BASE_BLOB)"
	python3 $(merger) assemble $(base) resume $(RESUME_LOTS) | jq . > $@.tmp
	mv $@.tmp $@

out/ceseda-text+local.json: $(base) out/type.json out/priorite.json out/territorialite.json out/resume.json $(merger) src/enrich.mk
	test "$$(git hash-object $(base))" = "$(RESUME_BASE_BLOB)"
	python3 $(merger) merge $(base) type=out/type.json priorite=out/priorite.json territorialite=out/territorialite.json resume=out/resume.json | jq . > $@.tmp
	mv $@.tmp $@

tmp:
	mkdir -p $@

tmp/ceseda-p2-resume.json: out/ceseda-text+local.json src/enrich.mk | tmp
	jq '[.[] | select(.local.priorite.valeur == 2) | {id,numero,chemin,local:{resume:.local.resume}}]' $< > $@.tmp
	mv $@.tmp $@
