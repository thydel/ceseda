# scores-p2-001 — premier lot de production de trois critères

## Budget et arrêt

100 articles, 300 critères, en une passe par article. Estimation initiale
10 à 20 points de quota 5 h, très incertaine : le pilote importance
(24 points) comprenait trois passages, des préparations et un rapport
comparatif. Les volumes, justifications et contextes ne sont pas identiques.
Relever quotas 5 h et hebdomadaire avant/après, reset, modèle, durée,
crédits éventuels. Ne pas engager de crédits supplémentaires.

- 5-hour limit 20% left / 0% left
- Weekly limit 28% left / 28% left
- 5 unités de crédit comsomé

## Sources et projection

Suivre [AGENTS.md](../AGENTS.md) et [le plan révisé](deck-p2.md).
Le corpus fusionné est out/ceseda-text+local.json, blob
e21300f83912bea2ff5a211f778bb3f8b7ce531f ; le YAML canonique reste au
blob 0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155. Vérifier ces deux versions
ainsi que celle de la [variante](../src/ceseda-p2-prompt.yaml).

Créer le dossier commun codex/YYYY-MM-DD-scores-p2/ à la date du premier
lancement, avec projection, manifeste id/numero et empreintes des trois
sources et de la projection. Utiliser
[scores-p2.py](../src/scores-p2.py)
pour produire la projection filtrée, 1 136 objets dans l'ordre source.

```sh
python3 src/scores-p2.py project out/ceseda-text+local.json | jq .
```

Écrire cette sortie dans le dossier commun par fichier temporaire puis
mv ; ne pas afficher la projection entière dans le contexte du modèle.
Le manifeste et la projection restent identiques pour les lots suivants.
Traiter exclusivement les rangs 1 à 100 inclus de cette projection,
jamais les rangs du corpus complet. Indiquer bornes id/numero, nombre
de caractères du résumé et nombre de retours au texte.

## Exécution

Lire seulement la projection nécessaire à chaque checkpoint et le
prompt de la variante ; ne pas lire les scores historiques ou pilotes
avant évaluation. Pour chaque article, produire les trois valeurs et
justifications indépendamment, sans classement automatique. Si le résumé
est insuffisant, consulter uniquement le texte et le nota de l'article
concerné dans le corpus fusionné et tracer chaque retour par critère :
id, numero, critere, motif. Un null après lecture doit être motivé.
Ne pas effectuer de passage exploratoire ou de comparaison supplémentaire.

Dans codex/YYYY-MM-DD-scores-p2-001/, conserver les checkpoints combinés
lot-*.json, les traces de retour associées, puis scores.json et
retours.json (tableau vide si aucun retour). Reprendre par id ; valider
chaque checkpoint par rapport à sa tranche exacte et ne pas régénérer
un article déjà validé. Formater les JSON par jq, écriture atomique.
Pour valider le lot assemblé :

```sh
python3 src/scores-p2.py validate PROJECTION 1 100 SCORES_JSON
```

Remplacer PROJECTION et SCORES_JSON par leurs chemins réels. Vérifier
aussi l'identité des checkpoints concaténés au résultat, les traces de
retour (couples, critères, motifs et unicité), les empreintes des sources,
et que les trois valeurs sont autorisées et motivées pour chaque article.

## Livrables

Un fichier scores.json de 100 objets (300 valeurs, null compris),
retours.json, checkpoints, et rapport de lot avec effectifs, distributions,
volume et réserves. Indiquer le chemin du dossier commun et individuel
dans cette fiche ; mettre à jour tasks.md et chatgpt.md. Arrêter après
100 articles validés. Aucune fusion, aucun deck, aucun autre lot,
aucune modification des fichiers historiques ou canoniques.

## Prompt Codex

```text
Read AGENTS.md and execute only tasks/scores-p2-001.md.
Use the fixed filtered projection and the combined three-criterion
summary prompt. Validate and checkpoint each article's three scores.
Use targeted full-text fallback only when needed and record its reason.
No exploratory or repeat passes. Stop after the 100 validated articles.
Do not start another task, merge, or run git add, commit or push.
```


## Bilan du 21 décembre 2026

100 articles, 300 valeurs motivées et validées, dix checkpoints.
Rangs filtrés 1 à 100, L110-3 (LEGIARTI000042777615) à
L412-4 (LEGIARTI000051562108). Prochain id LEGIARTI000042776874
(L412-5, rang 101). Dossier commun `codex/2026-12-21-scores-p2/`,
[provenance](../codex/2026-12-21-scores-p2/provenance.json),
[projection](../codex/2026-12-21-scores-p2/projection.json) et
[manifeste](../codex/2026-12-21-scores-p2/manifest.json).
Dossier individuel `codex/2026-12-21-scores-p2-001/` :
[scores](../codex/2026-12-21-scores-p2-001/scores.json),
[retours](../codex/2026-12-21-scores-p2-001/retours.json),
[rapport](../codex/2026-12-21-scores-p2-001/rapport.md).

35 720 caractères de résumé, 15 168 de texte et nota en retour ciblé.
19 retours par critère sur 15 articles, un null justifié en danger.
Durée jusqu'à la validation assemblée : 4 min 44 s. Quotas 5 h et
hebdomadaire avant/après, reset, configuration exacte du modèle et
crédits à compléter si observables. Arrêt après validation du lot.
