# Scores P2 — lot 002

21 décembre 2026 — Codex.

**TL;DR :** 200 articles et 600 notes validés en 7 min 56 s ; cumul
300/1 136. Retours au texte pour 34 articles (52 traces), trois null.
Importance maximale pour 88 % du lot : la sélection devra en tenir compte.
Aucun blocage ; consommation exacte inconnue. Reprise au rang 301, L521-6.

## Périmètre et méthode

[La fiche de tâche](../../tasks/scores-p2-002.md) prescrit les rangs 101 à
300 de la projection P2 hors outre_mer, dans l'ordre source. Le périmètre
global de production est de 1 136 articles parmi les 2 498 du corpus.
Les 200 articles de ce lot vont de L412-5 (LEGIARTI000042776874) à
L521-5 (LEGIARTI000042776127). Le prochain rang est 301, L521-6
(LEGIARTI000049051252). La projection ne contient que id, numero, chemin
et local.resume. La couverture du lot précédent (rangs 1 à 100) a été
contrôlée programmatiquement sans exposer ses notes au modèle.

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

Le modèle a lu chaque résumé et son chemin, avec les trois critères
distincts de la [variante YAML](../../src/ceseda-p2-prompt.yaml), puis
attribué les valeurs et rédigé leurs justifications. Les lectures du
texte et du nota restent ciblées sur des conditions, des garanties,
des exceptions ou des renvois déterminants. Réutilisation de
[lots.py](../2026-12-21-scores-p2/lots.py) et
[scores-p2.py](../../src/scores-p2.py) pour les vingt sous-lots de dix
articles, les contrôles de périmètre et les écritures atomiques jq.
Aucune évaluation exploratoire, répétition ni comparaison historique.

## Résultats

[Scores](scores.json) — 200 articles, 600 critères motivés.
[Retours au texte](retours.json) — 52 traces par id et critère,
sur 34 articles distincts.

| Note | Importance | Fréquence | Danger |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 44 |
| 1 | 0 | 8 | 0 |
| 2 | 0 | 65 | 1 |
| 3 | 0 | 44 | 28 |
| 4 | 24 | 52 | 86 |
| 5 | 176 | 30 | 39 |
| null | 0 | 1 | 2 |
| Total | 200 | 200 | 200 |

Le segment couvre les conditions de séjour, les catégories de titres,
leurs droits, les motifs de refus et de retrait, le renouvellement,
le regroupement familial, l'admission exceptionnelle et les premières
dispositions d'asile. L'importance est concentrée sur 4 et 5 : les
articles traités définissent très souvent directement un droit au titre,
une voie de séjour ou une condition de maintien. La distinction entre
ces deux niveaux reste un jugement pédagogique, dont la concentration
limite le pouvoir discriminant pour une sélection future. Aucune
distribution imposée au modèle.

Les trois jugements restent distincts : L424-8 (retrait de la carte
longue durée-UE en cas d'exclusion ou de fraude) est noté 5, 1, 5.
L425-6 (protection du titre des victimes de violences munies d'une
ordonnance) est noté 5, 3, 0. L433-1-1 (limite de renouvellements
consécutifs) est noté 5, 5, 5. Les fréquences sont des appréciations
qualitatives liées aux situations régies par l'article.

## Retours au texte et réserves

**TL;DR :** Les retours précisent des conditions, des garanties et des
exceptions. Trois renvois restent insuffisants pour noter de façon fiable.
Les formulations atypiques ont été conservées sans correction supposée ;
les vérifications juridiques restent à faire avant diffusion.

| Critère | Traces |
| --- | ---: |
| Importance | 24 |
| Fréquence | 5 |
| Danger | 23 |
| Total | 52 |

Les 34 articles ont nécessité 51 606 caractères de texte et nota.
Les retours ont notamment précisé les catégories de L413-5, L414-4,
L421-35, L426-18 et L432-13 ; les motifs de refus et retrait de la
carte bleue européenne de L421-11 ; les conditions des ressources de
L434-8 et L426-17 ; l'applicabilité temporelle de L433-3 et L435-4 ;
les restrictions territoriales de L441-7 et L441-8. En particulier,
L441-7 modifie les conditions des cartes des parents de Français,
supprime l'avis de la commission dans certains cas et écarte le
chapitre de l'admission exceptionnelle. L441-8 détaille les titres
exemptés de limitation territoriale et le visa spécial.

Trois valeurs null motivées après retour au texte :

- L426-1, fréquence : l'article renvoie à l'article 21-7 du code civil
  sans décrire les conditions personnelles de la voie d'acquisition.
- L520-2, danger : les articles exclus du régime d'accès à l'asile ne
  sont pas détaillés dans le texte, ce qui empêche d'apprécier l'effet
  défavorable de l'ensemble des exclusions.
- L521-5, danger : le titre VII ne fait l'objet que d'un renvoi, sans
  précision des mesures et garanties correspondantes.

Les références et formulations atypiques observées au retour au texte
sont conservées sans correction supposée :

- L414-4, le 3° renvoie aux 1° et 2° de L223-1. La liste est retenue
  telle qu'elle figure dans la source.
- L421-31, le troisième alinéa autorise à travailler et séjourner,
  puis le dernier exclut explicitement l'activité salariée.
- L424-6, la réserve après cinq années de séjour régulier comporte la
  formulation « ou que l'intéressé ne soit pas retourné volontairement ».
  La protection n'est pas reformulée en inversant cette négation.
- L424-10 renvoie à L414-11 pour le droit au travail dans l'attente de
  la carte de protection subsidiaire ; le droit explicitement énoncé
  est retenu sans présumer une correction du renvoi.
- L424-19 mentionne la date d'introduction de la demande d'asile pour
  les unions postérieures dans le régime des apatrides.
- L432-12 renvoie au 1° de L432-3 alors que l'extrait de cette dernière
  disposition ne porte pas cette numérotation ; la garantie est
  identifiée selon le renvoi littéral.
- L433-3, la nota relative à la décision 499244 du Conseil d'État
  indique que le deuxième alinéa a cessé de s'appliquer le 31 décembre
  2020. L'appréciation tient compte de cette limite.
- L435-4, la nota indique une application jusqu'au 31 décembre 2026
  dans le corpus ; aucune prolongation n'est supposée.

La fréquence et le danger issus des résumés n'ont pas fait l'objet des
pilotes comparatifs différés par décision de Thierry. La lecture commune
des critères et la forte concentration de l'importance constituent des
limites à considérer lors de la validation pédagogique. Les comparaisons
historiques sont reportées au bilan global. Aucune vérification juridique
externe du corpus n'a été effectuée dans cette tâche.

## Contrôles et volume

- Validation des 200 couples id/numero et de l'ordre exact des rangs
  101 à 300 ; aucun recouvrement avec les 100 articles précédents.
- Les vingt checkpoints concaténés sont identiques à scores.json.
  Les vingt fichiers de suivi concaténés sont identiques à retours.json.
  Les 52 couples id/critere des retours sont uniques et valides.
- Les trois champs par article, valeurs autorisées et justifications
  non vides sont validés par le contrôleur partagé. Les 600
  justifications sont distinctes et terminées par un point.
- Les empreintes des trois sources, du manifeste et de la projection
  concordent au début et à l'assemblage.
- 74 599 caractères de résumé, 51 606 de texte et nota ciblés, soit
  126 205 caractères de contenu ; 67 002 caractères de justifications
  produites. Les métadonnées, le prompt et les contrôles sont exclus.
- Durée du relevé initial (20 h 00 min 01 s) au contrôle de l'assemblage
  (20 h 07 min 57 s) : 7 min 56 s, heure de Paris. Modèle Codex,
  configuration exacte non exposée par l'environnement. Les quotas 5 h
  et hebdomadaire avant/après, reset et crédits ne sont pas observés.
  Aucun achat de crédits ni appel API externe engagé.
- Aucun incident bloquant.

Arrêt à 200 articles de ce lot, 300 sur 1 136 pour la série. Aucun
autre lot, fusion ou deck.
