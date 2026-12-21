# Scores P2 — lot 006

**TL;DR** — 200 articles (rangs 901 à 1100), 600 valeurs validées, vingt
checkpoints. La série atteint 1 100 / 1 136 articles. Le lot comporte
25 retours au texte sur 25 articles, trois null motivés en danger.
23 dangers critiques concernent notamment la liberté, le séjour et les
recours. Durée jusqu'à la validation assemblée : 7 min 01 s. Quotas
finaux non observés. Reprise au rang 1101, R754-13.

21 décembre 2026 — Codex.

## Périmètre et méthode

[La fiche de tâche](../../tasks/scores-p2-006.md) prescrit les rangs 901 à
1100 de la projection P2 hors outre_mer, dans l'ordre source. Le périmètre
global de production est de 1 136 articles parmi les 2 498 du corpus.
Les 200 articles vont de R531-8 (LEGIARTI000042806548) à R754-12
(LEGIARTI000042805118). Le prochain rang est 1101, R754-13
(LEGIARTI000042805116). La projection contient id, numero, chemin
et local.resume. La couverture des cinq lots précédents (1 à 900)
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

Chaque résumé et son chemin ont été évalués selon les trois critères
distincts de la [variante YAML](../../src/ceseda-p2-prompt.yaml).
Les retours au texte et au nota ont porté sur les conditions, exceptions,
garanties, délais et renvois déterminants lorsque le résumé ne suffisait
pas. Réutilisation de [lots.py](../2026-12-21-scores-p2/lots.py) et
[scores-p2.py](../../src/scores-p2.py) pour les vingt sous-lots de dix
articles, les contrôles de périmètre et les écritures atomiques jq.
Aucune évaluation exploratoire, répétition ni comparaison historique.

## Résultats

[Scores](scores.json) — 200 articles, 600 critères motivés.
[Retours au texte](retours.json) — 25 traces par id et critère,
sur 25 articles distincts.

| Note | Importance | Fréquence | Danger |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 70 |
| 1 | 0 | 4 | 1 |
| 2 | 1 | 52 | 10 |
| 3 | 11 | 72 | 36 |
| 4 | 96 | 64 | 57 |
| 5 | 92 | 8 | 23 |
| null | 0 | 0 | 3 |
| Total | 200 | 200 | 200 |

Le segment couvre les procédures d'asile devant l'OFPRA et la CNDA,
les conditions d'accueil, les protections internationales, les mesures
d'éloignement et de remise, l'expulsion, puis l'assignation et la
rétention administrative. L'importance reste concentrée sur 4 et 5
(188 articles). Les garanties d'accès au juge, d'assistance et de
prestations expliquent une partie des dangers nuls. Les pertes de droits
matériels et restrictions du séjour, les délais de recours brefs, les
éloignements et la privation de liberté contribuent aux dangers élevés.

Exemples de jugements distincts : R551-13 (accès aux services
essentiels sur déclaration de domiciliation) reçoit 5, 4, 0 ;
R532-10 (délais et irrecevabilité du recours d'asile) reçoit 5, 4, 5 ;
R621-7 (rétention avant l'issue de la consultation de l'État
ayant accordé le statut de résident longue durée-UE) reçoit 5, 2, 5 ;
R711-5 (interlocuteur compétent pour l'aide au retour) reçoit 2, 3, 0.

## Retours au texte et réserves

| Critère | Traces |
| --- | ---: |
| Importance | 5 |
| Fréquence | 0 |
| Danger | 20 |
| Total | 25 |

Les retours ont notamment précisé les modalités de refus et de cessation
des prestations d'accueil, la sortie du lieu d'hébergement, la fin de
l'allocation d'asile, la révision de la protection, les délais des
procédures d'éloignement et de rétention et les dispositions rendues
applicables par renvoi aux règles d'assignation.

Trois valeurs null motivées, toutes en danger après retour au texte :

| Article | Information manquante |
| --- | --- |
| R614-3 | Durée des délais de recours et de jugement renvoyés à R911-1 et L921-1, contenu du cas européen dérogatoire. |
| R753-5 | Conditions restrictives et délais des demandes de suspension définis au titre II du livre IX. |
| R754-8 | Conditions restrictives et délais du recours en annulation du maintien en rétention définis au titre II du livre IX. |

Points de vigilance et limites

- Les dispositions nouvelles d'asile issues des textes européens
  de 2024 comportent des dates d'application différentes selon
  qu'elles visent la présentation, l'enregistrement ou l'introduction
  de la demande à compter du 12 juin 2026. La notation suit la
  formulation du résumé et du nota consulté.
- R532-10 : délai d'un mois, ramené à dix jours dans les cas de
  procédure accélérée et d'irrecevabilité énoncés, avec opposabilité
  liée aux mentions de notification.
- D551-17 distingue notamment le refus de l'allocation journalière,
  la limitation de l'allocation financière et le refus
  d'hébergement après examen individuel. D551-18 précise les
  prestations pouvant être limitées ou retirées et les quinze
  jours d'observations écrites. D551-20 énonce le refus selon
  D551-17 en cas de réexamen, de demande tardive sans motif
  légitime ou de fraude.
- R552-11 : le deuxième alinéa renvoie littéralement à R521-23
  pour la sortie immédiate en cas de risque imminent. Ce renvoi
  atypique est conservé. R552-15 formule une condition de rejet
  définitif au stade de la saisine du président du tribunal ;
  elle est conservée dans l'appréciation avec les autres conditions.
- D553-1 et D553-24 renvoient à L551-14 pour le terme du versement
  dans certains cas de fin du droit au maintien. Aucun délai
  chiffré supplémentaire n'est déduit de ces articles.
- R581-19 conserve une référence au règlement 343/2003 datant du
  18 février 2003. Le score repose notamment sur le dessaisissement
  explicite de l'OFPRA après transfert de l'intéressé.
- R611-3 fixe un délai administratif de quinze jours à compter de
  la connaissance de l'expiration du droit au maintien. Les délais
  de recours des personnes sont traités dans les dispositions qui
  les définissent.
- R742-1 indique quatre-vingt-seize heures pour la période initiale
  selon son régime. R743-10 fixe un délai d'appel de vingt-quatre
  heures calculé à compter de la notification pour l'étranger
  absent de l'audience. R743-12 énonce dix heures pour l'appel
  avec demande d'effet suspensif et deux heures d'observations.
- R751-6 et R753-2 comportent des renvois à R733-1 et, pour le
  second, R733-2, déjà rencontrés dans ce lot. Les restrictions
  de circulation et de pointage qu'ils rendent applicables
  justifient le danger élevé. Les autres renvois ne sont pas
  complétés par hypothèse.
- R752-5 et R753-4 comportent tous deux un alinéa relatif à
  l'avis médical sur les soins lors du transfert vers l'État
  responsable de l'asile, bien que leurs sections concernent
  respectivement l'OQTF et l'expulsion ou interdiction du territoire.
  Les garanties explicites d'évaluation de la vulnérabilité restent
  le fondement de la notation ; les renvois et formulations du
  corpus sont conservés.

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
  901 à 1100 ; aucun recouvrement ni lacune avec les 900 précédents.
- Les vingt checkpoints concaténés sont identiques à scores.json.
  Les vingt fichiers de suivi concaténés sont identiques à retours.json.
  Les 25 couples id/critere des retours sont uniques et valides.
- Les trois champs par article, valeurs autorisées et justifications
  non vides sont validés par le contrôleur partagé. Les 600
  justifications sont distinctes et terminées par un point. Chaque
  null est associé à un retour au texte documenté.
- Empreintes des trois sources, du manifeste et de la projection
  concordantes au début et à l'assemblage.
- 52 959 caractères de résumé, 21 531 de texte et nota ciblés (volume
  des articles distincts), soit 74 490 caractères de contenu ;
  58 408 caractères de justifications produites. Métadonnées, prompt
  et contrôles exclus de ces volumes.
- Durée du relevé initial (21 h 26 min 42 s) au contrôle de
  l'assemblage (21 h 33 min 43 s) : 7 min 01 s, heure de Paris.
  Modèle Codex, configuration exacte non exposée par l'environnement.
  Mesures initiales de Thierry : 28 % du quota 5 h et 13 % du quota
  hebdomadaire restants. Quotas finaux, reset et crédits non observés.
  Aucun achat de crédits ni appel API externe engagé.
- Aucun incident bloquant.

Arrêt à 200 articles de ce lot, 1 100 sur 1 136 pour la série. Aucun
autre lot, fusion ou deck.
