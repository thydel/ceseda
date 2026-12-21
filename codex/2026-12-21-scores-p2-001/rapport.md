# Scores P2 — lot 001

21 décembre 2026 — Codex.

**TL;DR :** 100/1 136 articles traités, 300 notes validées en 4 min 44 s.
15 articles nécessitent un retour au texte (19 traces) ; un null en danger.
77 % des notes d'importance valent 5 : faible pouvoir discriminant.
Aucun blocage ; consommation exacte inconnue. Reprise au rang 101, L412-5.

## Périmètre et méthode

[La fiche de tâche](../../tasks/scores-p2-001.md) prescrit les rangs 1 à 100
de la projection P2 hors outre_mer, dans l'ordre source. Le périmètre
global de production est de 1 136 articles parmi les 2 498 du corpus.
Les 100 articles de ce lot vont de L110-3 (LEGIARTI000042777615) à
L412-4 (LEGIARTI000051562108). Le prochain rang est 101, L412-5
(LEGIARTI000042776874). La projection ne contient que id, numero, chemin
et local.resume.

[Provenance](../2026-12-21-scores-p2/provenance.json),
[projection](../2026-12-21-scores-p2/projection.json) et
[manifeste](../2026-12-21-scores-p2/manifest.json) communs aux futurs lots.

| Source | Blob Git |
| --- | --- |
| Corpus fusionné | e21300f83912bea2ff5a211f778bb3f8b7ce531f |
| YAML canonique | 0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155 |
| Variante P2 | 780c9cba61f1e39ad8afdc56baf3510dc7122f15 |
| Projection | e1f968c1ab70a040b6e89000b5d6f7539937abba |
| Manifeste | 328121b51ab9370d39a9196a6dc58f8abaa39138 |

Le modèle a lu chaque résumé et son chemin, avec les trois critères
distincts de la [variante YAML](../../src/ceseda-p2-prompt.yaml), puis
attribué les valeurs et rédigé une justification spécifique pour chacune.
Les textes/nota sont consultés uniquement lorsque des renvois, garanties,
exceptions ou conditions nécessitent une lecture ciblée. Le code de
[projection et validation](../../src/scores-p2.py) est réutilisé par
[lots.py](../2026-12-21-scores-p2/lots.py) pour les lectures par lot,
les contrôles et les écritures atomiques jq. Dix checkpoints de dix
articles, une seule passe de notation. Aucun fichier de scores pilote
ou historique consulté durant l'évaluation.

## Résultats

[Scores](scores.json) — 100 articles, 300 critères motivés exactement.
[Retours au texte](retours.json) — 19 traces distinctes par id et critère,
sur 15 articles.

| Note | Importance | Fréquence | Danger |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 30 |
| 1 | 0 | 4 | 0 |
| 2 | 0 | 21 | 2 |
| 3 | 1 | 40 | 16 |
| 4 | 22 | 25 | 16 |
| 5 | 77 | 10 | 35 |
| null | 0 | 0 | 1 |
| Total | 100 | 100 | 100 |

La fréquence est une hypothèse qualitative portant sur les situations
régies par la règle, sans données statistiques de fréquentation des
permanences. Par exemple, L312-4 (visa de retour après vol des documents
par le conjoint) reçoit 5 en importance, 1 en fréquence et 3 en danger,
alors que L342-8 (irrecevabilité d'une irrégularité antérieure lors de
seconde prolongation) reçoit 5, 2 et 5. Les règles protectrices comme
L251-2 (protection du séjour permanent contre l'OQTF du régime européen)
peuvent être incontournables avec un danger nul. Ce premier segment
de code couvre notamment les conditions d'entrée, le séjour et
l'éloignement du régime européen, la zone d'attente et l'asile à la
frontière ; sa distribution ne décrit pas l'ensemble des P2.

## Retours au texte et réserves

| Critère | Traces |
| --- | ---: |
| Importance | 8 |
| Fréquence | 2 |
| Danger | 9 |
| Total | 19 |

Les 15 articles concernés représentent 15 168 caractères de texte et nota.
Les retours ont notamment permis de vérifier les réserves constitutionnelles
de L312-1 A, l'annulation partielle de L332-3 et les catégories précises de
dispense de visa de L412-2. Le résumé de L412-2 signale lui-même que la
liste doit être consultée ; le retour a précisé les cartes et leurs
fondements pour importance et fréquence.

L240-1 reçoit null pour le danger. Le texte intégral énumère plusieurs
exclusions de dispositions d'asile sans exposer la substance des règles
exclues ; leur portée défavorable exacte reste indéterminable à partir
de cet article. Le renvoi de L263-1 au chapitre I du titre IV est conservé
tel qu'il figure dans la source, même si le chapitre relatif aux OQTF
du régime européen relève du titre V. Le danger de rétention peut être
noté à partir de la conséquence explicitement prévue. L352-9 renvoie
au délai de son premier alinéa pour l'exécution ; le risque est apprécié
à partir du caractère non suspensif de l'appel et de l'exécution d'office,
sans supposer un délai différent. L312-7 renvoie au règlement ETIAS et
sa nota ne renseigne pas le calendrier opérationnel ; la fréquence
porte sur le champ des voyageurs dispensés de visa tel que défini par
la règle. Pour L412-4, le texte comporte encore plusieurs mentions
« passeport talent » : la notation porte sur l'obligation de délivrance
de la carte correspondant au visa prévu, en conservant les références.
Les renvois non résolus ne sont pas complétés par des suppositions.

La lecture commune des trois critères n'est pas une comparaison
expérimentale avec trois passages séparés. Seul le pilote importance
avait été effectué ; l'usage des résumés pour fréquence et danger
constitue l'hypothèse de production décidée par Thierry. La cohérence
pédagogique et les garanties précises sont à revoir avant la diffusion
du deck. Les comparaisons historiques sont reportées au bilan global,
conformément aux instructions.

## Contrôles et volume

- Le validateur canonique a confirmé les 100 couples id/numero et leur
  ordre, avec les trois champs exacts, valeurs autorisées et justifications
  non vides. Les 300 justifications sont distinctes et terminées par un point.
- Concaténation des dix checkpoints identique à scores.json, concaténation
  des dix fichiers de traces identique à retours.json. Les 19 couples
  id/critere des retours sont uniques et valides.
- Les empreintes des trois sources, du manifeste et de la projection
  concordent après assemblage.
- 35 720 caractères de résumé, 15 168 caractères supplémentaires de
  texte et nota consultés, soit 50 888 caractères de contenu ; 34 435
  caractères de justifications produites. Ces chiffres ne comprennent pas
  le chemin, les prompts, les métadonnées et les contrôles.
- Aucun incident de lecture, d'écriture ou de validation bloquant.
- Du relevé initial à la validation assemblée, 4 min 44 s
  (17 h 41 min 54 s – 17 h 46 min 38 s, heure de Paris).
  Modèle Codex, configuration exacte non exposée par l'environnement ;
  quotas 5 h et hebdomadaire avant/après, reset et crédits non observés.
  Aucun achat de crédits ni appel API externe engagé.

Arrêt à 100 articles sur les 1 136 du périmètre. Aucun autre lot,
fusion ou deck.
