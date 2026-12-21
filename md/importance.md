# Enrichissement — importance pédagogique (partiel)

19 décembre 2026 — ChatGPT.

**État : partiel, 158 articles sur 2498 (6,3 %).** Il ne s'agit pas d'un résultat complet.

Entrée : [ceseda-text.json](../out/ceseda-text.json), blob Git
`394b6764479dbef9fe9db095e82d73ea4ed82aea`.
Consigne : [ceseda-prompt.yaml](../src/ceseda-prompt.yaml), blob Git
`1b1e646c12b7b693537acd4fcba43d9ab6205fe6`.

Sortie intermédiaire : [importance-partiel.json](../out/importance-partiel.json).
Le chemin définitif `out/importance.json` reste réservé au résultat complet.

## Méthode et périmètre

Note conditionnelle à la survenue de la situation, sans tenir compte de
sa fréquence ni de son caractère favorable ou défavorable.

Le modèle ChatGPT a lu individuellement les textes et notas du lot et
attribué les quatre enrichissements sémantiques dans une même passe de
lecture, en distinguant leurs critères respectifs. Aucun classement
automatique fondé seulement sur le numéro, ni simulation d'un modèle externe.

Sélection raisonnée de chapitres centrés sur les démarches de séjour et
d'éloignement, les protections et l'asile ; elle n'est pas représentative
de la distribution dans l'ensemble du code :

- L411 à L414 : documents et conditions de séjour, intégration et droits.
- L423 et L425 : vie privée et familiale, protection de certaines personnes.
- L435 : admission exceptionnelle.
- L541 et L542 : droit au maintien pendant l'asile.
- L611 à L614 : OQTF, décisions accessoires, procédure.
- R/D431, R435, R613 et R614 : dispositions réglementaires correspondantes.

Les 2340 autres articles restent à examiner. Aucun n'est assimilé à une
note nulle ou à zéro : leurs identifiants sont absents de la sortie partielle.
L'entrée reste intacte ; la jointure sur `id` n'a pas été effectuée.

## Résultats du lot

| Note | Effectif |
| ---: | ---: |
| 0 | 0 |
| 1 | 0 |
| 2 | 5 |
| 3 | 14 |
| 4 | 34 |
| 5 | 105 |
| null | 0 |
| Total | 158 |

Contrôles structurels : 158 identifiants uniques ; couples `id` /
`numero` identiques au corpus source ; ordre source conservé ; schéma
`output` respecté ; aucune valeur hors domaine. Ces résultats n'ont pas fait
l'objet d'une validation juridique indépendante.

Point à vérifier dans la source : R431-6 et R431-15-1 renvoient notamment
au 4° de R431-5 ; le texte extrait de ce dernier présente trois points
numérotés et un alinéa non numéroté sur la perte de nationalité française.
Le renvoi est conservé tel quel, sans correction supposée.

La priorité de sélection du deck ne doit pas être calculée comme si le
corpus avait été entièrement enrichi.


## Pilote comparatif du 21 décembre 2026

Le [pilote eval-importance-001](../tasks/eval-importance-001.md) est achevé.
Les [100 articles P2](../codex/2026-12-21-eval-p2/manifest.json) ont été
évalués à partir du texte et du résumé par deux agents isolés sur la même
configuration. Les 200 résultats sont validés structurellement. Les 73
accords exacts et les 99 accords à un point près portent sur 99 paires
numériques ; un résumé a conduit à une valeur null. Le [rapport complet](../codex/2026-12-21-eval-importance-001/rapport.md)
documente le biais de notation vers le bas, les justifications, les
conditions omises, les deux cas de stress, les dix recoupements historiques
et les durées. Le passage exploratoire additionnel est exclu du calcul.
L'entrée résumé reste à valider pédagogiquement par Thierry, avec un
mécanisme de retour au texte. Le corpus entier demeure en attente pour
ce critère et la sortie historique est conservée.
