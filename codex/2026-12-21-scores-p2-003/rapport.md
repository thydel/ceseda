# Scores P2 — lot 003

**TL;DR** — 200 articles (rangs 301 à 500), 600 valeurs validées, vingt
checkpoints. La série atteint 500 / 1 136 articles. Le lot comporte
51 retours par critère sur 39 articles et deux null motivés en danger.
Les protections procédurales expliquent 82 dangers nuls tandis que 61
articles présentent un danger critique. Durée de traitement et validation :
8 min 10 s. Quotas finaux non observés. Reprise au rang 501, L722-2,
uniquement sur lancement autorisé.

21 décembre 2026 — Codex.

## Périmètre et méthode

[La fiche de tâche](../../tasks/scores-p2-003.md) prescrit les rangs 301 à
500 de la projection P2 hors outre_mer, dans l'ordre source. Le périmètre
global de production est de 1 136 articles parmi les 2 498 du corpus.
Les 200 articles vont de L521-6 (LEGIARTI000049051252) à L722-1
(LEGIARTI000042775232). Le prochain rang est 501, L722-2
(LEGIARTI000042775230). La projection ne contient que id, numero, chemin
et local.resume. La couverture des deux lots précédents (1 à 300) a été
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
[Retours au texte](retours.json) — 51 traces par id et critère,
sur 39 articles distincts.

| Note | Importance | Fréquence | Danger |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 82 |
| 1 | 0 | 3 | 0 |
| 2 | 0 | 35 | 2 |
| 3 | 0 | 67 | 8 |
| 4 | 36 | 64 | 45 |
| 5 | 164 | 31 | 61 |
| null | 0 | 0 | 2 |
| Total | 200 | 200 | 200 |

Le segment couvre l'enregistrement de l'asile, l'examen et les recours,
le droit au maintien, les conditions matérielles d'accueil, les droits des
personnes protégées, les transferts, les autres protections, les décisions
d'éloignement et le début du livre sur leur exécution. L'importance reste
concentrée sur 4 et 5, en raison de la portée de ces dispositions sur les
droits et la défense des personnes. La fréquence constitue une
appréciation qualitative, sans données statistiques de fréquentation.
La distinction entre les niveaux élevés d'importance reste un jugement
pédagogique et pourra être affinée lors de la sélection du deck.

Les jugements restent distincts : L611-3 (interdiction d'OQTF des mineurs)
reçoit 5, 4, 0 ; L612-6 (interdiction de retour après OQTF sans délai)
reçoit 5, 4, 5 ; L632-7 (visa après abrogation d'une expulsion ancienne)
reçoit 4, 1, 4. Les nombreuses garanties d'information, de motivation et
de recours contribuent à la distribution des dangers nuls. Les contraintes
de délai, d'éloignement, de retrait de l'accueil et de privation de
liberté expliquent celle des dangers élevés ou critiques.

## Retours au texte et réserves

| Critère | Traces |
| --- | ---: |
| Importance | 19 |
| Fréquence | 0 |
| Danger | 32 |
| Total | 51 |

Les 39 articles ont nécessité 55 785 caractères de texte et nota.
Les retours ont notamment précisé les présomptions de fuite et conditions
de rétention de L523-1 à L523-3, les règles de clôture et notification
de L531-38 et L531-39, la fin anticipée du maintien de L542-2,
les échéances d'accueil de L551-14 et la cessation et le rétablissement
de L551-16, les restrictions de circulation et de séjour dans les
adaptations territoriales, les huit présomptions de fuite de L612-3
et les protections contre l'expulsion assorties de dérogations de
L631-2 et L631-3.

Deux valeurs null motivées après retour au texte, toutes deux en danger :

- L610-1 : le texte désigne des dispositions et un chapitre applicables
  au public du livre II sans en exposer les conséquences défavorables
  complètes.
- L630-1 : le texte applique les dispositions d'expulsion référencées
  selon L253-1 sans détailler leurs effets propres sur le régime européen.

Pour L630-1, la lecture ciblée a confirmé le null après l'enregistrement
du checkpoint ; la trace de retour a été complétée atomiquement, les
notes déjà enregistrées sont conservées.

Points de vigilance et limites :

- L532-1 : la source applicable aux demandes introduites à compter du
  12 juin 2026 énumère la compétence de la CNDA, sans préciser un délai
  de recours. L542-1 conserve le renvoi au délai visé à L532-1. Aucun
  délai chiffré supplémentaire n'a été déduit de ces articles.
- L551-16 : la rédaction distingue précisément les six motifs de
  cessation de l'accueil et ouvre le rétablissement seulement lorsque
  les causes des trois premiers motifs ont cessé.
- L554-1 : la nota reproduit l'annulation partielle par le Conseil
  d'État du 24 février 2022, pour l'accès au travail des demandeurs
  d'asile faisant l'objet d'une décision de transfert. La note
  d'importance tient compte de cette annulation.
- L592-2 et L593-2 : la lecture intégrale précise la suppression de la
  détermination européenne de l'État responsable, l'adaptation des
  règles d'emploi et l'inapplicabilité de certaines dispositions.
- L654-2, L655-2 et L656-2 : le renvoi au premier alinéa de L614-11
  est conservé tel que dans la source, avec les motifs supplémentaires
  d'OQTF et la limitation à la collectivité lorsque le séjour est
  autorisé ailleurs en France. Le renvoi n'a pas été complété par
  hypothèse.
- Les droits et procédures sont appréciés sur le corpus et ses notas,
  y compris les conditions transitoires. Les dispositions référencées
  dont le contenu ne figure pas dans l'article ne sont pas reconstituées
  par intuition.

La fréquence et le danger issus des résumés n'ont pas fait l'objet des
pilotes comparatifs différés par décision de Thierry. La lecture commune
des critères et la forte concentration de l'importance constituent des
limites à considérer lors de la validation pédagogique. Les comparaisons
historiques sont reportées au bilan global. Aucune vérification juridique
externe du corpus dans cette tâche.

## Contrôles et volume

- Validation des 200 couples id/numero et de l'ordre exact des rangs
  301 à 500 ; aucun recouvrement ni lacune avec les 300 précédents.
- Les vingt checkpoints concaténés sont identiques à scores.json.
  Les vingt fichiers de suivi concaténés sont identiques à retours.json.
  Les 51 couples id/critere des retours sont uniques et valides.
- Les trois champs par article, valeurs autorisées et justifications
  non vides sont validés par le contrôleur partagé. Les 600
  justifications sont distinctes et terminées par un point.
- Les empreintes des trois sources, du manifeste et de la projection
  concordent au début et à l'assemblage.
- 51 884 caractères de résumé, 55 785 de texte et nota ciblés, soit
  107 669 caractères de contenu ; 63 876 caractères de justifications
  produites. Les métadonnées, le prompt et les contrôles sont exclus.
- Durée du relevé initial (20 h 45 min 12 s) au contrôle de l'assemblage
  (20 h 53 min 22 s) : 8 min 10 s, heure de Paris. Modèle Codex,
  configuration exacte non exposée par l'environnement. Les mesures
  initiales de Thierry indiquent 100 % du quota 5 h et 25 % du quota
  hebdomadaire restants ; quotas finaux, reset et crédits non observés.
  Aucun achat de crédits ni appel API externe engagé.
- Aucun incident bloquant.

Arrêt à 200 articles de ce lot, 500 sur 1 136 pour la série. Aucun
autre lot, fusion ou deck.
