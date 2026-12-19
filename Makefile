# ChatGPT
LEGI_WORK ?= /data/legi
.PHONY: install
install:
	@test -n "$(strip $(LEGI_WORK))" && test -d "$(LEGI_WORK)" || { echo "LEGI_WORK doit désigner un dossier existant" >&2; exit 1; }
	install -d "$(LEGI_WORK)/cmd"
	install -C -m 644 src/controle.jq src/ceseda.sql src/fetch-tar.mk -t "$(LEGI_WORK)/cmd"
	install -C -m 755 src/legi.mk src/textualize.py -t "$(LEGI_WORK)/cmd"
