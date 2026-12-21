"""Contrôles de merge-001 depuis la racine du dépôt.

Mode preparation : vérifie la provenance et les lots, crée le manifeste.
Mode final : contrôle les trois sorties et l'intégrité des entrées.
"""
import collections
import hashlib
import json
from pathlib import Path
import re
import runpy
import statistics
import subprocess
import sys

WORK = Path(__file__).parent
BASE = Path("out/ceseda-text.json")
YAML = Path("src/ceseda-prompt.yaml")
MANIFEST = Path("codex/2026-12-20-resume/manifest.mk")
BASE_BLOB = "394b6764479dbef9fe9db095e82d73ea4ed82aea"
YAML_BLOB = "0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155"
FIELDS = ("type", "priorite", "territorialite", "resume")
merge = runpy.run_path("src/merge-local.py")


def blob(path):
    return subprocess.check_output(["git", "hash-object", str(path)], text=True).strip()


def fingerprints(path):
    return {"git_blob": blob(path),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def read(path):
    return merge["read"](path)


def save(path, data):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    temporary.replace(path)


def section(text, field):
    return re.search(r"^- id: " + field + r"\n.*?(?=^- id: |\Z)",
                     text, re.M | re.S).group().strip()


assert __debug__
assert blob(BASE) == BASE_BLOB and blob(YAML) == YAML_BLOB
base = read(BASE)
merge["check_base"](base)
assert len(base) == 2498
registry = Path("tasks.md").read_text()
bounds = re.findall(r"^- \[x\] Résumé, articles (\d+) à (\d+) — "
                    r"\[resume-(\d{3})\]", registry, re.M)
assert [n for _, _, n in bounds] == [f"{i:03}" for i in range(1, 13)]
inputs = {str(path): fingerprints(path) for path in (BASE, YAML)}
lots = []
rows = []
cursor = 0
for first, last, number in bounds:
    first, last = int(first), int(last)
    assert first == cursor + 1 and last >= first
    sheet = Path(f"tasks/resume-{number}.md").read_text()
    assert BASE_BLOB in sheet
    if number == "001":
        assert "Les 100 premiers articles" in sheet and (first, last) == (1, 100)
    else:
        assert f"Articles {first} à {last} inclus" in sheet
    paths = re.findall(r"\(\.\./(codex/[^)]+/resume\.json)\)", sheet)
    assert len(set(paths)) == 1, (number, paths)
    path = Path(paths[0])
    assert path.parent.name.endswith(f"-resume-{number}")
    assert list(Path("codex").glob(f"*-resume-{number}/resume.json")) == [path]
    expected = base[first - 1:last]
    data = read(path)
    merge["validate"]("resume", data, expected)
    assert expected[0]["numero"] in sheet and expected[-1]["numero"] in sheet
    for row in data:
        summary = row["local"]["resume"]
        assert isinstance(summary, str) and summary == summary.strip()
        assert 0 < len(summary.split()) < 120 and summary.endswith(".")
        assert not any(c in summary for c in "<>\n\t")
    checkpoints = sorted(path.parent.glob("lot-*.json"))
    assert [row for part in checkpoints for row in read(part)] == data
    volume = sum(len(a["local"]["texte"]) + len(a["local"]["nota_texte"] or "")
                 for a in expected)
    recorded = re.search(r"Volume texte et nota : ([\d\s ]+) caractères", sheet)
    assert int(re.sub(r"\s", "", recorded.group(1))) == volume
    metrics = fingerprints(path)
    inputs[str(path)] = metrics
    lots.append({"tache": f"resume-{number}", "debut": first, "fin": last,
                 "premier": expected[0]["numero"], "dernier": expected[-1]["numero"],
                 "effectif": len(data), "caracteres_entree": volume,
                 "checkpoints": len(checkpoints), "fichier": str(path), **metrics})
    rows.extend(data)
    cursor = last
assert cursor == 2498
merge["validate"]("resume", rows, base)
assert len({r["id"] for r in rows}) == 2498

origins = {
    "type": ("d78ce45", "1b1e646c12b7b693537acd4fcba43d9ab6205fe6"),
    "territorialite": ("7ba496d", "8931a38541a6603a4407ce6d1102c9b0dbcdffce"),
    "priorite": ("3b8f949", YAML_BLOB),
}
enrichments = {"resume": rows}
provenance = {}
for field, (commit, old_yaml) in origins.items():
    path = Path(f"out/{field}.json")
    data = read(path)
    merge["validate"](field, data, base)
    assert blob(path) == subprocess.check_output(
        ["git", "rev-parse", f"{commit}:{path}"], text=True).strip()
    old_text = subprocess.check_output(["git", "cat-file", "blob", old_yaml], text=True)
    # Les seules différences admises concernent les métadonnées descriptives.
    def comparable(text):
        return re.sub(r"^  (methode|portee|result): .*\n", "",
                      section(text, field), flags=re.M)
    assert comparable(old_text) == comparable(YAML.read_text())
    report = Path(f"md/{field}.md")
    assert BASE_BLOB in report.read_text() and old_yaml in report.read_text()
    metrics = fingerprints(path)
    inputs[str(path)] = metrics
    provenance[field] = {"commit": commit, "yaml": old_yaml,
                         "fichier": str(path), **metrics}
    enrichments[field] = data
assert Path("out/priorite-reprise.json").read_bytes() == Path("out/priorite.json").read_bytes()
inputs["out/priorite-reprise.json"] = fingerprints(Path("out/priorite-reprise.json"))
for article in base:
    assert not set(FIELDS).intersection(article["local"])

historical = {}
for name in ("resume", "importance", "frequence", "danger"):
    path = Path(f"out/{name}-partiel.json")
    data = read(path)
    assert len(data) == 158
    assert len({r["id"] for r in data}) == 158
    pairs = [merge["pair"](r) for r in data]
    assert all(pair in {merge["pair"](a) for a in base} for pair in pairs)
    historical[name] = pairs
    assert blob(path) == subprocess.check_output(
        ["git", "rev-parse", f"HEAD:{path}"], text=True).strip()
    inputs[str(path)] = fingerprints(path)
assert all(pairs == historical["resume"] for pairs in historical.values())
old = read("out/resume-partiel.json")
byid = {r["id"]: r for r in rows}
comparisons = [{"id": r["id"], "numero": r["numero"],
                "historique": r["local"]["resume"],
                "consolide": byid[r["id"]]["local"]["resume"]} for r in old]
words = [len(r["local"]["resume"].split()) for r in rows]
lengths = collections.Counter()
for n in words:
    label = "1–20" if n <= 20 else "21–40" if n <= 40 else "41–60" if n <= 60 else "61–80" if n <= 80 else "81–100" if n <= 100 else "101–119"
    lengths[label] += 1
priority = collections.Counter(r["local"]["priorite"]["valeur"] for r in enrichments["priorite"])
assert priority == {0: 325, 1: 886, 2: 1287}
assert collections.Counter(r["local"]["territorialite"] for r in enrichments["territorialite"]) == {
    "outre_mer": 402, "mixte": 34, "metropole": 11, "general": 2042, "a_verifier": 9}
manifest = f"RESUME_BASE_BLOB := {BASE_BLOB}\nRESUME_LOTS := " + " \\\n  ".join(lot["fichier"] for lot in lots) + "\n"
summary = {
    "corpus": BASE_BLOB, "yaml": YAML_BLOB, "lots": lots,
    "provenance_enrichissements": provenance, "entrees": inputs,
    "effectif": len(rows), "null": 0, "caracteres_entree": sum(x["caracteres_entree"] for x in lots),
    "mots": {"min": min(words), "mediane": statistics.median(words), "moyenne": round(statistics.mean(words), 2),
             "max": max(words), "total": sum(words), "distribution": dict(sorted(lengths.items()))},
    "identiques_historiques": sum(x["historique"] == x["consolide"] for x in comparisons),
    "comparaisons_historiques": len(comparisons),
    "priorite": dict(priority),
    "type": dict(collections.Counter(r["local"]["type"] for r in enrichments["type"])),
    "territorialite": dict(collections.Counter(r["local"]["territorialite"] for r in enrichments["territorialite"])),
}
if sys.argv[1] == "preparation":
    assert not MANIFEST.exists() or MANIFEST.read_text() == manifest
    if not MANIFEST.exists():
        temporary = MANIFEST.with_suffix(".tmp")
        temporary.write_text(manifest)
        temporary.replace(MANIFEST)
    save(WORK / "provenance.json", summary)
    save(WORK / "comparaison-historique.json", comparisons)
else:
    assert sys.argv[1] == "final"
    previous = json.loads((WORK / "provenance.json").read_text())
    assert previous["entrees"] == inputs
    assert MANIFEST.read_text() == manifest
    assert read("out/resume.json") == rows
    merged = read("out/ceseda-text+local.json")
    assert len(merged) == len(base)
    selected = []
    p2_territory = collections.Counter()
    for i, article in enumerate(merged):
        local = article["local"]
        for field in FIELDS:
            assert local[field] == enrichments[field][i]["local"][field]
        if local["priorite"]["valeur"] == 2:
            selected.append({"id": article["id"], "numero": article["numero"],
                             "chemin": article["chemin"], "local": {"resume": local["resume"]}})
            p2_territory[local["territorialite"]] += 1
        for field in FIELDS:
            del local[field]
    assert merged == base
    assert len(selected) == 1287 and read("tmp/ceseda-p2-resume.json") == selected
    summary["p2_territorialite"] = dict(p2_territory)
    summary["sorties"] = {path: fingerprints(Path(path)) for path in (
        "out/resume.json", "out/ceseda-text+local.json", "tmp/ceseda-p2-resume.json")}
    save(WORK / "provenance.json", summary)
print(json.dumps({k: v for k, v in summary.items() if k not in {"entrees", "lots", "provenance_enrichissements"}}, ensure_ascii=False, indent=2))
