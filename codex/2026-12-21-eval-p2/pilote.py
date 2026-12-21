"""Outils de projection et validation pour les pilotes comparatifs P2.

Depuis la racine : pilote.py preparation
pilote.py lire DOSSIER CRITERE PASSAGE a b
pilote.py lot DOSSIER CRITERE PASSAGE a b (numero|note|justification)
pilote.py verifier DOSSIER CRITERE PASSAGE
Les indices a, b sont relatifs à la projection (0 inclus, b exclu).
"""
import collections
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile

ROOT = Path(__file__).parent
MERGE = runpy.run_path("src/merge-local.py")
EXPECTED = {
    "out/ceseda-text.json": "394b6764479dbef9fe9db095e82d73ea4ed82aea",
    "out/priorite.json": "f933188433450a71efa0fce9b46849816d3ef535",
    "out/resume.json": "1d8e6183cbf3d9cfa7bc4b0fab393ee9d14305bd",
    "out/ceseda-text+local.json": "e21300f83912bea2ff5a211f778bb3f8b7ce531f",
    "src/ceseda-prompt.yaml": "0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155",
}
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
        assert path.read_bytes() == file.read_bytes(), path
        file.unlink()
    else:
        file.chmod(0o644)
        file.replace(path)


def project(row, fields):
    return {"id": row["id"], "numero": row["numero"], "chemin": row["chemin"],
            "local": {key: row["local"][key] for key in fields}}


def prepare():
    assert all(blob(path) == expected for path, expected in EXPECTED.items())
    corpus = MERGE["read"]("out/ceseda-text+local.json")
    base = MERGE["read"]("out/ceseda-text.json")
    MERGE["check_base"](base)
    assert len(corpus) == len(base) == 2498
    for field in ("priorite", "resume"):
        rows = MERGE["read"](f"out/{field}.json")
        MERGE["validate"](field, rows, base)
        assert all(a["local"][field] == b["local"][field] for a, b in zip(corpus, rows))
    for a, b in zip(corpus, base):
        assert project(a, ("texte", "nota_texte")) == project(b, ("texte", "nota_texte"))
    p2 = MERGE["scope"](corpus, 2)
    assert len(p2) == 1287
    stress_names = {"L446-2", "Annexe 1"}
    stress = [a for a in p2 if a["numero"] in stress_names]
    assert len(stress) == 2
    def length(a):
        return len(a["local"]["texte"]) + len(a["local"]["nota_texte"] or "")
    ordinary = sorted((a for a in p2 if a["numero"] not in stress_names),
                      key=lambda a: (length(a), a["id"]))
    selected = {ordinary[(2*i+1)*len(ordinary)//196]["id"] for i in range(98)}
    selected.update(a["id"] for a in stress)
    sample = [a for a in p2 if a["id"] in selected]
    assert len(sample) == 100
    assert sum(map(length, sample)) == 133499
    manifest = [{"id": a["id"], "numero": a["numero"]} for a in sample]
    save(ROOT / "manifest.json", manifest)
    save(ROOT / "texte.json", [project(a, ("texte", "nota_texte")) for a in sample])
    save(ROOT / "resume.json", [project(a, ("resume",)) for a in sample])
    info = {"blobs": EXPECTED,
            "population": len(p2), "effectif": len(sample),
            "texte_nota_caracteres": sum(map(length, sample)),
            "resume_caracteres": sum(len(a["local"]["resume"]) for a in sample),
            "stress": [{"rang": i+1, "id": a["id"], "numero": a["numero"],
                        "caracteres": length(a)} for i, a in enumerate(sample)
                       if a["numero"] in stress_names],
            "projections": {name: blob(ROOT / name) for name in
                            ("manifest.json", "texte.json", "resume.json")}}
    save(ROOT / "provenance.json", info)
    print(json.dumps(info, ensure_ascii=False, indent=2))


def passage():
    mode, folder, field, variant, *bounds = sys.argv[1:]
    assert variant in {"texte", "resume"}
    assert field in {"importance", "frequence", "danger"}
    work = Path(folder)
    source = MERGE["read"](ROOT / f"{variant}.json")
    manifest = MERGE["read"](ROOT / "manifest.json")
    assert len(source) == len(manifest) == 100
    assert [MERGE["pair"](a) for a in source] == [MERGE["pair"](a) for a in manifest]
    if mode == "verifier":
        rows = [r for f in sorted(work.glob(f"{variant}-lot-*.json")) for r in MERGE["read"](f)]
        MERGE["validate"](field, rows, source)
        save(work / f"{variant}.json", rows)
        print(len(rows), collections.Counter(r["local"][field]["valeur"] for r in rows))
        return
    a, b = map(int, bounds)
    assert 0 <= a < b <= len(source)
    subset = source[a:b]
    if mode == "lire":
        for i, item in enumerate(subset, a+1):
            print(f"{i} {item['numero']} {item['id']}")
            print(" / ".join(item["chemin"]))
            for name, value in item["local"].items():
                if value:
                    print(f"{name}: {value}")
        return
    assert mode == "lot"
    rows = []
    for line in sys.stdin:
        number, raw, why = line.strip().split("|", 2)
        value = None if raw == "null" else int(raw)
        assert why.strip() == why and not any(c in why for c in "<>\t\n")
        rows.append({"id": subset[len(rows)]["id"], "numero": number,
                     "local": {field: {"valeur": value, "justification": why}}})
    MERGE["validate"](field, rows, subset)
    save(work / f"{variant}-lot-{a+1:03}-{b:03}.json", rows)
    print(b, source[b]["id"] if b < len(source) else None)


if sys.argv[1] == "preparation":
    prepare()
else:
    passage()
