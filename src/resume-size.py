#!/usr/bin/env python3
"""ChatGPT — mesure de compression des résumés, par caractères Unicode."""
import argparse
import json
import statistics
from pathlib import Path


def analyze(rows, threshold):
    ratios = {"texte": [], "texte_nota": []}
    near = []
    absent = {"resume": 0, "texte_vide": 0, "texte_nota_vide": 0}
    totals = {"resume": 0, "texte": 0, "texte_nota": 0}
    for a in rows:
        local = a["local"]
        t = len(local["texte"] or "")
        tn = t + len(local["nota_texte"] or "")
        r = local["resume"]
        if r is None:
            absent["resume"] += 1
            continue
        n = len(r)
        totals["resume"] += n
        totals["texte"] += t
        totals["texte_nota"] += tn
        item = {"id": a["id"], "numero": a["numero"],
                "caracteres_resume": n, "caracteres_texte": t,
                "caracteres_texte_nota": tn}
        for k, length in (("texte", t), ("texte_nota", tn)):
            ratio = n / length if length else None
            item["ratio_" + k] = round(ratio, 4) if ratio is not None else None
            if ratio is None:
                absent[k + "_vide"] += 1
            else:
                ratios[k].append(ratio)
        if any(length and n / length >= threshold for length in (t, tn)):
            near.append(item)
    counts = {}
    for k, vals in ratios.items():
        counts[k] = {"comparables": len(vals),
                     "ratio_median": round(statistics.median(vals), 4) if vals else None,
                     "ratio_global": round(totals["resume"] / totals[k], 4)
                     if totals[k] else None,
                     "ge_80_pct": sum(x >= .8 for x in vals),
                     "ge_90_pct": sum(x >= .9 for x in vals),
                     "ge_100_pct": sum(x >= 1 for x in vals),
                     "ge_seuil": sum(x >= threshold for x in vals)}
    return {"articles": len(rows), "non_comparables": absent,
            "caracteres": totals, "comparaisons": counts,
            "articles_au_seuil": sorted(near, key=lambda a:
                -(a["ratio_texte"] if a["ratio_texte"] is not None
                  else a["ratio_texte_nota"]))}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("corpus")
    p.add_argument("--threshold", type=float, default=.8,
                   help="ratio résumé/source ; 0.8 = 80 %%")
    args = p.parse_args()
    if not 0 < args.threshold <= 1:
        p.error("seuil attendu dans ]0, 1]")
    rows = json.loads(Path(args.corpus).read_text())
    selected = [a for a in rows if a["local"]["priorite"]["valeur"] == 2
                and a["local"]["territorialite"] != "outre_mer"]
    result = {"seuil": args.threshold, "unite": "caracteres Unicode",
              "corpus": analyze(rows, args.threshold),
              "p2_hors_outre_mer": analyze(selected, args.threshold)}
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
