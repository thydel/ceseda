# ChatGPT — depuis legi/, pour des archives contenant legi/...
archives := $(wildcard tar/LEGI_*.tar.gz)
temoins := $(archives:tar/%=.cache/%)

.PHONY: all
all: $(temoins)

.cache:
	mkdir -p $@

.cache/%: | tar/% .cache
	tar -xf tar/$(@F)
	touch $@

# ChatGPT — télécharger sans extraire
.PHONY: fetch
fetch:
	mkdir -p tar
	cd tar && wget -r -l1 -np -nd -nc -A '*.tar.gz,*.pdf' https://echanges.dila.gouv.fr/OPENDATA/LEGI/
