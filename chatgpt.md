<!-- markdown-toc-generate-toc -->
<!-- https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1036359 -->
<!--
mkdir -p tmp; echo '$table-of-contents$' > tmp/toc.md
< chatgpt.md pandoc -f gfm -t gfm --toc --toc-depth=6 --template tmp/toc.md --columns=196 | grep -v Table.of.Contents
-->

-   [CESEDA — Journal de travail](#ceseda--journal-de-travail)
    -   [Journaux précédents](#journaux-précédents)
    -   [21 décembre 2026 — Réorientation vers le premier deck](#21-décembre-2026--réorientation-vers-le-premier-deck)
        -   [État acquis](#état-acquis)
        -   [Décision](#décision)
        -   [Nouveau périmètre](#nouveau-périmètre)
        -   [Production proposée](#production-proposée)
        -   [Prochaine étape](#prochaine-étape)
    -   [Préparation de la production — 21 décembre 2026](#préparation-de-la-production--21-décembre-2026)
    -   [Scores-p2-001 du 21 décembre 2026 — Codex](#scores-p2-001-du-21-décembre-2026--codex)
    -   [Découpage des lots restants — 21 décembre 2026](#découpage-des-lots-restants--21-décembre-2026)
    -   [Idempotence des tâches — 21 décembre 2026](#idempotence-des-tâches--21-décembre-2026)
    -   [Scores-p2-002 du 21 décembre 2026 — Codex](#scores-p2-002-du-21-décembre-2026--codex)
    -   [Documentation à deux niveaux — 21 décembre 2026](#documentation-à-deux-niveaux--21-décembre-2026)
    -   [Scores-p2-003 du 21 décembre 2026 — Codex](#scores-p2-003-du-21-décembre-2026--codex)
    -   [Scores-p2-004 du 21 décembre 2026 — Codex](#scores-p2-004-du-21-décembre-2026--codex)
    -   [Scores-p2-005 du 21 décembre 2026 — Codex](#scores-p2-005-du-21-décembre-2026--codex)
    -   [Scores-p2-006 du 21 décembre 2026 — Codex](#scores-p2-006-du-21-décembre-2026--codex)
    -   [Scores-p2-007 du 21 décembre 2026 — Codex](#scores-p2-007-du-21-décembre-2026--codex)
    -   [Fusion finale P2 et mesure de compression — 21 décembre 2026](#fusion-finale-p2-et-mesure-de-compression--21-décembre-2026)
    -   [Projection légère et lien Légifrance — 21 décembre 2026](#projection-légère-et-lien-légifrance--21-décembre-2026)
    -   [Premier deck : livre IV, titre II — 22 décembre 2026](#premier-deck--livre-iv-titre-ii--22-décembre-2026)
    -   [Conventions de dialogue et de tâches — 22 décembre 2026](#conventions-de-dialogue-et-de-tâches--22-décembre-2026)
    -   [Correction du périmètre du premier deck — 22 décembre 2026](#correction-du-périmètre-du-premier-deck--22-décembre-2026)
    -   [Export CSV pour Anki — 22 décembre 2026](#export-csv-pour-anki--22-décembre-2026)
    -   [Deuxième deck P2 complet — 23 décembre 2026](#deuxième-deck-p2-complet--23-décembre-2026)
    -   [Modularisation des instructions — 23 décembre 2026](#modularisation-des-instructions--23-décembre-2026)

# CESEDA — Journal de travail

## Journaux précédents

- [2026-12-19-chatgpt.md](2026-12-19-chatgpt.md) : construction du corpus,
  extraction et validation initiale.
- [2026-12-21-chatgpt.md](2026-12-21-chatgpt.md) : réorganisation, premiers
  enrichissements, résumés, consolidation et pilote importance.

## 21 décembre 2026 — Réorientation vers le premier deck

**TL;DR :** Le corpus est complet. Pour économiser le quota, traiter les
1 136 P2 hors outre_mer sur leurs résumés, trois critères en une seule passe.
Le pilote importance est encourageant ; fréquence et danger restent non
validés expérimentalement. Commencer par 100 articles et calibrer la suite.

### État acquis

- [Corpus fusionné](out/ceseda-text+local.json) : 2 498 articles, tous
  enrichis en type, territorialité, priorité et résumé.
- [Consolidation](tasks/merge-001.md) et [provenance](codex/2026-12-21-merge-001/provenance.md)
  validées structurellement ; corpus initial et résultats historiques
  préservés.
- [Pilote importance](tasks/eval-importance-001.md) : deux agents isolés,
  même configuration, 100 articles par passage. Le
  [rapport](codex/2026-12-21-eval-importance-001/rapport.md) établit 73
  accords exacts, 26 écarts d'un point, un null et aucun écart supérieur
  à un point. Le résumé représente 23,42 % du volume textuel d'entrée ;
  les scores tendent légèrement à baisser (écart moyen signé −0,162).
  La validation concerne l'évaluation de l'importance, pas la validité
  juridique des résumés ni les deux autres critères.

### Décision

Thierry relève 32 % de quota hebdomadaire restant. Pour obtenir un premier
deck sans prolonger la phase expérimentale, il propose de renoncer aux
pilotes [fréquence](tasks/eval-frequence-001.md) et
[danger](tasks/eval-danger-001.md), et d'utiliser directement les résumés
pour les trois critères. Ces deux pilotes sont à différer, non à déclarer
exécutés ou validés. L'extrapolation du résultat importance est une
hypothèse pragmatique, à réexaminer selon les retours du premier deck.
Le texte intégral reste la référence documentaire.

Le [plan P2 précédent](tasks/deck-p2.md) prévoyait d'évaluer tous les P2
avant filtrage territorial et de terminer chaque critère séparément.
La nouvelle stratégie vise le périmètre utile à la première livraison
et mutualise les lectures. Elle n'altère ni les critères ni leurs échelles.

### Nouveau périmètre

À partir de out/ceseda-text+local.json, conserver les articles de
priorité 2 dont la territorialité n'est pas outre_mer. Ne pas exclure
les articles mixtes, ni les neuf a_verifier avant examen.

| Territorialité | Effectif retenu |
| --- | ---: |
| general | 1 102 |
| metropole | 7 |
| mixte | 18 |
| a_verifier | 9 |
| Total | 1 136 |

Les 151 P2 exclusivement ultramarins sont différés, comme les P1 et P0.
Cela évite 453 évaluations de critères sur le périmètre initial P2.
L'ordre du corpus et les couples id/numero sont préservés.

Projection proposée pour les entrées du LLM (sans les scores préexistants,
ni le HTML, ni le texte intégral) :

```sh
jq '[.[] | select(.local.priorite.valeur == 2 and .local.territorialite != "outre_mer") | {id,numero,chemin,local:{resume:.local.resume}}]' out/ceseda-text+local.json
```

La projection et le manifeste devront être reproductibles, versionnés
par leurs empreintes ; le corpus fusionné reste intact.

### Production proposée

1. Adapter le plan, les directives et le YAML avec une variante explicite
   d'entrée résumé. Conserver les consignes historiques et les échelles
   des trois critères. Clarifier la séparation entre résultats partiels
   et sorties canoniques du corpus complet.
2. Préparer une première tâche de production de 100 articles, dans l'ordre
   de la nouvelle projection. Évaluer importance, frequence et danger
   en une seule passe par article pour mutualiser la lecture et les
   interactions avec les outils. Ne pas déduire une note des autres
   notes ni de la priorité ; garder une valeur et une justification
   distinctes pour chaque critère.
3. Prévoir un retour ciblé au texte et au nota si le résumé est insuffisant,
   notamment en présence d'un renvoi, d'une exception ou d'une condition
   décisive. Tracer l'entrée utilisée et la raison du retour pour chaque
   critère concerné. La fréquence reste une estimation qualitative,
   non une statistique mesurée. Ne pas inventer d'information manquante.
4. Valider les 100 couples, les trois champs, leurs valeurs autorisées,
   les justifications et les checkpoints. Mesurer la durée et les quotas
   avant/après ; ajuster les tailles des lots suivants. Ce premier lot
   est destiné à la production, pas à être jeté après calibration.
5. Achever les 1 136 articles (3 408 notes au total), avec reprise par id,
   puis assembler et fusionner les seuls résultats validés dans un nouvel
   instantané explicitement partiel. Les autres articles restent non
   évalués, jamais assimilés à zéro. Les résultats du pilote importance
   restent des références ; ne pas les réutiliser automatiquement.
6. Examiner distributions, neuf territorialités incertaines et sélection
   des candidats à une centaine de fiches. Valider la sélection et les
   garanties du texte source avant de fabriquer le premier deck.

La production en passe unique est une proposition de ChatGPT pour réduire
les coûts de lecture et d'orchestration ; le gain réel est à mesurer.
L'interaction possible entre les trois jugements est une limite de cette
méthode. Le premier lot permettra de vérifier sa pertinence pratique.

### Prochaine étape

Ce journal consigne la décision de périmètre et le plan proposé. Les
directives [AGENTS.md](AGENTS.md), le [registre](tasks.md), le plan P2,
les fiches de tâches et le [YAML](src/ceseda-prompt.yaml) ne sont pas
encore adaptés. Ne lancer aucune tâche de production selon cette nouvelle
stratégie avant mise en cohérence de ces fichiers. Préserver les pilotes
et les journaux antérieurs, ainsi que les quatre fichiers historiques
partiels.

## Préparation de la production — 21 décembre 2026

Le [plan P2 révisé](tasks/deck-p2.md) et les directives sont en cohérence
avec la nouvelle stratégie. Le YAML canonique demeure inchangé ; la
[variante de production](src/ceseda-p2-prompt.yaml) spécifie les trois
critères en passe unique et le retour ciblé au texte. L'outil
[scores-p2.py](src/scores-p2.py) projette le périmètre et valide les
triplets en réutilisant les contrôles existants. La première tâche
[scores-p2-001](tasks/scores-p2-001.md) couvre les 100 premiers rangs
filtrés. Les autres bornes seront fixées après mesure du quota. Aucun
score n'a été produit lors de cette préparation. Les deux pilotes
restants sont différés et non marqués validés.
Le YAML a été analysé et l'outil testé sur un corpus synthétique de
2 498 objets : effectif filtré, contrôle positif et rejet d'une valeur
booléenne. Le test sur le corpus réel reste à effectuer au lancement.


## Scores-p2-001 du 21 décembre 2026 — Codex

Le [premier lot](tasks/scores-p2-001.md) couvre les 100 premiers rangs de
la [projection filtrée](codex/2026-12-21-scores-p2/projection.json), de
L110-3 à L412-4, avec trois jugements distincts par article. Les dix
checkpoints et les [300 valeurs](codex/2026-12-21-scores-p2-001/scores.json)
ont passé la validation structurelle ; 19 retours au texte sur 15
articles, un null motivé en danger. 35 720 caractères de résumé et
15 168 caractères supplémentaires de texte et nota. Le
[rapport](codex/2026-12-21-scores-p2-001/rapport.md) indique les
distributions, les réserves et les contrôles. Du relevé initial à
la validation assemblée, 4 min 44 s ; quotas et crédits non observés.
Le [bilan de série](md/scores-p2.md) fixe le point de reprise à L412-5
(rang 101). Arrêt au périmètre autorisé.

## Découpage des lots restants — 21 décembre 2026

Thierry relève 22 % de quota cinq heures et 25 % de quota hebdomadaire
restants. La consommation exacte du lot 001 n'a pas été isolée ; les
prévisions restent incertaines. Pour limiter les coûts fixes par tâche,
les 1 036 rangs restants sont répartis en cinq lots de 200 et un de 36.
Le [registre](tasks.md) permet de lancer chaque lot séparément, selon
les quotas disponibles. Toutes les bornes et volumes de résumé sont
calculés à partir de la projection et du manifeste déjà validés.
La fusion finale reste à préparer après couverture complète.

## Idempotence des tâches — 21 décembre 2026

Une relance accidentelle de [scores-p2-001](tasks/scores-p2-001.md)
après son achèvement a vérifié les 100 articles, les 300 notes, les dix
checkpoints, les 19 traces de retour, les empreintes des sources et les
564 liens locaux en 30 secondes. Codex a signalé un résultat déjà valide,
sans nouvelle évaluation, modification de fichier ni lancement du lot
suivant. Thierry généralise cette propriété, initialement souhaitée pour
Make, à toutes les tâches autant que possible. La règle est inscrite dans
[AGENTS.md](AGENTS.md) : vérifier avant de produire, reprendre seulement
le travail manquant, préserver les résultats existants et signaler les
incompatibilités plutôt que recalculer silencieusement.


## Scores-p2-002 du 21 décembre 2026 — Codex

Le [lot 002](tasks/scores-p2-002.md) couvre les rangs 101 à 300 de la
projection partagée, de L412-5 à L521-5. Les vingt checkpoints et les
[600 valeurs](codex/2026-12-21-scores-p2-002/scores.json) sont validés ;
52 retours au texte par critère pour 34 articles, trois null motivés.
74 599 caractères de résumé et 51 606 caractères supplémentaires de
texte et nota. Le [rapport](codex/2026-12-21-scores-p2-002/rapport.md)
indique les distributions, limites et contrôles. Du relevé initial à
la validation assemblée, 7 min 56 s. Quotas et crédits non observés.
Le [bilan de série](md/scores-p2.md) fixe la reprise au rang 301,
L521-6. Arrêt à 300 articles sur 1 136, sans fusion.

## Documentation à deux niveaux — 21 décembre 2026

Thierry souhaite pouvoir superviser le flux sans lire immédiatement tous
les détails des rapports et journaux. Nouvelle règle dans AGENTS.md : un
**TL;DR** avant chaque rapport ou section substantielle (environ 30 secondes
pour cinq minutes de détail), suivi de la documentation complète. Les
résultats, anomalies, décisions et actions suivantes doivent apparaître en
premier ; les détails utiles restent disponibles, sans résumé redondant
pour les sections déjà courtes. Application aux deux premiers rapports
scores-p2 et à la section de réorientation du présent journal. Les archives
ne sont pas réécrites rétroactivement.


## Scores-p2-003 du 21 décembre 2026 — Codex

Le [lot 003](tasks/scores-p2-003.md) couvre les rangs 301 à 500 de la
projection partagée, de L521-6 à L722-1. Les vingt checkpoints et les
[600 valeurs](codex/2026-12-21-scores-p2-003/scores.json) sont validés ;
51 retours au texte par critère pour 39 articles, deux null motivés
en danger. 51 884 caractères de résumé et 55 785 caractères de texte
et nota. Le [rapport](codex/2026-12-21-scores-p2-003/rapport.md)
indique les distributions, limites et contrôles. Du relevé initial à
la validation assemblée, 8 min 10 s. Quotas finaux et crédits non
observés. Le [bilan de série](md/scores-p2.md) fixe la reprise au rang
501, L722-2. Arrêt à 500 articles sur 1 136, sans fusion.


## Scores-p2-004 du 21 décembre 2026 — Codex

Le [lot 004](tasks/scores-p2-004.md) couvre les rangs 501 à 700 de la
projection partagée, de L722-2 à R312-10. Les vingt checkpoints et les
[600 valeurs](codex/2026-12-21-scores-p2-004/scores.json) sont validés ;
53 retours au texte par critère pour 46 articles, neuf null motivés
en danger. 55 617 caractères de résumé et 53 648 de texte et nota.
Le [rapport](codex/2026-12-21-scores-p2-004/rapport.md) indique les
distributions, les réserves et la durée de peine incomplète de L824-1.
Du relevé initial à la validation assemblée, 8 min 21 s. Quotas finaux
et crédits non observés. Le [bilan de série](md/scores-p2.md) fixe la
reprise au rang 701, R313-8. Arrêt à 700 articles sur 1 136, sans fusion.


## Scores-p2-005 du 21 décembre 2026 — Codex

Le [lot 005](tasks/scores-p2-005.md) couvre les rangs 701 à 900 de la
projection partagée, de R313-8 à R531-4. Les vingt checkpoints et les
[600 valeurs](codex/2026-12-21-scores-p2-005/scores.json) sont validés ;
29 retours au texte par critère pour 25 articles, aucun null.
54 102 caractères de résumé et 83 165 de texte et nota ciblés.
Le [rapport](codex/2026-12-21-scores-p2-005/rapport.md) précise les
distributions, réserves et adaptations territoriales. Du relevé initial
à la validation assemblée, 8 min 13 s. Quotas finaux et crédits non
observés. Le [bilan de série](md/scores-p2.md) fixe la reprise au rang
901, R531-8. Arrêt à 900 articles sur 1 136, sans fusion.


## Scores-p2-006 du 21 décembre 2026 — Codex

Le [lot 006](tasks/scores-p2-006.md) couvre les rangs 901 à 1100 de la
projection partagée, de R531-8 à R754-12. Les vingt checkpoints et les
[600 valeurs](codex/2026-12-21-scores-p2-006/scores.json) sont validés ;
25 retours au texte par critère pour 25 articles, trois null motivés
en danger du fait de renvois non explicités. 52 959 caractères de
résumé et 21 531 de texte et nota ciblés. Le
[rapport](codex/2026-12-21-scores-p2-006/rapport.md) précise les
distributions, réserves et contrôles. Du relevé initial à la validation
assemblée, 7 min 01 s. Quotas finaux et crédits non observés. Le
[bilan de série](md/scores-p2.md) fixe la reprise au rang 1101, R754-13.
Arrêt à 1 100 articles sur 1 136, sans fusion.


## Scores-p2-007 du 21 décembre 2026 — Codex

Le [lot 007](tasks/scores-p2-007.md) couvre les rangs 1101 à 1136 de la
projection partagée, de R754-13 à Annexe 12. Les quatre checkpoints et
les [108 valeurs](codex/2026-12-21-scores-p2-007/scores.json) sont
validés ; dix retours au texte par critère pour neuf articles, deux
null motivés en danger (R754-13 et Annexe 1). 12 915 caractères de résumé
et 29 359 de texte et nota ciblés. Le
[rapport](codex/2026-12-21-scores-p2-007/rapport.md) précise les
distributions, les réserves et les contrôles. Du relevé initial à la
validation assemblée, 1 min 53 s. Quotas finaux et crédits non observés.
Le [bilan de série](md/scores-p2.md) constate la couverture complète :
1 136 articles sur 1 136, 3 408 critères validés dans les sept lots
séparés. La fusion reste à autoriser.

## Fusion finale P2 et mesure de compression — 21 décembre 2026

**TL;DR :** Les sept lots sont terminés. La fusion et les statistiques sont
préparées en code déterministe ; lancer make -f src/p2.mk. La mesure des
résumés presque aussi longs que leur source est ajoutée (80 %, 90 % et
100 %). Aucune nouvelle inférence, aucune sélection du deck.

La [tâche merge-p2-001](tasks/merge-p2-001.md) décrit les sorties et les
commandes de consultation. Le quota restant annoncé est 11 % (5 h et
hebdomadaire). Les résultats de fusion restent à produire sur le poste
local ; conserver le corpus enrichi précédent et les historiques.
Contrôles de préparation : projection synthétique de 2 498 articles,
1 136 triplets et 1 362 articles inchangés ; seuil 80 %, doublons,
valeurs invalides et refus d'écrasement testés. Les sept fichiers de
scores réels et leurs traces concordent avec les empreintes et le
manifeste : 239 traces, 193 articles distincts. La fusion réelle et la
réexécution de Make restent à vérifier localement.

## Projection légère et lien Légifrance — 21 décembre 2026

**TL;DR :** La fusion est produite. make p2-light extrait les 1 136 articles
évalués, conserve les résumés, notes de classement et justifications, retire
le texte/HTML et nota bruts, et ajoute l'URL officielle de chaque version.

La [projection jq](src/p2-light.jq) contrôle les triplets et l'identité des
couples du manifeste, y compris les valeurs null évaluées. La cible du
[Makefile](Makefile) produit out/ceseda-p2.json sans nouvelle inférence.
Le champ local.legifrance_url est déduit de l'id de version LEGIARTI,
selon la forme https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI…
(observée notamment pour R531-8 et Annexe 12 sur Légifrance). Les résultats
de recherche confirment aussi des URL datées pour L110-3 et L412-5, mais
l'ouverture directe sans date de ces deux exemples n'a pas pu être
confirmée par l'outil web. Aucune interrogation massive du site : les URL
sont des références à vérifier au besoin, non une garantie de disponibilité
ni d'actualité juridique. Les métadonnées date_debut/date_fin sont gardées.
Le format LEGIARTI est conforme pour les 1 136 identifiants du manifeste.
Test synthétique de la cible : projection conforme, null préservé,
seconde exécution Make sans recette. Test réel à effectuer localement.

## Premier deck : livre IV, titre II — 22 décembre 2026

**TL;DR :** Thierry choisit les 298 articles du livre IV, titre II, présents
dans la projection P2. Une carte par article : numéro et chemin au recto,
résumé, trois scores et lien Légifrance au verso. Répétition espacée dans
Anki, sans nouveau classement ni inférence.

La [tâche deck-001](tasks/deck-001.md) décrit les deux cibles Make :
`make deck-extract` conserve les articles sélectionnés avec leurs
enrichissements ; `make deck` produit le JSON recto/verso. Les filtres jq
sont séparés et les sorties sont indentées. Génération du paquet Anki
différée ; les résumés restent des aides pédagogiques expérimentales.

Test sur le corpus réel : 298 articles et cartes, ordre identique au
filtre original, une fréquence null préservée. Make ne relance rien au
second passage. Les sorties ne sont pas commitées : à produire localement.

## Conventions de dialogue et de tâches — 22 décembre 2026

**TL;DR :** La boucle de dialogue sous You peut être publiée sans accord
supplémentaire et n'est pas une tâche. Les modifications de fond restent
soumises à approbation. Chaque tâche a un responsable explicite :
chatgpt, codex ou user ; les méta-tâches sont également enregistrées.

La [méta-tâche meta-conventions-001](tasks/meta-conventions-001.md)
formalise dans [AGENTS.md](AGENTS.md) les conventions approuvées.
Le [registre](tasks.md) distingue la préparation du premier deck
par ChatGPT et sa production locale, achevée par Thierry. Actualiser
les TOC existantes lors de l'ajout de sections. Aucun changement de
données ni nouvelle inférence.

## Correction du périmètre du premier deck — 22 décembre 2026

**TL;DR :** Le motif Titre II sélectionnait également le titre III :
211 + 87 = 298 articles. Thierry confirme l'exclusion du titre III.
Le filtre corrigé délimite les numéros par le deux-points. Relancer
`make deck` pour produire 211 cartes.

La [tâche de correction](tasks/deck-001-fix-001.md) modifie uniquement
le filtre et la documentation ; les JSON existants sont obsolètes
jusqu'à la régénération locale. Le premier test contrôlait l'identité
avec le filtre initial, mais pas le titre exact : c'était insuffisant.
Aucun nouveau traitement LLM et aucun export CSV à ce stade.

## Export CSV pour Anki — 22 décembre 2026

**TL;DR :** Thierry choisit jq @csv plutôt qu'un exporteur Python.
`make deck-csv` produit un CSV à virgules de 211 cartes, avec deux
champs multilignes et sans HTML. Il reste à générer et importer le
fichier sur son poste.

La [préparation](tasks/deck-001-csv-prepare.md) ajoute
[le filtre jq](src/deck-001-csv.jq) et une cible au [Makefile](Makefile).
Le chemin est raccourci uniquement à l'export (chemin[3:]).
Le [JSON structuré](out/ceseda-deck-001.json) reste la source ; le
verso conserve les trois scores, le résumé et l'URL. Le filtre refuse
le deck obsolète qui incluait le titre III. La
[tâche utilisateur](tasks/deck-001-csv.md) décrit l'import Basic.

## Deuxième deck P2 complet — 23 décembre 2026

**TL;DR :** Thierry choisit le corpus P2 léger entier, soit 1 136 cartes.
Le nouveau CSV possède trois colonnes : recto et verso HTML, tags
hiérarchiques. Les scores ne sont pas affichés ; le lien Légifrance
est cliquable. Le premier deck et les données restent inchangés.

La [préparation](tasks/deck-002-csv-prepare.md) ajoute le
[filtre jq](src/deck-002-csv.jq) et `make deck-002-csv` pour produire
out/ceseda-deck-002.csv. Les directives Anki fixent virgule, HTML
et colonne 3 pour les tags. Les exceptions de hiérarchie (six articles
sans titre, deux annexes et Titre Ier) sont prises en compte.
La [tâche utilisateur](tasks/deck-002-csv.md) documente la génération
et l'import, qui restent à faire sur le poste de Thierry.

## Modularisation des instructions — 23 décembre 2026

**TL;DR :** Thierry souhaite réduire AGENTS.md et isoler les conventions
réutilisables, notamment Markdown, dialogue et task. Préserver les règles
spécifiques au CESEDA et proposer une architecture portable entre moteurs.

La [méta-tâche meta-agents-001](tasks/meta-agents-001.md) propose un point d'entrée
court et des modules Markdown ordinaires. Priorité à la proposition compte
tenu du quota hebdomadaire annoncé (environ 4 %). La réorganisation des
instructions est réalisée ; aucun enrichissement ou deck à relancer.

Le point d'entrée [AGENTS.md](AGENTS.md) passe de 208 à 39 lignes.
Les conventions communes sont réparties en trois fichiers sous agents/common/ ;
les instructions propres au projet sont dans [agents/ceseda.md](agents/ceseda.md).
La fiche de tâche détaille la correspondance. Les règles Git essentielles
restent dans le point d'entrée ; aucun traitement de données effectué.
Contrôle des liens : 70 Markdown, 835 liens locaux, aucune erreur.
