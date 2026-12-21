# scores-p2-004 — 200 articles, trois critères

## Budget et arrêt

200 articles, 600 valeurs motivées ; 55 617 caractères de résumé
(hors métadonnées, éventuels retours au texte et justifications).
Estimation prudente 20 à 40 points de quota 5 h, extrapolée de la
fourchette initiale du lot 001, non de sa consommation mesurée.
L'opérateur décide du lancement selon les quotas disponibles.
Relever quotas 5 h et hebdomadaire avant/après, reset, modèle, durée et
crédits éventuels. Ne pas engager de crédits supplémentaires.

- 5-hour limit 78% left / 51% left
- Weekly limit 21% left / 17% left

## Périmètre

Prérequis : [scores-p2-003](scores-p2-003.md) validée.
Rangs 501 à 700 inclus de la projection P2 hors outre_mer, dans l'ordre
source, de L722-2 (LEGIARTI000042775230) à
R312-10 (LEGIARTI000042807860).
Suivant : R313-8 (LEGIARTI000042807826), rang 701.

Réutiliser exclusivement le dossier commun
[codex/2026-12-21-scores-p2](../codex/2026-12-21-scores-p2/),
sa [provenance](../codex/2026-12-21-scores-p2/provenance.json),
sa [projection](../codex/2026-12-21-scores-p2/projection.json) et son
[manifeste](../codex/2026-12-21-scores-p2/manifest.json).
Vérifier leurs empreintes et les trois sources au démarrage, sans
régénérer la projection. Contrôler que les tâches précédentes couvrent
exactement 1 à 500, sans recouvrement ni lacune.

## Exécution

Lire [AGENTS.md](../AGENTS.md), le [plan](deck-p2.md) et la
[variante YAML](../src/ceseda-p2-prompt.yaml). Appliquer le protocole
du [lot 001](scores-p2-001.md), mais uniquement les bornes ci-dessus.
Réutiliser [lots.py](../codex/2026-12-21-scores-p2/lots.py) pour les
lectures par sous-lot, retours ciblés, validations, checkpoints et
assemblage. Commencer par des sous-lots de dix articles, ajuster selon
le volume. Ne lire ni les scores précédents ni les pilotes avant de
noter. Aucun passage exploratoire ni nouvelle comparaison.

Créer codex/YYYY-MM-DD-scores-p2-004/ à la date du premier lancement ; reprendre
les checkpoints existants si nécessaire. Les trois critères restent
distincts, sans déduction de l'un à partir d'un autre. Consigner les
retours ciblés au texte et nota par id/critere/motif. Ne pas relire le
corpus entier dans le contexte du modèle.

Valider chaque sous-lot ; à la fin, assembler via :

```sh
python3 codex/2026-12-21-scores-p2/lots.py assembler DOSSIER 501 700
```

Remplacer DOSSIER par son chemin réel. Contrôler les bornes, les 200
couples et 600 notes (null inclus), les justifications, les traces, la
concaténation des checkpoints et les empreintes des sources.

## Livrables

scores.json, retours.json, checkpoints, rapport du lot et mise à jour
du [bilan de série](../md/scores-p2.md), de cette fiche, du registre et
du journal. Rapporter les distributions, volumes, retours, limites,
durée et mesures de quota disponibles. Arrêt après 200 articles validés.
Ne pas lancer le lot suivant.
Ne pas fusionner, ne pas générer le deck ni modifier les fichiers
historiques ou canoniques. Ne pas exécuter git add, commit ou push.

## Prompt Codex

```text
Read AGENTS.md and execute only tasks/scores-p2-004.md.
Use the existing shared P2 projection and tools. Process only ranks
501 through 700, with three scores per article and targeted fallback.
Validate checkpoints, resume without repeating completed articles,
and stop after 200 validated articles. No other task, merge or git write.
```


## Bilan du 21 décembre 2026

**TL;DR** — 200 articles, 600 valeurs validées, vingt checkpoints.
53 retours par critère sur 46 articles, neuf null en danger. Durée
8 min 21 s ; consommation non mesurée. Série à 700 / 1 136,
prochaine reprise au rang 701.

Rangs filtrés 501 à 700, L722-2 (LEGIARTI000042775230) à
R312-10 (LEGIARTI000042807860). Prochain id LEGIARTI000042807826
(R313-8, rang 701). Dossier commun `codex/2026-12-21-scores-p2/`,
[provenance](../codex/2026-12-21-scores-p2/provenance.json),
[projection](../codex/2026-12-21-scores-p2/projection.json) et
[manifeste](../codex/2026-12-21-scores-p2/manifest.json).
Dossier individuel `codex/2026-12-21-scores-p2-004/` :
[scores](../codex/2026-12-21-scores-p2-004/scores.json),
[retours](../codex/2026-12-21-scores-p2-004/retours.json),
[rapport](../codex/2026-12-21-scores-p2-004/rapport.md).

55 617 caractères de résumé, 53 648 de texte et nota en retour ciblé.
Les null correspondent à des renvois dont les effets ne sont pas
suffisamment décrits. L824-1 présente une durée d'emprisonnement
incomplète dans la source. Relevés initiaux de Thierry : quota cinq
heures 78 %, hebdomadaire 21 % ; relevés finaux, reset, configuration
exacte et crédits à compléter si observables. Arrêt après validation
du lot.
