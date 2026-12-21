"""Lecture de l'annexe 10 par lignes, avec renvois aux répétitions exactes.

Les lignes non vides sont conservées dans l'ordre source. Pour réduire le
volume, une ligne identique après retrait des espaces périphériques est
signalée par son premier numéro de ligne. Aucune autre réduction du texte.
"""
import json
import sys
from pathlib import Path

article = json.loads(Path("out/ceseda-text.json").read_text())[2495]
assert article["id"] == "LEGIARTI000049820920"
assert article["numero"] == "Annexe 10"
lines = article["local"]["texte"].splitlines()
start, stop = map(int, sys.argv[1:])
assert 1 <= start <= stop <= len(lines)
seen = {}
for position, raw in enumerate(lines, 1):
    line = raw.strip()
    if not line:
        continue
    previous = seen.setdefault(line, position)
    if start <= position <= stop:
        if previous == position:
            print(f"{position}: {line}")
        else:
            print(f"{position}: [identique à {previous}]")
print(f"Lignes {start} à {stop} sur {len(lines)}")
