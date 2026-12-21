# ChatGPT — fusion P2 et mesure de compression, sans LLM.
SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
.DEFAULT_GOAL := all
.DELETE_ON_ERROR:

base := out/ceseda-text+local.json
common := codex/2026-12-21-scores-p2
lots := $(wildcard $(common)-00[1-7]/scores.json $(common)-00[1-7]/retours.json)
checkpoints := $(wildcard $(common)-00[1-7]/lot-*.json $(common)-00[1-7]/retours-*.json)
outputs := out/ceseda-text+local-p2.json $(common)/scores.json $(common)/retours.json $(common)/statistiques.json

.PHONY: all merge sizes
all: merge sizes
merge: $(outputs)
sizes: $(common)/resume-size.json

$(outputs) &: $(base) $(common)/merge-manifest.json $(common)/manifest.json $(common)/projection.json $(common)/provenance.json $(lots) $(checkpoints) src/merge-scores-p2.py src/scores-p2.py src/merge-local.py src/p2.mk src/ceseda-prompt.yaml src/ceseda-p2-prompt.yaml out/importance-partiel.json out/frequence-partiel.json out/danger-partiel.json
	python3 src/merge-scores-p2.py

$(common)/resume-size.json: $(base) src/resume-size.py src/p2.mk
	python3 src/resume-size.py $< | jq . > $@.tmp
	mv $@.tmp $@
