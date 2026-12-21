#!/usr/bin/env python3
"""ChatGPT — consolidation déterministe du périmètre P2 hors outre_mer."""
import collections
import copy
import hashlib
import json
from pathlib import Path
import runpy
import sys
import tempfile

CHECK = runpy.run_path(str(Path(__file__).with_name("scores-p2.py")))
require, pair, validate = (CHECK[k] for k in ("require", "pair", "validate"))
FIELDS = CHECK["FIELDS"]
COMMON = Path("codex/2026-12-21-scores-p2")
BASE = Path("out/ceseda-text+local.json")
OUT = Path("out/ceseda-text+local-p2.json")


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def blob(path):
    data = Path(path).read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def pinned(path, sha):
    require(blob(path) == sha, f"Empreinte invalide : {path}")
    return read(path)


def check_returns(rows, expected):
    pairs = {pair(a) for a in expected}
    seen = set()
    for r in rows:
        require(set(r) == {"id", "numero", "critere", "motif"}
                and pair(r) in pairs and r["critere"] in FIELDS
                and isinstance(r["motif"], str) and r["motif"].strip(),
                f"Retour invalide : {r}")
        key = (r["id"], r["critere"])
        require(key not in seen, f"Retour dupliqué : {key}")
        seen.add(key)


def collect(projection, lots):
    rows, returns = [], []
    cursor = 1
    for lot in lots:
        first, last = lot["first"], lot["last"]
        require(first == cursor and first <= last, "Bornes non contiguës")
        folder = Path(lot["dir"])
        scores = pinned(folder / "scores.json", lot["scores"])
        traces = pinned(folder / "retours.json", lot["retours"])
        validate(projection, first, last, scores)
        check_returns(traces, projection[first - 1:last])
        checkpoints, traceparts = [], []
        pos = first
        for path in sorted(folder.glob("lot-*.json")):
            a, b = map(int, path.stem.split("-")[1:])
            require(a == pos and a <= b <= last, f"Bornes : {path}")
            part = read(path)
            trace = read(folder / f"retours-{a:04}-{b:04}.json")
            validate(projection, a, b, part)
            check_returns(trace, projection[a - 1:b])
            checkpoints.extend(part)
            traceparts.extend(trace)
            pos = b + 1
        require(pos == last + 1 and checkpoints == scores
                and traceparts == traces, f"Checkpoints divergents : {folder}")
        rows.extend(scores)
        returns.extend(traces)
        cursor = last + 1
    require(cursor == len(projection) + 1, "Couverture incomplète")
    validate(projection, 1, len(projection), rows)
    check_returns(returns, projection)
    return rows, returns


def fuse(base, projection, scores):
    validate(projection, 1, len(projection), scores)
    require(CHECK["project"](base) == projection, "Projection divergente")
    byid = {a["id"]: a for a in scores}
    result = copy.deepcopy(base)
    for original, a in zip(base, result):
        require(not set(FIELDS).intersection(a["local"]), "Champ déjà présent")
        score = byid.get(a["id"])
        if score is not None:
            require(pair(score) == pair(a), "Couple divergent")
            a["local"].update(score["local"])
            stripped = {k: v for k, v in a["local"].items() if k not in FIELDS}
            require(stripped == original["local"], "Source altérée")
        else:
            require(a == original, "Article hors périmètre modifié")
    return result


def distribution(rows):
    return {f: {str(k) if k is not None else "null":
                sum(a["local"][f]["valeur"] == k for a in rows)
                for k in (*range(6), None)} for f in FIELDS}


def statistics(base, rows, returns):
    byid = {a["id"]: a for a in base}
    groups = collections.defaultdict(list)
    for a in rows:
        groups[byid[a["id"]]["local"]["territorialite"]].append(a)
    stats = {
        "articles": len(rows), "criteres": len(rows) * 3,
        "hors_perimetre": len(base) - len(rows),
        "distributions": distribution(rows),
        "par_territorialite": {
            k: {"articles": len(v), "distributions": distribution(v)}
            for k, v in sorted(groups.items())},
        "retours": {"traces": len(returns),
                    "articles": len({r["id"] for r in returns}),
                    "par_critere": dict(collections.Counter(
                        r["critere"] for r in returns))},
    }
    # Matrices conjointes : aucune pondération ni sélection imposée.
    stats["combinaisons"] = [
        {**dict(zip(FIELDS, k)), "articles": n}
        for k, n in sorted(collections.Counter(
            tuple(a["local"][f]["valeur"] for f in FIELDS) for a in rows
        ).items(), key=lambda kv: tuple(-1 if k is None else k for k in kv[0]))]
    return stats


def publish(outputs):
    # Tout est validé avant la moindre écriture ; pas d'écrasement divergent.
    encoded = {path: (json.dumps(data, ensure_ascii=False, indent=2,
                                 allow_nan=False) + "\n").encode()
               for path, data in outputs.items()}
    for path, raw in encoded.items():
        require(not path.exists() or path.read_bytes() == raw,
                f"Sortie existante différente, préserver : {path}")
    for path, raw in encoded.items():
        if path.exists():
            continue
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
            tmp.write(raw)
        p = Path(tmp.name)
        p.chmod(0o644)
        p.replace(path)


def history(rows):
    result = {}
    for field in FIELDS:
        old = {pair(a): a["local"][field]
               for a in read(f"out/{field}-partiel.json")}
        compared = [(old[pair(a)], a["local"][field]["valeur"])
                    for a in rows if pair(a) in old]
        numeric = [(x, y) for x, y in compared
                   if type(x) is int and type(y) is int]
        result[field] = {
            "communs": len(compared), "paires_numeriques": len(numeric),
            "accord_exact": sum(x == y for x, y in numeric),
            "accord_a_un_point": sum(abs(x - y) <= 1 for x, y in numeric),
            "ecarts_ge_2": sum(abs(x - y) >= 2 for x, y in numeric)}
    return result


def main():
    info = read(COMMON / "provenance.json")
    for path, sha in info["sources"].items():
        require(blob(path) == sha, f"Source divergente : {path}")
    base = read(BASE)
    projection = pinned(COMMON / "projection.json", info["projection"])
    manifest = pinned(COMMON / "manifest.json", info["manifest"])
    require(manifest == [{"id": a["id"], "numero": a["numero"]}
                         for a in projection], "Manifeste divergent")
    lots = read(COMMON / "merge-manifest.json")["lots"]
    rows, returns = collect(projection, lots)
    merged = fuse(base, projection, rows)
    stats = statistics(base, rows, returns)
    stats["historique"] = history(rows)
    stats["provenance"] = {"sources": info["sources"], "lots": lots,
                           "projection": info["projection"],
                           "manifest": info["manifest"]}
    publish({OUT: merged, COMMON / "scores.json": rows,
             COMMON / "retours.json": returns, COMMON / "statistiques.json": stats})
    print(json.dumps({k: stats[k] for k in
                      ("articles", "criteres", "hors_perimetre", "retours",
                       "distributions", "historique")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        sys.exit(f"merge-scores-p2: {exc}")
