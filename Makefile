# ChatGPT — GNU Make, Python 3 et gzip. Exécuter dans legi/ à côté de tar/.
# Stock du 08/11/2026 déjà extrait dans global/. Utiliser make sans -j.
archives := $(sort $(wildcard ../tar/LEGI_*.tar.gz))
ifeq ($(strip $(archives)),)
$(error Aucune archive ../tar/LEGI_*.tar.gz)
endif
temoins := $(patsubst ../tar/%,.cache/%,$(archives))

.PHONY: all check
all: $(temoins)

check:
	@python3 -c "$$APPLIQUER" --check $(archives)

.cache:
	mkdir -p $@

.cache/LEGI_%.tar.gz: | ../tar/LEGI_%.tar.gz .cache
	@python3 -c "$$APPLIQUER" ../tar/$(@F)
	touch $@

# Intégré pour que le Makefile puisse être copié seul.
define APPLIQUER
import os, re, shutil, subprocess, sys, tarfile, tempfile
from pathlib import Path

root = Path.cwd()
cache = root / ".cache"
backups = root / ".sauvegardes"
check = sys.argv[1] == "--check"
stock = "LEGI_20261108-140000.tar.gz"
files = "liste_suppression_legi.dat"
dirs = "liste_suppression_legi_dossier.dat"

def require(ok, msg):
    if not ok:
        sys.exit("Arrêt LEGI : " + str(msg))

def local(name):
    p = Path(name)
    require(not p.is_absolute() and ".." not in p.parts, name)
    a = p.parts
    if len(a) > 1 and a[1] == "legi":
        a = a[1:]
    require(len(a) >= 5 and a[0] == "legi", name)
    require(a[2] in ("code_et_TNC_en_vigueur", "code_et_TNC_non_vigueur"), name)
    require(a[3] in ("code_en_vigueur", "code_non_vigueur",
                     "TNC_en_vigueur", "TNC_non_vigueur"), name)
    dest = root.joinpath("global", *a[2:])
    require(dest.resolve() == dest, name)
    return dest

def save(path, backup):
    if path.exists():
        old = backup / path.relative_to(root)
        old.parent.mkdir(parents=True, exist_ok=True)
        path.rename(old)

def process(archive):
    print("Contrôle" if check else "Application", archive, flush=True)
    subprocess.run(["gzip", "-t", str(archive)], check=True)
    writes, deletes = {}, set()
    with tempfile.TemporaryDirectory(dir=None if check else cache) as tmp:
        with tarfile.open(archive, "r|gz") as tar:
            for m in tar:
                if m.isdir():
                    continue
                require(m.isfile(), m.name)
                name = Path(m.name).name
                src = tar.extractfile(m)
                if name in (files, dirs):
                    for word in src.read().decode("ascii").split():
                        if name == dirs and word == "D":
                            continue
                        dest = local(word)
                        is_text = re.fullmatch(r"[A-Z]{4}TEXT[0-9]{12}", dest.name)
                        if is_text and len(dest.relative_to(root).parts) == 11:
                            require(not dest.exists() or dest.is_dir(), word)
                        else:
                            require(re.fullmatch(r"[A-Z]{8}[0-9]{12}", dest.stem), word)
                            require(dest.suffix in ("", ".xml"), word)
                            dest = dest.with_suffix(".xml")
                            require(dest.resolve() == dest, word)
                            require(not dest.exists() or dest.is_file(), word)
                        deletes.add(dest)
                    continue
                require(name.endswith(".xml"), m.name)
                dest = local(m.name)
                require(not dest.exists() or dest.is_file(), m.name)
                stage = Path(tmp) / str(m.offset)
                if not check:
                    with stage.open("wb") as out:
                        shutil.copyfileobj(src, out)
                    os.utime(stage, (m.mtime, m.mtime))
                writes[dest] = stage
        require(writes or deletes, "archive vide ou inconnue")
        print(len(writes), "XML,", len(deletes), "suppressions")
        if check:
            return
        backups.mkdir(exist_ok=True)
        backup = Path(tempfile.mkdtemp(prefix=archive.name + ".", dir=backups))
        for dest, stage in writes.items():
            dest.parent.mkdir(parents=True, exist_ok=True)
            save(dest, backup / "avant")
            stage.replace(dest)
        for dest in sorted(deletes, reverse=True):
            save(dest, backup / "retraits" / str(len(dest.parts)))

require((root / "global/code_et_TNC_en_vigueur").is_dir(), "stock global/ absent")
require(not cache.is_symlink(), cache)
require(not backups.is_symlink(), backups)
done = sorted(p.name for p in cache.glob("LEGI_*.tar.gz") if p.is_file())
for arg in sys.argv[2 if check else 1:]:
    archive = Path(arg)
    if archive.name in done:
        continue
    require(re.fullmatch(r"LEGI_[0-9]{8}-[0-9]{6}\.tar\.gz", archive.name), arg)
    require(archive.name > stock, "incrément antérieur au stock : " + arg)
    require(not done or archive.name > done[-1], "incrément tardif : " + arg)
    process(archive)
endef
export APPLIQUER
