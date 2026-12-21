# scores-p2-007 — 36 articles, trois critères

## Budget et arrêt

36 articles, 108 valeurs motivées ; 12 915 caractères de résumé
(hors métadonnées, éventuels retours au texte et justifications).
Estimation prudente 4 à 8 points de quota 5 h, extrapolée de la
fourchette initiale du lot 001, non de sa consommation mesurée.
L'opérateur décide du lancement selon les quotas disponibles.
Relever quotas 5 h et hebdomadaire avant/après, reset, modèle, durée et
crédits éventuels. Ne pas engager de crédits supplémentaires.

- 5-hour limit 17% left / 13% left
- Weekly limit 12% left / 11% left

## Périmètre

Prérequis : [scores-p2-006](scores-p2-006.md) validée.
Rangs 1101 à 1136 inclus de la projection P2 hors outre_mer, dans l'ordre
source, de R754-13 (LEGIARTI000042805116) à
Annexe 12 (LEGIARTI000049995927).
Fin de la projection des 1 136 articles.

Réutiliser exclusivement le dossier commun
[codex/2026-12-21-scores-p2](../codex/2026-12-21-scores-p2/),
sa [provenance](../codex/2026-12-21-scores-p2/provenance.json),
sa [projection](../codex/2026-12-21-scores-p2/projection.json) et son
[manifeste](../codex/2026-12-21-scores-p2/manifest.json).
Vérifier leurs empreintes et les trois sources au démarrage, sans
régénérer la projection. Contrôler que les tâches précédentes couvrent
exactement 1 à 1100, sans recouvrement ni lacune.

## Exécution

Lire [AGENTS.md](../AGENTS.md), le [plan](deck-p2.md) et la
[variante YAML](../src/ceseda-p2-prompt.yaml). Appliquer le protocole
du [lot 001](scores-p2-001.md), mais uniquement les bornes ci-dessus.
Réutiliser [lots.py](../codex/2026-12-21-scores-p2/lots.py) pour les
lectures par sous-lot, retours ciblés, validations, checkpoints et
assemblage. Commencer par des sous-lots de dix articles, ajuster selon
le volume. Ne lire ni les scores précédents ni les pilotes avant de
noter. Aucun passage exploratoire ni nouvelle comparaison.

Créer codex/YYYY-MM-DD-scores-p2-007/ à la date du premier lancement ; reprendre
les checkpoints existants si nécessaire. Les trois critères restent
distincts, sans déduction de l'un à partir d'un autre. Consigner les
retours ciblés au texte et nota par id/critere/motif. Ne pas relire le
corpus entier dans le contexte du modèle.

Valider chaque sous-lot ; à la fin, assembler via :

```sh
python3 codex/2026-12-21-scores-p2/lots.py assembler DOSSIER 1101 1136
```

Remplacer DOSSIER par son chemin réel. Contrôler les bornes, les 36
couples et 108 notes (null inclus), les justifications, les traces, la
concaténation des checkpoints et les empreintes des sources.

## Livrables

scores.json, retours.json, checkpoints, rapport du lot et mise à jour
du [bilan de série](../md/scores-p2.md), de cette fiche, du registre et
du journal. Rapporter les distributions, volumes, retours, limites,
durée et mesures de quota disponibles. Arrêt après 36 articles validés.
La fusion reste une tâche distincte à autoriser.
Ne pas fusionner, ne pas générer le deck ni modifier les fichiers
historiques ou canoniques. Ne pas exécuter git add, commit ou push.

## Prompt Codex

```text
Read AGENTS.md and execute only tasks/scores-p2-007.md.
Use the existing shared P2 projection and tools. Process only ranks
1101 through 1136, with three scores per article and targeted fallback.
Validate checkpoints, resume without repeating completed articles,
and stop after 36 validated articles. No other task, merge or git write.
```

## Bilan du 21 décembre 2026

**TL;DR** — Tâche achevée, 36 / 36 articles validés, 108 valeurs,
quatre checkpoints. Dix traces de retour sur neuf articles, deux null
motivés en danger (R754-13 et Annexe 1). Durée jusqu'à validation
assemblée de 1 min 53 s. Quotas finaux non observés. Production des
1 136 articles terminée ; fusion à autoriser séparément.

Dossier de travail [codex/2026-12-21-scores-p2-007](../codex/2026-12-21-scores-p2-007/)
et dossier commun indiqués ci-dessus. Livrables :
[scores.json](../codex/2026-12-21-scores-p2-007/scores.json),
[retours.json](../codex/2026-12-21-scores-p2-007/retours.json),
[rapport](../codex/2026-12-21-scores-p2-007/rapport.md).

Les empreintes des sources et la couverture exacte de la projection
1101 à 1136 sont validées, en continuité avec les six lots précédents.
12 915 caractères de résumé et 29 359 de texte et nota ciblés.
Le rapport détaille les distributions, les renvois insuffisamment
explicités et les limites des annexes. Les mesures initiales de
quota restent inscrites dans la section Budget et arrêt.
Arrêt à la borne prescrite.
