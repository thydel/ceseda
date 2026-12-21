"""Lecture, checkpoints et assemblage des triplets P2, sans inférence.

Depuis la racine : lots.py prepare
lots.py lire PREMIER DERNIER ; lots.py retour RANG
lots.py lot DOSSIER PREMIER DERNIER (stdin : numero|I|justif|F|justif|D|justif)
Les lignes de retour sont préfixées RETOUR|numero|critere|motif.
lots.py assembler DOSSIER PREMIER DERNIER
"""
import collections
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

ROOT = Path(__file__).parent
SOURCE = Path("out/ceseda-text+local.json")
SOURCES = {
    str(SOURCE): "e21300f83912bea2ff5a211f778bb3f8b7ce531f",
    "src/ceseda-prompt.yaml": "0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155",
    "src/ceseda-p2-prompt.yaml": "780c9cba61f1e39ad8afdc56baf3510dc7122f15",
}
SCORE = runpy.run_path("src/scores-p2.py")
FIELDS = SCORE["FIELDS"]
read = SCORE["read"]
pair = SCORE["pair"]
assert __debug__


def blob(path):
    return subprocess.check_output(["git", "hash-object", str(path)], text=True).strip()


def save(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        subprocess.run(["jq", "."], input=json.dumps(data, ensure_ascii=False).encode(),
                       stdout=tmp, check=True)
    file = Path(tmp.name)
    assert json.loads(file.read_text()) == data
    if path.exists():
        assert file.read_bytes() == path.read_bytes(), path
        file.unlink()
    else:
        file.chmod(0o644)
        file.replace(path)


def prepare():
    assert all(blob(path) == expected for path, expected in SOURCES.items())
    projection = SCORE["project"](read(SOURCE))
    save(ROOT / "projection.json", projection)
    manifest = [{"id": a["id"], "numero": a["numero"]} for a in projection]
    save(ROOT / "manifest.json", manifest)
    save(ROOT / "provenance.json", {"sources": SOURCES, "effectif": len(projection),
         "projection": blob(ROOT / "projection.json"), "manifest": blob(ROOT / "manifest.json")})
    print("Projection:", len(projection), "articles")


def check_returns(returns, expected):
    pairs = {pair(a) for a in expected}
    seen = set()
    for r in returns:
        assert set(r) == {"id", "numero", "critere", "motif"}
        assert pair(r) in pairs and r["critere"] in FIELDS and r["motif"].strip()
        key = (r["id"], r["critere"])
        assert key not in seen
        seen.add(key)


def main():
    mode, *args = sys.argv[1:]
    if mode == "prepare":
        prepare()
        return
    projection = read(ROOT / "projection.json")
    if mode == "lire":
        first, last = map(int, args)
        assert 1 <= first <= last <= len(projection)
        for i, a in enumerate(projection[first-1:last], first):
            print(i, a["numero"], a["id"], " / ".join(a["chemin"]))
            print(a["local"]["resume"])
        return
    if mode == "retour":
        rank = int(args[0])
        assert 1 <= rank <= len(projection)
        a = projection[rank-1]
        source = next(x for x in read(SOURCE) if x["id"] == a["id"])
        assert pair(source) == pair(a)
        print(rank, source["numero"], source["id"])
        print(source["local"]["texte"])
        if source["local"]["nota_texte"]:
            print("NOTA:", source["local"]["nota_texte"])
        return
    folder, first, last = args
    first, last = int(first), int(last)
    work = Path(folder)
    expected = projection[first-1:last]
    assert 1 <= first <= last <= len(projection)
    if mode == "lot":
        rows, returns = [], []
        by_number = {a["numero"]: a for a in expected}
        for line in sys.stdin:
            parts = line.strip().split("|")
            if parts[0] == "RETOUR":
                _, number, field, reason = parts
                returns.append({"id": by_number[number]["id"], "numero": number,
                                "critere": field, "motif": reason})
                continue
            number, *values = parts
            assert len(values) == 6
            local = {}
            for field, raw, why in zip(FIELDS, values[::2], values[1::2]):
                local[field] = {"valeur": None if raw == "null" else int(raw),
                                "justification": why}
            rows.append({"id": by_number[number]["id"], "numero": number, "local": local})
        SCORE["validate"](projection, first, last, rows)
        check_returns(returns, expected)
        save(work / f"retours-{first:04}-{last:04}.json", returns)
        save(work / f"lot-{first:04}-{last:04}.json", rows)
        print("OK", first, last, len(returns), "retours par critère")
        return
    assert mode == "assembler"
    rows, returns = [], []
    cursor = first
    for path in sorted(work.glob("lot-*.json")):
        a, b = map(int, path.stem.split("-")[1:])
        assert a == cursor
        lot = read(path)
        SCORE["validate"](projection, a, b, lot)
        trace = json.loads((work / f"retours-{a:04}-{b:04}.json").read_text())
        check_returns(trace, projection[a-1:b])
        rows.extend(lot)
        returns.extend(trace)
        cursor = b + 1
    assert cursor == last + 1
    SCORE["validate"](projection, first, last, rows)
    check_returns(returns, expected)
    info = json.loads((ROOT / "provenance.json").read_text())
    assert all(blob(path) == expected for path, expected in SOURCES.items())
    assert blob(ROOT / "projection.json") == info["projection"]
    assert blob(ROOT / "manifest.json") == info["manifest"]
    save(work / "scores.json", rows)
    save(work / "retours.json", returns)
    print("Articles", len(rows), "Résumé caractères",
          sum(len(a["local"]["resume"] or "") for a in expected))
    print("Bornes", pair(expected[0]), pair(expected[-1]))
    for field in FIELDS:
        print(field, collections.Counter(a["local"][field]["valeur"] for a in rows))
    print("Retours", len(returns), "articles", len({r["id"] for r in returns}),
          collections.Counter(r["critere"] for r in returns))


if __name__ == "__main__":
    main()
