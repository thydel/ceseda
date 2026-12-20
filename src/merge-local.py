#!/usr/bin/env python3
"""ChatGPT — assemblage et fusion des enrichissements, sans inférence."""

import argparse
import json
import sys
from pathlib import Path


ENUMS = {
    "type": {"L", "R", "R*", "D", "D*", "annexe", "a_verifier"},
    "territorialite": {"outre_mer", "mixte", "metropole", "general", "a_verifier"},
}
SCORES = {"priorite", "importance", "frequence", "danger"}
FIELDS = set(ENUMS) | SCORES | {"resume"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    rows = json.loads(Path(path).read_text(encoding="utf-8"))
    require(isinstance(rows, list) and rows, f"{path}: tableau vide ou invalide")
    return rows


def pair(row):
    return row["id"], row["numero"]


def check_base(rows):
    require(all(isinstance(x, dict) and isinstance(x.get("local"), dict)
                and all(isinstance(x.get(k), str) and x[k]
                        for k in ("id", "numero")) for x in rows),
            "Corpus : id, numero ou local invalide")
    require(len({x["id"] for x in rows}) == len(rows), "Corpus : id en double")
    require(len({x["numero"] for x in rows}) == len(rows),
            "Corpus : numero en double")


def check_value(field, value):
    if field in ENUMS:
        return isinstance(value, str) and value in ENUMS[field]
    if field == "resume":
        return value is None or (
            isinstance(value, str) and bool(value.strip()))
    if field in SCORES:
        if not isinstance(value, dict) or set(value) != {"valeur", "justification"}:
            return False
        score = value["valeur"]
        allowed = (score is None and field != "priorite") or (
            type(score) is int and 0 <= score <= (2 if field == "priorite" else 5))
        why = value["justification"]
        return allowed and isinstance(why, str) and bool(why.strip())
    return False


def validate(field, rows, expected):
    require(field in FIELDS, f"Champ inconnu : {field}")
    require(len(rows) == len(expected),
            f"{field}: {len(rows)} résultats, {len(expected)} attendus")
    for row, article in zip(rows, expected):
        require(isinstance(row, dict) and set(row) == {"id", "numero", "local"}
                and pair(row) == pair(article),
                f"{field}: mauvais couple ou ordre à {pair(article)}")
        require(isinstance(row["local"], dict) and set(row["local"]) == {field}
                and check_value(field, row["local"][field]),
                f"{field}: valeur ou schéma invalide à {pair(article)}")


def scope(base, priority):
    if priority is None:
        return base
    require(all(check_value("priorite", x["local"].get("priorite")) for x in base),
            "Priorité absente ou invalide dans le corpus")
    selected = [x for x in base if x["local"]["priorite"]["valeur"] == priority]
    require(bool(selected), "Périmètre vide")
    return selected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--priority", type=int, choices=[0, 1, 2],
                        help="Périmètre explicite dans un corpus enrichi")
    parser.add_argument("mode", choices=["assemble", "merge"])
    parser.add_argument("base")
    parser.add_argument("inputs", nargs="+",
                        help="assemble : champ fichier... ; merge : champ=fichier...")
    args = parser.parse_args()
    base = read(args.base)
    check_base(base)
    expected = scope(base, args.priority)
    if args.mode == "assemble":
        field, *paths = args.inputs
        require(bool(paths), "Aucun lot fourni")
        rows = [row for path in paths for row in read(path)]
        validate(field, rows, expected)
        return rows

    fields = set()
    for spec in args.inputs:
        field, sep, path = spec.partition("=")
        require(sep and path and field in FIELDS and field not in fields,
                f"Entrée invalide ou répétée : {spec}")
        fields.add(field)
        require(all(field not in x["local"] for x in base),
                f"Champ déjà présent dans le corpus : {field}")
        rows = read(path)
        validate(field, rows, expected)
        for article, row in zip(expected, rows):
            article["local"][field] = row["local"][field]
    return base


if __name__ == "__main__":
    try:
        result = main()
        json.dump(result, sys.stdout, ensure_ascii=False, allow_nan=False)
        print()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        sys.exit(f"merge-local: {exc}")
