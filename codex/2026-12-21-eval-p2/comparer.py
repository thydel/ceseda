"""Comparaison des deux passages validés, sans réévaluation ni fusion."""
import collections
import json
from pathlib import Path
import runpy
import statistics
import sys

ROOT = Path(__file__).parent
MERGE = runpy.run_path("src/merge-local.py")
field, folder = sys.argv[1:]
work = Path(folder)
manifest = MERGE["read"](ROOT / "manifest.json")
full = MERGE["read"](work / "texte.json")
summary = MERGE["read"](work / "resume.json")
MERGE["validate"](field, full, manifest)
MERGE["validate"](field, summary, manifest)
assert len(manifest) == len({x["id"] for x in manifest}) == 100
historical = {x["id"]: x for x in MERGE["read"](f"out/{field}-partiel.json")}
stress_ids = {x["id"] for x in json.loads((ROOT / "provenance.json").read_text())["stress"]}
comparison = []
for i, (a, b) in enumerate(zip(full, summary), 1):
    x, y = a["local"][field], b["local"][field]
    v, w = x["valeur"], y["valeur"]
    h = historical.get(a["id"])
    if h is not None:
        assert MERGE["pair"](h) == MERGE["pair"](a)
    comparison.append({"rang": i, "id": a["id"], "numero": a["numero"],
                       "stress": a["id"] in stress_ids,
                       "texte": x, "resume": y,
                       "ecart": w-v if v is not None and w is not None else None,
                       "historique": h["local"][field] if h is not None else None})


def metrics(rows):
    valid = [r for r in rows if r["ecart"] is not None]
    diffs = [r["ecart"] for r in valid]
    def counts(values):
        return {str(k) if k is not None else "null": n
                for k, n in collections.Counter(values).items()}
    v = [r["texte"]["valeur"] for r in rows]
    w = [r["resume"]["valeur"] for r in rows]
    return {"effectif": len(rows), "numeriques": len(valid),
            "distribution_texte": counts(v), "distribution_resume": counts(w),
            "null_texte": v.count(None), "null_resume": w.count(None),
            "null_deux": sum(a is None and b is None for a, b in zip(v, w)),
            "accord_exact": diffs.count(0),
            "accord_a_un_point": sum(abs(d) <= 1 for d in diffs),
            "ecarts_signes": counts(diffs), "ecarts_absolus": counts(map(abs, diffs)),
            "moyenne_signee": statistics.mean(diffs) if diffs else None,
            "moyenne_absolue": statistics.mean(map(abs, diffs)) if diffs else None,
            "ecarts_ge_2": [r["numero"] for r in valid if abs(r["ecart"]) >= 2],
            "eleves_sous_estimes": [r["numero"] for r in valid
                                   if r["texte"]["valeur"] >= 4 and r["ecart"] < 0],
            "paires": {str(a): counts(b for x, b in zip(v, w) if x == a)
                       for a in range(6)}}


result = {"ensemble": metrics(comparison),
          "hors_stress": metrics([r for r in comparison if not r["stress"]]),
          "stress": [r for r in comparison if r["stress"]],
          "historique": [r for r in comparison if r["historique"] is not None]}
for name, data in [("comparaison.json", comparison), ("statistiques.json", result)]:
    path = work / name
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n")
    temp.replace(path)
print(json.dumps(result, ensure_ascii=False, indent=2))
