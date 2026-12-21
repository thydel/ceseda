# Scores P2 — lot 005

**TL;DR** — 200 articles (rangs 701 à 900), 600 valeurs validées, vingt
checkpoints. La série atteint 900 / 1 136 articles. Le lot comporte
29 traces de retour au texte sur 25 articles, aucun null. 26 dangers
critiques, notamment le retrait du séjour et la privation de liberté.
Les adaptations territoriales volumineuses ont nécessité le texte pour
préciser leurs restrictions. Durée jusqu'à la validation assemblée :
8 min 13 s. Quotas finaux non observés. Reprise au rang 901, R531-8.

21 décembre 2026 — Codex.

## Périmètre et méthode

[La fiche de tâche](../../tasks/scores-p2-005.md) prescrit les rangs 701 à
900 de la projection P2 hors outre_mer, dans l'ordre source. Le périmètre
global de production est de 1 136 articles parmi les 2 498 du corpus.
Les 200 articles vont de R313-8 (LEGIARTI000042807826) à R531-4
(LEGIARTI000042806564). Le prochain rang est 901, R531-8
(LEGIARTI000042806548). La projection contient id, numero, chemin
et local.resume. La couverture des quatre lots précédents (1 à 700)
a été vérifiée programmatiquement sans exposer leurs notes au modèle.

[Provenance](../2026-12-21-scores-p2/provenance.json),
[projection](../2026-12-21-scores-p2/projection.json) et
[manifeste](../2026-12-21-scores-p2/manifest.json) communs aux lots.

| Source | Blob Git |
| --- | --- |
| Corpus fusionné | e21300f83912bea2ff5a211f778bb3f8b7ce531f |
| YAML canonique | 0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155 |
| Variante P2 | 780c9cba61f1e39ad8afdc56baf3510dc7122f15 |
| Projection | e1f968c1ab70a040b6e89000b5d6f7539937abba |
| Manifeste | 328121b51ab9370d39a9196a6dc58f8abaa39138 |

Chaque résumé et son chemin ont été lus et évalués selon les trois
critères distincts de la [variante YAML](../../src/ceseda-p2-prompt.yaml).
Les retours au texte et au nota ont porté sur les informations nécessaires
à la notation lorsque le résumé ne suffisait pas. Réutilisation de
[lots.py](../2026-12-21-scores-p2/lots.py) et
[scores-p2.py](../../src/scores-p2.py) pour les vingt sous-lots de dix
articles, les contrôles de périmètre et les écritures atomiques jq.
Reprise après compactage au rang 831 à partir du checkpoint 821–830.
Aucune évaluation exploratoire, répétition ni comparaison historique.

## Résultats

[Scores](scores.json) — 200 articles, 600 critères motivés.
[Retours au texte](retours.json) — 29 traces par id et critère,
sur 25 articles distincts.

| Note | Importance | Fréquence | Danger |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 52 |
| 1 | 0 | 6 | 5 |
| 2 | 0 | 73 | 9 |
| 3 | 12 | 60 | 28 |
| 4 | 72 | 43 | 80 |
| 5 | 116 | 18 | 26 |
| null | 0 | 0 | 0 |
| Total | 200 | 200 | 200 |

Le segment couvre les conditions d'entrée, les zones d'attente et
leurs recours, les titres de séjour et leurs conditions, le regroupement
familial, les adaptations territoriales et le début des procédures
d'asile. L'importance reste fortement concentrée sur 4 et 5
(188 articles). Les garanties documentaires et procédurales expliquent
une partie des dangers nuls, tandis que les refus, retraits et délais
de dépôt expliquent de nombreux dangers majeurs.

Exemples de jugements distincts : R431-15 (maintien du droit au travail
sous récépissé de renouvellement) reçoit 5, 4, 0 ; R432-3 (retrait
obligatoire du titre dans les cas énumérés) reçoit 5, 4, 5 ; R523-9
(évaluation de la menace avant placement en rétention du demandeur
d'asile) reçoit 5, 2, 5. R434-4 (seuils de ressources pour le
regroupement familial) reçoit 5, 4, 4.

## Retours au texte et réserves

| Critère | Traces |
| --- | ---: |
| Importance | 10 |
| Fréquence | 0 |
| Danger | 19 |
| Total | 29 |

Les retours ont notamment précisé les catégories dispensées de
documents (R313-14), les délais d'appel en zone d'attente (R342-10),
les contrats et conditions d'intégration, les protections en cas
de chômage, les délais de décision sur les titres talent, les
conditions de délivrance du récépissé pour soins, les démarches
dématérialisées, les exclusions prévues par les régimes territoriaux
et la prolongation de la rétention des demandeurs d'asile.
Aucun critère n'est resté indéterminé après ces consultations.

Points de vigilance et limites

- R343-11-1 et les dispositions d'asile comportant la même note
  transitoire sont appréciés dans le régime des demandes présentées
  dès le 12 juin 2026 ou enregistrées à compter de cette date.
- R412-3, R413-4 et R423-5 : distinction entre le contrat
  d'engagement à respecter les principes de la République et le
  contrat d'intégration républicaine. R413-15 et R433-5 précisent
  les exigences linguistiques et civiques propres à leurs titres.
- R421-4 : trois mois cumulés de protection contre le retrait en
  cas de chômage involontaire, majorés de trois mois dans les cas
  d'exploitation spécifiés. R421-24 A : délai de six mois après
  notification pour certains motifs concernant l'employeur et
  prolongation liée aux droits d'assurance chômage.
- R421-50 : le texte renvoie à L421-28 avec la mention mobile ICT
  et le visa ICT famille ; les références du corpus sont conservées.
- R422-2 : le seuil de 47 % du SMIC brut au jour du dépôt relève de
  la rédaction applicable à compter du 1er août 2026.
- R425-12 : le texte distingue les situations de non-délivrance du
  récépissé initial et le récépissé de renouvellement lié à la
  réception du certificat médical. La formulation atypique
  « transmettre à l'office et de l'intégration » est conservée.
- R426-6 : le délai de trois mois est énoncé à compter de l'entrée
  pour le conjoint et l'enfant entré mineur. Le renvoi à L426-13
  doit être rapproché des règles relatives à la majorité pour une
  utilisation pédagogique. L'appréciation suit la formulation
  du texte réglementaire.
- R431-2 : l'accueil physique de substitution est prévu lorsque
  le demandeur ne peut utiliser le téléservice malgré ses démarches
  et l'accompagnement. R432-2 : le délai de décision expresse
  peut être prolongé de trente jours, tandis que celui du rejet
  implicite est normalement de quatre-vingt-dix jours ; les
  exceptions de ces deux règles présentent des renvois distincts.
- R444-3, R445-3 et R446-3 : les nombreuses adaptations, incluant
  des suppressions de catégories professionnelles et de cas de droit
  au travail sous récépissé, justifient un retour ciblé en danger.
  Les trois articles appartiennent à la projection fixe et restent
  évalués dans cet ordre. L'appréciation porte sur leurs effets
  explicites dans le territoire concerné, avec les limites d'une
  note unique pour de multiples dispositions distinctes.
- R342-9 et R342-22 contiennent des règles substantiellement
  identiques ; leurs couples id/numero distincts sont préservés.
  R423-1 et R423-3 partagent une justification de danger portant
  sur l'effet de renouvellement de la demande de carte de résident.

La fréquence est une appréciation qualitative des situations de
permanence, sans statistique empirique. Les pilotes comparatifs de
fréquence et danger ont été différés par décision de Thierry. La
concentration de l'importance et l'évaluation simultanée des trois
critères constituent des limites pour la validation pédagogique.
Les comparaisons historiques sont reportées au bilan global. Les
règles et renvois sont appréciés dans la version du corpus fixée
par la provenance commune, sans vérification juridique externe.

## Contrôles et volume

- Validation des 200 couples id/numero et de l'ordre exact des rangs
  701 à 900 ; aucun recouvrement ni lacune avec les 700 précédents.
- Les vingt checkpoints concaténés sont identiques à scores.json.
  Les vingt fichiers de suivi concaténés sont identiques à retours.json.
  Les 29 couples id/critere des retours sont uniques et valides.
- Les trois champs par article, valeurs autorisées et justifications
  non vides sont validés par le contrôleur partagé. Les 600
  justifications sont terminées par un point, dont 599 formulations
  distinctes. Aucun null ni résultat manquant.
- Empreintes des trois sources, du manifeste et de la projection
  concordantes au début et à l'assemblage.
- 54 102 caractères de résumé, 83 165 de texte et nota ciblés (volume
  des articles distincts), soit 137 267 caractères de contenu ;
  61 138 caractères de justifications produites. Métadonnées, prompt
  et contrôles exclus de ces volumes.
- Durée du relevé initial (21 h 12 min 25 s) au contrôle de
  l'assemblage (21 h 20 min 38 s) : 8 min 13 s, heure de Paris.
  Modèle Codex, configuration exacte non exposée par l'environnement.
  Mesures initiales de Thierry : 51 % du quota 5 h et 17 % du quota
  hebdomadaire restants. Quotas finaux, reset et crédits non observés.
  Aucun achat de crédits ni appel API externe engagé.
- Aucun incident bloquant.

Arrêt à 200 articles de ce lot, 900 sur 1 136 pour la série. Aucun
autre lot, fusion ou deck.
