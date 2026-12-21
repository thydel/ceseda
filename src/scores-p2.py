#!/usr/bin/env python3
"""ChatGPT — projection et validation des triplets P2, sans inférence."""

import argparse
import collections
import json
from pathlib import Path
import runpy
import sys

merge = runpy.run_path(str(Path(__file__).with_name("merge-local.py")))
read, require, pair = (merge[k] for k in ("read", "require", "pair"))
FIELDS = ("importance", "frequence", "danger")


def project(base):
    merge["check_base"](base)
    require(len(base) == 2498, "Corpus incomplet")
    selected = []
    counts = collections.Counter()
    for a in base:
        local = a["local"]
        for field in ("priorite", "territorialite", "resume"):
            require(field in local and merge["check_value"](field, local[field]),
                    f"{pair(a)} : {field} invalide")
        if local["priorite"]["valeur"] != 2:
            continue
        territory = local["territorialite"]
        counts[territory] += 1
        if territory != "outre_mer":
            selected.append({"id": a["id"], "numero": a["numero"],
                             "chemin": a["chemin"],
                             "local": {"resume": local["resume"]}})
    require(counts == {"general": 1102, "metropole": 7, "mixte": 18,
                       "a_verifier": 9, "outre_mer": 151}, "Périmètre inattendu")
    require(len(selected) == 1136, "Effectif inattendu")
    return selected


def validate(projection, first, last, rows):
    merge["check_base"](projection)
    require(len(projection) == 1136 and 1 <= first <= last <= len(projection),
            "Projection ou bornes invalides")
    expected = projection[first - 1:last]
    require(len(rows) == len(expected), "Effectif incorrect")
    for row, article in zip(rows, expected):
        require(isinstance(row, dict) and set(row) == {"id", "numero", "local"}
                and pair(row) == pair(article), f"Couple invalide : {pair(article)}")
        local = row["local"]
        require(isinstance(local, dict) and set(local) == set(FIELDS),
                f"{pair(article)} : trois champs requis")
        for field in FIELDS:
            require(merge["check_value"](field, local[field]),
                    f"{pair(article)} : {field} invalide")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    p = sub.add_parser("project")
    p.add_argument("corpus")
    v = sub.add_parser("validate")
    v.add_argument("projection")
    v.add_argument("first", type=int)
    v.add_argument("last", type=int)
    v.add_argument("scores")
    args = parser.parse_args()
    if args.mode == "project":
        json.dump(project(read(args.corpus)), sys.stdout, ensure_ascii=False,
                  allow_nan=False)
        print()
    else:
        validate(read(args.projection), args.first, args.last, read(args.scores))
        print(f"OK : {args.last - args.first + 1} articles, trois critères")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        sys.exit(f"scores-p2: {exc}")
