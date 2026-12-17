# ChatGPT — depuis legi/, pour des archives contenant legi/...
archives := $(wildcard ../tar/LEGI_*.tar.gz)
temoins := $(archives:../tar/%=.cache/%)

.PHONY: all
all: $(temoins)

.cache:
	mkdir -p $@

.cache/%: | ../tar/% .cache
	tar -xf ../tar/$(@F) -C ..
	touch $@
