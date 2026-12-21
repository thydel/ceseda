# merge-001 — provenance et contrôles

21 décembre 2026 — Codex. Les douze fiches de production sont cochées et
leurs bornes, volumes, résultats et checkpoints correspondent au corpus.

Corpus : `394b6764479dbef9fe9db095e82d73ea4ed82aea`.
YAML des résumés : `0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`.

## Lots finaux

| Lot | Rangs source | Effectif | Blob Git |
| --- | --- | ---: | --- |
| [resume-001](../../codex/2026-12-20-resume-001/resume.json) | 1–100 | 100 | `17b3c9c0116f946df34e7bf87857bfcfb6aaea86` |
| [resume-002](../../codex/2026-12-20-resume-002/resume.json) | 101–200 | 100 | `831fdea6bd11766857b61e08cdb25dfc3bc6f2a7` |
| [resume-003](../../codex/2026-12-20-resume-003/resume.json) | 201–300 | 100 | `dd8149c72fcf93b905b3d64fdab6f7f91a139166` |
| [resume-004](../../codex/2026-12-20-resume-004/resume.json) | 301–400 | 100 | `e015175f76fb999cb8db882bbb3e48e1ae666891` |
| [resume-005](../../codex/2026-12-20-resume-005/resume.json) | 401–500 | 100 | `5e4e9ae938702d95b0c10e7b64db016384654753` |
| [resume-006](../../codex/2026-12-21-resume-006/resume.json) | 501–1000 | 500 | `25aa7aadc0f88a0caa448618e0ce12c2cb67a7b4` |
| [resume-007](../../codex/2026-12-21-resume-007/resume.json) | 1001–1400 | 400 | `a2af8238f24a27fd305991bdcb405f0b2274b150` |
| [resume-008](../../codex/2026-12-21-resume-008/resume.json) | 1401–1800 | 400 | `c2a8b7206ed06e55e0418f71bc663ff7da4c21b4` |
| [resume-009](../../codex/2026-12-21-resume-009/resume.json) | 1801–2200 | 400 | `4656ae722d468824febd41521740d3dee6615fbd` |
| [resume-010](../../codex/2026-12-21-resume-010/resume.json) | 2201–2495 | 295 | `4300413658fdb168ccf4f2a6e733d60cae8b3f3f` |
| [resume-011](../../codex/2026-12-21-resume-011/resume.json) | 2496–2496 | 1 | `39fab5e3ba29cc4d087daa8ee201c04ed89aa911` |
| [resume-012](../../codex/2026-12-21-resume-012/resume.json) | 2497–2498 | 2 | `153ebb263c84a732fa11878c665216837855cd0c` |

Les empreintes SHA-256, effectifs, bornes, volumes et chemins exacts
figurent dans [provenance.json](provenance.json).

## Enrichissements préexistants

| Champ | Commit de production | Blob Git de la sortie | YAML historique |
| --- | --- | --- | --- |
| [type](../../out/type.json) | `d78ce45` | `69f8b28d2c7a55de5d34e578fdeae381b8f23716` | `1b1e646c12b7b693537acd4fcba43d9ab6205fe6` |
| [territorialite](../../out/territorialite.json) | `7ba496d` | `bf852d31c1e3f1da708eb084ccdc965e195c641d` | `8931a38541a6603a4407ce6d1102c9b0dbcdffce` |
| [priorite](../../out/priorite.json) | `3b8f949` | `f933188433450a71efa0fce9b46849816d3ef535` | `0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155` |

Les entrées des anciens YAML pour type et territorialité diffèrent de
celles du YAML courant uniquement par les métadonnées methode, portee
et result. Les schémas, consignes et valeurs sont identiques. La
priorité est identique à priorite-reprise.json. Les trois sorties
correspondent à leurs commits de production et aux rapports
[type](../../md/type.md), [priorité](../../md/priorite.md) et
[territorialité](../../md/territorialite.md).

## Sorties et contrôles

- [Manifeste](../2026-12-20-resume/manifest.mk) des douze lots, dans l'ordre.
- [Résumés complets](../../out/resume.json) : 2 498 objets.
- [Corpus enrichi](../../out/ceseda-text+local.json) : 2 498 objets.
- Projection `tmp/ceseda-p2-resume.json` : 1 287 objets.
- [Contrôle indépendant](controle.py) : provenance, schémas, bornes,
  valeurs, unicité et identité des données, couverture P2 exacte.
- [Comparaison historique](comparaison-historique.json) des 158 couples
  à la sortie complète. Les 158 formulations ont changé.

Les quatre tests de merge-local.py passent. Les trois cibles Make
ont produit les fichiers attendus puis une seconde invocation de
chacune a constaté que tout était à jour, sans recette exécutée
ni modification des dates de sortie.

Contrôle indépendant après fusion : retrait des quatre champs
ajoutés restitue exactement les objets du corpus source, et leurs
valeurs correspondent aux quatre sorties d'origine. Les empreintes
des entrées et fichiers historiques sont inchangées. Aucun doublon
d'identifiant, de numéro ou de chaîne de résumé. Le champ priorite
reste celui du classement initial ; filtre territorial absent.

Pour les limites sémantiques et les statistiques, voir
[le bilan consolidé](../../md/resume.md).
