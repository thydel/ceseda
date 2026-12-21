# Scores P2 — lot 007

**TL;DR** — 36 articles (rangs 1101 à 1136), 108 valeurs validées, quatre
checkpoints. Les sept lots couvrent exactement 1 136 / 1 136 articles,
soit 3 408 valeurs motivées. Dix traces de retour sur neuf articles.
Deux null motivés en danger, pour R754-13 et l'annexe 1. Durée jusqu'à
validation assemblée : 1 min 53 s. Quotas finaux non observés. La
production des lots est achevée ; la fusion reste à autoriser.

21 décembre 2026 — Codex.

## Périmètre et méthode

[La fiche de tâche](../../tasks/scores-p2-007.md) prescrit les rangs
1101 à 1136 de la projection P2 hors outre_mer, dans l'ordre source.
Le périmètre global de production est de 1 136 articles parmi les
2 498 du corpus. Les 36 articles vont de R754-13
(LEGIARTI000042805116) à Annexe 12 (LEGIARTI000049995927).
Il s'agit de la fin de la projection. La couverture des six lots
précédents (1 à 1100) a été vérifiée programmatiquement sans exposer
leurs notes au modèle.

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
La lecture du texte et du nota a été ciblée sur les délais, les
compétences, les garanties et le contenu des annexes lorsque
nécessaire. Réutilisation de [lots.py](../2026-12-21-scores-p2/lots.py)
et [scores-p2.py](../../src/scores-p2.py) pour les sous-lots de 10,
10, 10 et 6 articles, les contrôles de périmètre et les écritures
atomiques jq. Aucune évaluation exploratoire, répétition ni comparaison
historique.

## Résultats

[Scores](scores.json) — 36 articles, 108 critères motivés.
[Retours au texte](retours.json) — dix traces par id et critère,
sur neuf articles distincts.

| Note | Importance | Fréquence | Danger |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 9 |
| 1 | 0 | 0 | 0 |
| 2 | 0 | 3 | 5 |
| 3 | 2 | 12 | 4 |
| 4 | 11 | 20 | 6 |
| 5 | 23 | 1 | 10 |
| null | 0 | 0 | 2 |
| Total | 36 | 36 | 36 |

Le lot couvre la fin de l'asile en rétention, les contrôles de
documents, les procédures contentieuses administratives et deux
annexes. L'importance est concentrée sur 4 et 5 (34 articles).
Les dangers critiques portent notamment sur les délais de recours,
la perte de l'appel, l'irrecevabilité et les conséquences de la
méconnaissance du contrat d'engagement. Les neuf dangers nuls
concernent des garanties de libération, d'accès à la défense et
d'information procédurale.

Exemples de jugements distincts : R754-14 (fin immédiate de la rétention
après octroi de la protection) reçoit 5, 3, 0 ; R911-6 (désistement
réputé pour défaut de mémoire complémentaire dans les quinze jours)
reçoit 5, 3, 5 ; R922-11 (droit de demander un avocat d'office)
reçoit 5, 4, 0 ; Annexe 12 (contrat d'engagement à respecter
les principes de la République) reçoit 5, 5, 5.

## Retours au texte et réserves

| Critère | Traces |
| --- | ---: |
| Importance | 3 |
| Fréquence | 0 |
| Danger | 7 |
| Total | 10 |

Deux valeurs null motivées en danger après consultation du texte :

| Article | Information manquante |
| --- | --- |
| R754-13 | Durée du délai d'examen accéléré en rétention, renvoyée au deuxième alinéa de R531-23 dans cet article. |
| Annexe 1 | Contenu des conditions restrictives ou favorables des accords listés ; seules leurs références sont fournies. |

Points de vigilance et limites

- R814-4 : la retenue des documents de voyage au titre du séjour
  irrégulier relève du I ; le II prévoit les autorités compétentes
  à la frontière extérieure ainsi que le récépissé et la restitution
  sans délai si l'étranger renonce à entrer. La rédaction nouvelle
  s'applique à compter du 12 juin 2026.
- R911-1 : délai de recours d'un mois, jugement sous six mois sous
  réserve des exceptions prévues, absence de prorogation par un
  recours administratif. R921-1 et R921-2 : interruption du délai
  restant et nouveau délai de recours après information, respectivement
  en cas d'assignation ou rétention et en cas de détention.
- R921-2-1 : délai ordinaire de quarante-huit heures ; cinq jours
  dans les cas d'asile visés avec points de départ distincts selon
  la décision ; sept jours à compter de la notification personnelle
  de la décision de transfert dans le cas de rétention prévu.
  Les notes transitoires du 12 juin 2026 distinguent les OQTF
  notifiées aux demandeurs ayant introduit leur demande depuis
  cette date et les décisions de transfert notifiées depuis cette
  date. R921-4 traite du délai de jugement et de son point de départ.
- R922-6 : tribunal administratif de Nancy pour le centre de
  rétention et le centre pénitentiaire de Metz, tribunal de
  Montreuil pour le centre de rétention n° 3 du Mesnil-Amelot.
- Annexe 1 : inventaire des accords par continent, comportant
  notamment les conventions intéressant l'Algérie, le Maroc,
  la Tunisie, des programmes vacances-travail et l'accord de
  retrait britannique. Le texte comporte les références des
  accords et de leurs publications, sans reproduire leurs clauses.
  L'appréciation de l'importance tient à l'orientation vers les
  régimes conventionnels. La fréquence repose sur les démarches
  relatives aux nationalités mentionnées. L'annexe ne permet pas
  de déterminer la dangerosité de ces régimes individuels.
  Les dates identiques données aux deux premiers avenants de
  l'accord franco-algérien (28 septembre 1994) et la répétition
  du repère a) pour la Nouvelle-Zélande sont conservées telles
  que dans le texte source.
- Annexe 12 : le refus de souscrire le contrat entraîne le refus
  de délivrance. Les atteintes graves, délibérées et constitutives
  d'un trouble à l'ordre public, commises dans un cadre public
  ou privé, peuvent entraîner refus de renouvellement, retrait
  et éloignement. Les sept engagements couvrent les libertés,
  l'égalité, la dignité, les symboles, l'intégrité territoriale
  et la laïcité. La note porte sur les demandes assujetties au
  contrat ; le champ des dispenses relève des autres dispositions.

La fréquence est une appréciation qualitative des situations de
permanence, sans statistique empirique. Les pilotes comparatifs de
fréquence et danger ont été différés par décision de Thierry. La
concentration de l'importance et l'évaluation simultanée des trois
critères constituent des limites pour la validation pédagogique.
La comparaison historique et le bilan des distributions de l'ensemble
du périmètre restent à réaliser lors de la tâche globale distincte.
Les règles et renvois sont appréciés dans la version du corpus fixée
par la provenance commune, sans vérification juridique externe.

## Contrôles et volume

- Validation des 36 couples id/numero et de l'ordre exact des rangs
  1101 à 1136 ; aucun recouvrement ni lacune avec les 1 100 précédents.
- Les quatre checkpoints concaténés sont identiques à scores.json.
  Les quatre fichiers de suivi concaténés sont identiques à retours.json.
  Les dix couples id/critere des retours sont uniques et valides.
- Les trois champs par article, valeurs autorisées et justifications
  non vides sont validés par le contrôleur partagé. Les 108
  justifications sont distinctes et terminées par un point. Chaque
  null est associé à un retour au texte documenté.
- Empreintes des trois sources, du manifeste et de la projection
  concordantes au début et à l'assemblage. Vérification déterministe
  des sept lots séparés : couverture exacte des 1 136 couples et
  3 408 critères, dans l'ordre source, sans production de fusion.
- 12 915 caractères de résumé, 29 359 de texte et nota ciblés (volume
  des articles distincts), soit 42 274 caractères de contenu ;
  11 168 caractères de justifications produites. Métadonnées, prompt
  et contrôles exclus de ces volumes.
- Durée du relevé initial (21 h 39 min 12 s) au contrôle de
  l'assemblage (21 h 41 min 05 s) : 1 min 53 s, heure de Paris.
  Modèle Codex, configuration exacte non exposée par l'environnement.
  Mesures initiales de Thierry : 17 % du quota 5 h et 12 % du quota
  hebdomadaire restants. Quotas finaux, reset et crédits non observés.
  Aucun achat de crédits ni appel API externe engagé.
- Aucun incident bloquant.

Arrêt à 36 articles de ce lot, 1 136 sur 1 136 pour la série.
La production des lots est achevée. La fusion et le deck relèvent
d'autorisations distinctes.
