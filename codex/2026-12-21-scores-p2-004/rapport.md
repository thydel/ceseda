# Scores P2 — lot 004

**TL;DR** — 200 articles (rangs 501 à 700), 600 valeurs validées, vingt
checkpoints. La série atteint 700 / 1 136 articles. Le lot comporte
53 retours par critère sur 46 articles et neuf null motivés en danger.
80 articles présentent un danger critique, notamment les mesures de
contrainte et les sanctions pénales. L824-1 contient une durée
d'emprisonnement incomplète. Durée de traitement et validation : 8 min
21 s. Quotas finaux non observés. Reprise au rang 701, R313-8.

21 décembre 2026 — Codex.

## Périmètre et méthode

[La fiche de tâche](../../tasks/scores-p2-004.md) prescrit les rangs 501 à
700 de la projection P2 hors outre_mer, dans l'ordre source. Le périmètre
global de production est de 1 136 articles parmi les 2 498 du corpus.
Les 200 articles vont de L722-2 (LEGIARTI000042775230) à R312-10
(LEGIARTI000042807860). Le prochain rang est 701, R313-8
(LEGIARTI000042807826). La projection ne contient que id, numero, chemin
et local.resume. La couverture des trois lots précédents (1 à 500) a été
contrôlée programmatiquement sans exposer leurs notes au modèle.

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
[Retours au texte](retours.json) — 53 traces par id et critère,
sur 46 articles distincts.

| Note | Importance | Fréquence | Danger |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 48 |
| 1 | 0 | 9 | 0 |
| 2 | 0 | 44 | 2 |
| 3 | 2 | 71 | 16 |
| 4 | 31 | 64 | 45 |
| 5 | 167 | 12 | 80 |
| null | 0 | 0 | 9 |
| Total | 200 | 200 | 200 |

Le segment couvre l'exécution forcée de l'éloignement, les assignations
et rétentions administratives, les mesures applicables en cas d'asile,
les contrôles et sanctions, les procédures contentieuses, puis les
premières dispositions réglementaires sur le séjour européen et les visas.
L'importance reste concentrée sur 4 et 5 : ces dispositions concernent
largement les garanties essentielles, restrictions, délais et sanctions.
Cette concentration limite le pouvoir discriminant du score pour une
sélection future. La fréquence constitue une estimation qualitative
des situations, sans données statistiques de fréquentation des permanences.

Exemples de jugements distincts : L741-7 (réitération de rétention) reçoit
5, 3, 5 ; L744-4 (information en rétention sur les droits de communication)
reçoit 5, 5, 0 ; R233-6 (dispense d'autorisation de travail après admission
continue sous régime transitoire) reçoit 4, 1, 0. Les règles de
privation de liberté et les sanctions expliquent la concentration des
dangers critiques, tandis que les garanties de recours, d'information,
de représentation et de libération expliquent les dangers nuls.

## Retours au texte et réserves

| Critère | Traces |
| --- | ---: |
| Importance | 11 |
| Fréquence | 0 |
| Danger | 42 |
| Total | 53 |

Les 46 articles ont nécessité 53 648 caractères de texte et nota.
Les retours ont notamment précisé les motifs d'assignation de L731-1,
les plafonds et la réserve constitutionnelle de L732-4 et L732-5,
les visites domiciliaires de L733-7 et L733-8, les conditions des
prélèvements contraints de L741-6, les nouvelles rétentions de L741-7,
les prolongations exceptionnelles de L742-6 et L742-7, les appels
suspensifs de L743-22, les douze critères de risque de fuite de L751-10,
les exemptions humanitaires de L823-9, les délais contentieux et les
règles détaillées des cartes de membres de famille de citoyens européens.

Neuf valeurs null motivées après retour au texte, toutes en danger :

| Article | Information manquante |
| --- | --- |
| L722-2 | Contenu de la procédure L733-8 dont deux conditions sont écartées. |
| L730-2 | Contenu des nombreuses règles d'assignation applicables au livre II. |
| L733-17 | Nature et gravité des sanctions référencées. |
| L751-11 | Ensemble des restrictions et garanties générales de rétention référencées. |
| L752-4 | Ensemble des restrictions et garanties générales de rétention référencées. |
| L753-4 | Ensemble des restrictions et garanties générales de rétention référencées. |
| D110-1 | Conditions favorables ou restrictives concrètes des accords bilatéraux listés en annexe. |
| R240-1 | Contenu des dispositions réglementaires d'asile exclues du régime européen. |
| R251-3 | Règles et délais contentieux exposés dans R614-1. |

L'évaluation dans l'ordre source porte sur chaque article et sa
projection, avec lecture ciblée de cet article. Les renvois non
explicités peuvent nécessiter une lecture transversale avant utilisation
pédagogique. Ainsi L722-2 a été évalué avant L733-8, qui figure lui-même
plus loin dans le lot ; les checkpoints déjà validés ont été conservés.

Points de vigilance et limites :

- L824-1 : le texte intégral dit « Est puni de trois d'emprisonnement ».
  Aucune unité de durée n'est ajoutée par hypothèse ; le danger critique
  est fondé sur la prison et l'interdiction complémentaire de dix ans.
- L732-4 et L732-5 : la réserve du Conseil constitutionnel impose
  l'adaptation des lieux et conditions d'assignation à chaque
  renouvellement, au regard du temps passé et des liens personnels.
- L741-7 : les plafonds cumulés sont de 360 ou 540 jours et cinq
  placements ; la nécessité de la privation de liberté doit être
  contrôlée à la lumière des périodes antérieures. L742-6 et L742-7
  prévoient une durée totale pouvant atteindre respectivement 180 et
  210 jours dans les situations spéciales.
- L741-5 et L730-1 : les notas et résumés signalent l'application
  particulière à Mayotte à compter du 1er janvier 2027 ; les scores
  tiennent compte de ce régime temporel du corpus.
- L823-9 : les exemptions sont expressément circonscrites à la
  circulation et au séjour irréguliers. Les exigences d'absence de
  contrepartie et de caractère humanitaire ainsi que les exceptions
  familiales en cas de polygamie sont prises en compte.
- L824-9 : la réserve constitutionnelle du 5 août 2021 précise la
  portée des obligations sanitaires (tests de dépistage de la covid-19)
  et exige la vérification du refus et de l'intention de soustraction.
- L911-1 et L921-2 : les délais de saisine sont renvoyés au décret ;
  aucun délai chiffré de saisine n'est déduit de ces articles.
- D312-3, D312-4, D312-7 et D312-8-1 : le nota renvoie aux conditions
  d'application de l'article 3 du décret du 29 juin 2022. Les
  dispositions sont évaluées telles qu'extraites, sans déduire
  d'application temporelle supplémentaire. Pour ETIAS et les régimes
  transitoires d'adhésion, les fréquences portent sur les situations
  décrites par la règle, sans vérifier un calendrier opérationnel externe.

La fréquence et le danger issus des résumés n'ont pas fait l'objet des
pilotes comparatifs différés par décision de Thierry. La lecture commune
des critères et la forte concentration de l'importance constituent des
limites à considérer lors de la validation pédagogique. Les comparaisons
historiques sont reportées au bilan global. Aucune vérification juridique
externe du corpus dans cette tâche.

## Contrôles et volume

- Validation des 200 couples id/numero et de l'ordre exact des rangs
  501 à 700 ; aucun recouvrement ni lacune avec les 500 précédents.
- Les vingt checkpoints concaténés sont identiques à scores.json.
  Les vingt fichiers de suivi concaténés sont identiques à retours.json.
  Les 53 couples id/critere des retours sont uniques et valides.
- Les trois champs par article, valeurs autorisées et justifications
  non vides sont validés par le contrôleur partagé. Les 600
  justifications sont distinctes et terminées par un point. Chaque null
  correspond à un retour au texte documenté.
- Les empreintes des trois sources, du manifeste et de la projection
  concordent au début et à l'assemblage.
- 55 617 caractères de résumé, 53 648 de texte et nota ciblés, soit
  109 265 caractères de contenu ; 66 594 caractères de justifications
  produites. Les métadonnées, le prompt et les contrôles sont exclus.
- Durée du relevé initial (20 h 58 min 52 s) au contrôle de l'assemblage
  (21 h 07 min 13 s) : 8 min 21 s, heure de Paris. Modèle Codex,
  configuration exacte non exposée par l'environnement. Les mesures
  initiales de Thierry indiquent 78 % du quota 5 h et 21 % du quota
  hebdomadaire restants ; quotas finaux, reset et crédits non observés.
  Aucun achat de crédits ni appel API externe engagé.
- Aucun incident bloquant.

Arrêt à 200 articles de ce lot, 700 sur 1 136 pour la série. Aucun
autre lot, fusion ou deck.
