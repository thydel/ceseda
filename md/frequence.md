# Enrichissement — fréquence présumée (partiel)

19 décembre 2026 — ChatGPT.

**État : partiel, 158 articles sur 2498 (6,3 %).** Il ne s'agit pas d'un résultat complet.

Entrée : [ceseda-text.json](../out/ceseda-text.json), blob Git
`394b6764479dbef9fe9db095e82d73ea4ed82aea`.
Consigne : [ceseda-prompt.yaml](../src/ceseda-prompt.yaml), blob Git
`1b1e646c12b7b693537acd4fcba43d9ab6205fe6`.

Sortie intermédiaire : [frequence-partiel.json](../out/frequence-partiel.json).
Le chemin définitif `out/frequence.json` reste réservé au résultat complet.

## Méthode et périmètre

Inférence qualitative à partir du champ juridique, du caractère transversal
ou spécialisé de la démarche et des conditions énoncées. Aucun taux ni
statistique de fréquentation n'a été utilisé. À confronter aux observations
des permanences.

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
| 1 | 9 |
| 2 | 42 |
| 3 | 49 |
| 4 | 41 |
| 5 | 17 |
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
