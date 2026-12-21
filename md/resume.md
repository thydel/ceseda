# Enrichissement — résumé (complet)

**Sommaire**

- [Consolidation du 21 décembre 2026 — Codex](#consolidation-du-21-décembre-2026--codex)
- [Méthode et périmètre](#méthode-et-périmètre)
- [Résultats du lot](#résultats-du-lot)
- [Pilote resume-001 du 20 décembre 2026 — Codex](#pilote-resume-001-du-20-décembre-2026--codex)
- [Resume-002 du 20 décembre 2026 — Codex](#resume-002-du-20-décembre-2026--codex)
- [Resume-003 du 20 décembre 2026 — Codex](#resume-003-du-20-décembre-2026--codex)
- [Resume-004 du 20 décembre 2026 — Codex](#resume-004-du-20-décembre-2026--codex)
- [Resume-005 du 20 décembre 2026 — Codex](#resume-005-du-20-décembre-2026--codex)
- [Resume-006 du 21 décembre 2026 — Codex](#resume-006-du-21-décembre-2026--codex)
- [Resume-007 du 21 décembre 2026 — Codex](#resume-007-du-21-décembre-2026--codex)
- [Resume-008 du 21 décembre 2026 — Codex](#resume-008-du-21-décembre-2026--codex)
- [Resume-009 du 21 décembre 2026 — Codex](#resume-009-du-21-décembre-2026--codex)
- [Resume-010 du 21 décembre 2026 — Codex](#resume-010-du-21-décembre-2026--codex)
- [Resume-011 du 21 décembre 2026 — Codex](#resume-011-du-21-décembre-2026--codex)
- [Resume-012 du 21 décembre 2026 — Codex](#resume-012-du-21-décembre-2026--codex)

**État au 21 décembre 2026 : complet, 2 498 articles sur 2 498.**

[Résumés consolidés](../out/resume.json) et
[corpus enrichi](../out/ceseda-text+local.json), validés par merge-001.
Les sections datées ci-dessous conservent l'historique de production.

19 décembre 2026 — ChatGPT, état historique du premier lot.

158 articles sur 2 498 (6,3 %).

Entrée : [ceseda-text.json](../out/ceseda-text.json), blob Git
`394b6764479dbef9fe9db095e82d73ea4ed82aea`.
Consigne : [ceseda-prompt.yaml](../src/ceseda-prompt.yaml), blob Git
`1b1e646c12b7b693537acd4fcba43d9ab6205fe6`.

Sortie intermédiaire : [resume-partiel.json](../out/resume-partiel.json).
Le fichier historique reste conservé. La sortie complète est indiquée ci-dessus.

## Méthode et périmètre

Synthèses rédigées en français après lecture de chaque article et de sa
note. Pour les longues énumérations, les références utiles sont conservées
et la consultation de la liste complète est signalée. Ne remplace pas le
texte officiel.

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

À cette date, les 2 340 autres articles restaient à examiner. Aucun
n'était assimilé à une note nulle ou à zéro : leurs identifiants étaient
absents de la sortie partielle. L'entrée était intacte et la jointure
restait à effectuer.

## Résultats du lot

- Résumés non vides : 158.
- Nombre maximal de mots (séparation sur espaces) : 105.
- Aucun résumé nul.

Contrôles structurels : 158 identifiants uniques ; couples `id` /
`numero` identiques au corpus source ; ordre source conservé ; schéma
`output` respecté ; aucune valeur hors domaine. Ces résultats n'ont pas fait
l'objet d'une validation juridique indépendante.

Point à vérifier dans la source : R431-6 et R431-15-1 renvoient notamment
au 4° de R431-5 ; le texte extrait de ce dernier présente trois points
numérotés et un alinéa non numéroté sur la perte de nationalité française.
Le renvoi est conservé tel quel, sans correction supposée.

Ce premier lot était partiel ; la sélection du deck exigeait une
validation des enrichissements sur le périmètre approprié.

## Pilote resume-001 du 20 décembre 2026 — Codex

Le nouveau parcours suit l’ordre source, indépendamment du lot historique.
Corpus inchangé, consigne `resume` du YAML au blob
`0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`.
Au jalon de 57 articles sur 100, reprise à L154-2, `LEGIARTI000042777460`.
La date commune du 1er mai 2021 mentionnée par les notes renvoyant à
l’article 20 de l’ordonnance du 16 décembre 2020 est consignée ici.

[Résultat du pilote](../codex/2026-12-20-resume-001/resume.json) validé de
L110-1 à L251-5, soit 100 sur 100 et 100 sur 2 498 du nouveau parcours.
Le premier article hors périmètre est L251-6, `LEGIARTI000042777324`.
Aucun identifiant commun avec les 158 résumés historiques, donc aucune
révision historique dans ce lot.

Codex a rédigé chaque synthèse à partir du chemin, du texte et de la note.
Les sept lots ont été contrôlés puis écrits atomiquement avec formatage jq.
Le script `lot.py verifier` lancé avec Python 3 depuis le projet via son
chemin dans le dossier du pilote contrôle l’assemblage, l’ordre des couples
id/numero, l’unicité des identifiants, les clés et le texte brut.
Un second contrôle jq et cmp confirme la couverture et l’identité avec la
concaténation des lots. Les 100 chaînes sont non vides, sans valeur nulle,
avec un maximum de 113 mots séparés par des espaces.

La relecture distingue notamment les versions territoriales des tableaux
et la portée de la décision du Conseil d’État du 24 février 2022 dans
L233-1 et L233-2. Les tableaux exigent de consulter le texte pour le détail.
L157-1 cite une plage allant à L121-18, absent de la séquence fournie.
L235-1 renvoie au titre IV pour l’éloignement alors que le chemin de
L251-1 indique le titre V. Ces renvois sont conservés sans correction.
Les contrôles ne constituent pas une validation juridique indépendante.

## Resume-002 du 20 décembre 2026 — Codex

Même corpus et même consigne que pour le pilote, vérifiés par empreintes Git.
Au jalon de 52 sur 100, reprise à L321-2, `LEGIARTI000042777165`.
La date commune du 1er mai 2021 reste documentée ici. Les dates particulières
et les réserves sont précisées dans les synthèses concernées.

[Lot validé](../codex/2026-12-20-resume-002/resume.json) de L251-6 à L343-4.
Les six checkpoints couvrent les 100 articles demandés, soit 200 sur 2 498
avec le pilote. Premier article hors périmètre, L343-5, `LEGIARTI000042777031`.
Aucun identifiant commun avec les 158 résumés historiques.

L’[outil partagé](../codex/2026-12-20-resume/lot.py) reprend le script du
pilote avec bornes paramétrables et notes identiques numérotées. Chaque
synthèse vient de la lecture du chemin, du texte et de la note correspondante.
Contrôle du schéma, des identifiants uniques, des couples ordonnés et du
texte brut avant sauvegarde atomique avec jq. La comparaison par cmp avec
les six lots assemblés et le contrôle indépendant des couples par jq
confirment la couverture. Aucun résumé nul ou vide, maximum de 106 mots.

La relecture distingue les adaptations territoriales, les réserves de
L312-1 A et la portée de l’annulation partielle de L332-3. Les tableaux
et listes longues nécessitent le texte intégral. L263-1 cite le titre IV
alors que le chemin de L251-7 indique le titre V. Plusieurs adaptations
suppriment un renvoi à L332-4 absent de L223-1 dans le corpus du pilote.
L286-1 répète le titre VI pour L270-1. Aucune correction supposée ni
validation juridique indépendante.

## Resume-003 du 20 décembre 2026 — Codex

Corpus et consigne du pilote vérifiés par le script partagé.
Jalon de 53 sur 100, reprise à L412-7, `LEGIARTI000049055588`.
La date commune du 1er mai 2021 est consignée ici. Les résumés précisent
les dates particulières et distinguent les versions territoriales.

[Résultat](../codex/2026-12-20-resume-003/resume.json) de L343-5 à L421-23,
100 sur 100, soit 300 sur 2 498 avec les deux premiers lots. Arrêt avant
L421-24, `LEGIARTI000042776727`. Sources vérifiées au démarrage, corpus
`394b6764479dbef9fe9db095e82d73ea4ed82aea` et YAML
`0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`.

Lecture individuelle du chemin, du texte et des notes avec l’outil partagé.
Neuf checkpoints atomiques formatés avec jq. Après précision de L421-11,
nouvelle validation du schéma, du texte brut et des identifiants uniques,
comparaison des couples ordonnés avec le corpus et de l’assemblage avec
les checkpoints par cmp. Aucun résumé nul ou vide, maximum de 113 mots.

Les 37 articles de L411-1 à L414-15 communs aux 158 résumés historiques
ont été reformulés puis comparés. L411-4 précise le minimum de trois mois
ajoutés sous plafond pour les contrats courts. L413-3 distingue le conseil
de l’accompagnement soumis à assiduité. L414-5 conserve la possibilité de
réadmission, L414-6 le renouvellement prévu pour la même durée.

Les tableaux de Saint-Barthélemy et de Saint-Martin indiquent L352-4
applicable de plein droit sous réserve des adaptations qui l’abrogent
localement. Le tableau de Wallis et Futuna omet L352-9 alors que L364-2
en adapte la rédaction. Le 3° de L414-4 cite L223-1, renvoi à vérifier.
Les listes de pièces, adaptations locales et motifs de refus ou de retrait
de L421-11 nécessitent le texte intégral. Pas de validation juridique externe.

## Resume-004 du 20 décembre 2026 — Codex

Le script commun a vérifié le corpus et le YAML, inchangés depuis le pilote.
Au jalon de 55 sur 100, reprise à L424-7, `LEGIARTI000042776568`.
La seule note non vide du lot indique la date commune du 1er mai 2021.

[Lot validé](../codex/2026-12-20-resume-004/resume.json) de L421-24 à L426-18.
Sept checkpoints, 100 articles sur 100 et 400 sur 2 498 dans le parcours.
Arrêt avant L426-19, `LEGIARTI000042776446`. Corpus
`394b6764479dbef9fe9db095e82d73ea4ed82aea`, YAML
`0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`.

Lecture individuelle du chemin, du texte et de la note. L’outil commun
a contrôlé les couples ordonnés, l’unicité des identifiants, le schéma
et le texte brut avec sauvegardes atomiques formatées par jq. Vérification
indépendante des couples par jq et comparaison par cmp avec les checkpoints
concaténés. Aucun résumé nul ou vide. Maximum de 106 mots.

Les 35 articles communs aux 158 résumés historiques (L423-1 à L423-23
et L425-1 à L425-11, dont L425-9-1) ont été reformulés puis comparés.
L423-13 précise la délivrance sous conditions au lieu de la seule faculté
de demander. L425-1 distingue plainte de la victime et témoignage.
L425-9 conserve le risque de conséquences exceptionnellement graves.
Les renvois à L412-1 restent explicites sans compléter leur contenu.

L421-31 mentionne le travail puis exclut expressément l’activité salariée.
L424-6 conserve la formulation ambiguë sur le retour volontaire, distincte
de L424-15. L426-12 compte un an depuis la première délivrance pour le
conjoint, L426-13 un an de séjour pour l’enfant. Les longues énumérations
nécessitent le texte intégral. Aucune validation juridique indépendante.

## Resume-005 du 20 décembre 2026 — Codex

Le script commun a vérifié le corpus et le YAML, inchangés depuis le pilote.
Jalon de 54 sur 100, reprise à L436-1, `LEGIARTI000053547093`.
La date commune du 1er mai 2021 est consignée ici. Les dates particulières
et la décision du Conseil d’État sur L433-3 figurent dans les synthèses.

[Lot validé](../codex/2026-12-20-resume-005/resume.json) de L426-19 à L510-1.
Les 11 checkpoints couvrent les articles 401 à 500, soit 169 431 caractères
de texte et de notes. Le script commun a contrôlé le schéma, les identifiants,
l’ordre et les résumés non vides (109 mots au maximum). Contrôle indépendant
par jq des 100 couples id/numero et des 100 identifiants distincts. Le fichier
est identique à la concaténation des checkpoints vérifiée par cmp.

Les quatre articles communs aux 158 résumés historiques, L435-1 à L435-4,
ont été reformulés et comparés. Les renvois à L412-1 restent explicites.
L435-2 rattache les trois ans d’activité à l’organisme d’accueil. L435-4
précise le cumul des mois salariés, les zones et métiers concernés et la
date limite du 31 décembre 2026. Les originaux sont conservés.

Les notes de L436-1, L436-2, L436-4 et L436-7 indiquent le 1er mai 2026.
L441-6 et L441-7 citent L414-1-1, absent du corpus. Le tableau de L443-1
répète L436-9 après L436-1 à L436-7, sans ajout conjectural de L436-8.
Les tableaux et adaptations du Pacifique exigent de consulter le texte
intégral pour chaque exception. Aucune validation juridique indépendante.

Arrêt à 500 sur 2 498. Suivant hors lot, L511-1, LEGIARTI000042776189.

## Resume-006 du 21 décembre 2026 — Codex

Corpus et YAML conformes aux empreintes du pilote selon le script commun.
Les 100 premiers résumés sur 500 sont validés. Reprise à L532-12,
`LEGIARTI000042775944`. La date commune du 1er mai 2021 est consignée
ici. L532-1 distingue les demandes introduites à compter du 12 juin 2026.
L542-1 renvoie à L532-1 sans que ce dernier chiffre le délai de recours.

Jalon de 200 sur 500, reprise à L582-1, `LEGIARTI000042775660`.
L554-1 reprend l’annulation partielle du Conseil d’État du 24 février
2022 concernant l’accès au travail après décision de transfert.

Jalon de 300 sur 500, reprise à L652-3, `LEGIARTI000051908802`.
Les renvois à L542-7 et L614-11 sont conservés sans reconstitution
des articles absents de la tranche. L612-6 distingue les plafonds de cinq
et dix ans. L613-9 fait courir le réexamen depuis la décision.

Jalon de 400 sur 500, reprise à L743-9, `LEGIARTI000048446974`.
L732-4 et L732-5 reprennent la réserve constitutionnelle sur les
renouvellements. Les plafonds cumulés de L741-7 pour plusieurs placements
sont distingués des prolongations de L742-4, L742-6 et L742-7.

[Résultat validé](../codex/2026-12-21-resume-006/resume.json) de L511-1 à
L765-3. Les 28 checkpoints couvrent les 500 articles dans l’ordre du corpus
`394b6764479dbef9fe9db095e82d73ea4ed82aea`, avec le YAML
`0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`. Le script commun a contrôlé
le schéma, les couples, l’unicité et les textes non vides sans balises
(100 mots au maximum). Contrôle indépendant par jq des couples ordonnés
et des 500 identifiants distincts. Identité vérifiée par cmp entre le
résultat et les checkpoints concaténés par jq.

Sur les 158 synthèses historiques, 42 concernent cette tranche, de L541-1
à L542-6 et de L611-1 à L614-19. Toutes reformulées et comparées, sans
écraser les originaux. L542-1 conserve la distinction entre signature et
notification de l’ordonnance. L542-2 précise la destination de l’extradition.
L611-1 distingue le défaut de preuve d’entrée régulière. L614-16 et L614-17
identifient les mesures de surveillance qui cessent dans chaque cas.

Les tableaux appellent une lecture des adaptations. L652-1 et L653-1
indiquent L614-1 à L614-4 de plein droit sous réserve du chapitre, tandis
que L652-3 et L653-3 les écartent. L763-1 répète une plage et laisse
incomplètes les bornes finales après L752-1 et L753-1. Aucune borne
supposée. Les délais de L765-2 varient selon les îles. Les contrôles
automatiques ne valent pas validation juridique indépendante.

Arrêt à 1 000 sur 2 498 avant L766-1, `LEGIARTI000054527426`.

## Resume-007 du 21 décembre 2026 — Codex

[Lot validé](../codex/2026-12-21-resume-007/resume.json) de L766-1 à R313-17.
Les 23 checkpoints couvrent les articles 1001 à 1400 (357 181 caractères
de texte et notes). Le script commun a vérifié les versions du corpus
`394b6764479dbef9fe9db095e82d73ea4ed82aea` et du YAML
`0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155` au démarrage.

Jalons contrôlés pendant l'exécution à 92, 192, 300 et 400 articles.
Le script valide le schéma, les couples id/numero, l'ordre, l'unicité,
les textes non vides et sans balises (100 mots au maximum). Contrôle
indépendant des 400 couples ordonnés et identifiants distincts par jq,
et identité par cmp du résultat avec les checkpoints concaténés.
Les 158 résumés historiques ont été comparés par identifiant. Aucun
article commun à cette tranche. Les résultats historiques sont conservés.

Les notes d'entrée en vigueur commune du 1er mai 2021 sont consignées
ici. Les autres dates, conditions d'application et la réserve du Conseil
constitutionnel de L824-9 sont explicitées dans les résumés concernés.
L824-1 contient « trois d'emprisonnement » sans unité de durée.
R152-1 et R153-1 contiennent la borne R42-42, et R286-2 cite R223-4.
R154-2, R155-2 et R156-2 citent l'annexe 7 via R142-44 alors que cet
article renvoie à l'annexe 6. Ces références sont conservées.

Les tableaux territoriaux et longues listes de destinataires de fichiers
nécessitent de consulter le texte intégral. R284-2, R285-2 et R286-2
précisent la validité de vingt ans de la carte de séjour permanent,
après correction de la formulation initiale et nouvelle validation.
Les contrôles automatiques ne valent pas validation juridique indépendante.

Arrêt à 1 400 sur 2 498 avant R313-18, `LEGIARTI000042807798`.

## Resume-008 du 21 décembre 2026 — Codex

[Lot validé](../codex/2026-12-21-resume-008/resume.json) de R313-18 à R445-4.
Les 30 checkpoints couvrent les articles 1401 à 1800 (343 824 caractères
de texte et notes). Versions vérifiées au démarrage par le script commun :
corpus `394b6764479dbef9fe9db095e82d73ea4ed82aea`, YAML
`0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`.

Jalons contrôlés pendant l'exécution à 89, 203, 304 et 400 articles.
Le script valide le schéma, les couples id/numero, l'ordre, l'unicité,
les textes non vides et sans balises (115 mots au maximum). Contrôle
indépendant des 400 couples ordonnés et identifiants distincts par jq,
et identité par cmp du résultat avec les checkpoints concaténés.
Le contrôle de longueur a conduit à raccourcir R413-4 avant sauvegarde.
Des précisions rédactionnelles ont ensuite été apportées et validées.

Les 30 articles communs aux 158 résumés historiques, de R431-1 à R431-24
puis R435-1 et R435-2, ont été reformulés et comparés. Les résumés
conservent notamment les délais de R431-5, la solution physique de R431-2,
la distinction des attestations de R431-15-1 et les conditions du droit
au travail de R431-14 et R431-15-2. Les originaux sont conservés.

Les notes d'entrée en vigueur commune du 1er mai 2021 sont consignées
ici. Les autres dates et conditions d'application figurent dans les
synthèses concernées. L'examen civique requiert 80 % de bonnes réponses
selon D413-12-2. R422-2 fixe les moyens d'existence à 47 % du SMIC brut
mensuel selon les conditions temporelles de sa note.

R*343-14 cite son propre numéro. R431-6 et R431-15-1 renvoient au 4°
de R431-5, qui ne figure plus dans le texte fourni. R366-4 mentionne
la Polynésie française pour le voyage professionnel en Nouvelle-Calédonie
et cite R431-18 pour certaines dispenses. R442-2 répète des références
et cite R436-43. R445-3 cite R426-58 et R434-23 dans des adaptations
dont les références appellent vérification. Les synthèses suivent le
corpus et les longues adaptations nécessitent la lecture du texte intégral.
Les contrôles automatiques ne valent pas validation juridique indépendante.

Arrêt à 1 800 sur 2 498 avant D445-5, `LEGIARTI000046877476`.


## Resume-009 du 21 décembre 2026 — Codex

[Lot validé](../codex/2026-12-21-resume-009/resume.json) de D445-5 à R655-2.
Périmètre 1801 à 2200, 281 782 caractères de texte et notes.
Versions du corpus et du YAML contrôlées par le script commun :
`394b6764479dbef9fe9db095e82d73ea4ed82aea` et
`0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`.
Jalons contrôlés à 105, 205, 305 et 400 articles.
Les notes communes du 1er mai 2021 sont consignées ici ; les notes
particulières sont reprises dans les résumés.
R446-2 comporte une référence atypique à R422-3 à R422-5 dans la
colonne de version de R422-2 et R552-11 cite R521-23.


Les 19 checkpoints et leur assemblage sont validés par le script partagé.
Les couples id/numero et leur ordre correspondent exactement à la
projection, avec 400 identifiants distincts. Le contrôle jq indépendant
confirme la couverture et cmp confirme l'identité de la concaténation.
Chaque résumé est non vide, sans balises et inférieur à 120 mots
(93 mots au maximum). Aucun null.

Les dix recoupements historiques (R613-1 à R613-7 et R614-1 à R614-3)
ont été comparés. Les règles de compétence, notification, départ
volontaire, interdiction de retour et recours restent cohérentes.
Les conditions temporelles de 2024 et 2026 sont conservées et les
originaux historiques demeurent disponibles.

R521-8, R532-10 et R541-1 illustrent les règles d'attestation, les
délais de recours (un mois ou dix jours selon le cas) et le maintien
pendant la procédure. Les nouvelles conditions matérielles d'accueil
et la distinction entre allocation journalière, forfait financier et
supplément logement sont résumées selon les textes fournis.

Autres références atypiques relevées : D591-9 cite l'annexe 7 alors que
D553-10 désigne l'annexe 8 ; R591-8 renvoie à l'arrêté de R591-7 alors
que R591-6 prévoit cet arrêté. R591-3, R591-6 et R591-10 citent R581-1
pour les adaptations suivies. R654-3 contient le renvoi tronqué L. 572-.
R581-19 conserve le renvoi au règlement 343/2003. Les références
d'origine ne sont pas corrigées par supposition. Les longues listes
d'adaptations et tableaux nécessitent de consulter le texte intégral.
Les contrôles automatiques ne valent pas validation juridique indépendante.

Arrêt à 2 200 sur 2 498 avant R655-3, `LEGIARTI000042805604`.


## Resume-010 du 21 décembre 2026 — Codex

[Lot validé](../codex/2026-12-21-resume-010/resume.json) de R655-3 à
Annexe 9. Périmètre 2201 à 2495, 259 779 caractères de texte et notes.
Versions vérifiées par le script commun : corpus
`394b6764479dbef9fe9db095e82d73ea4ed82aea`, YAML
`0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`.

Jalons contrôlés à 100, 195, 285 et 295 articles. Les 22 checkpoints
(dont dix individuels pour les annexes) et leur assemblage sont validés.
Le contrôle indépendant jq confirme les 295 couples id/numero dans
l'ordre source et les 295 identifiants distincts ; cmp confirme
l'identité avec les checkpoints concaténés. Résumés en texte brut,
non vides, sans balises, de moins de 120 mots (maximum 117). Aucun null.
Aucun identifiant commun aux 158 résumés historiques.

Les notes communes d'entrée en vigueur du 1er mai 2021 sont consignées
ici ; les dates et réserves particulières sont reprises dans les
synthèses correspondantes. R921-2-1 distingue le délai ordinaire de
48 heures et les délais de cinq et sept jours pour les cas spécifiques
d'asile et de transfert. L'annexe 8 distingue le barème de référence
de celui de Guyane et Saint-Martin ; l'annexe 8-1 précise les aides
matérielles cumulables à Mayotte.

Les annexes 1 à 7 présentent des listes d'accords, de données personnelles
et de mentions de documents ; les synthèses en précisent la structure
et le rôle. Les annexes 8 et 8-1 résument les barèmes et leurs conditions
sans reproduire toutes les cases. L'annexe 9 renvoie aux arrêtés sur
les titres de séjour demandés par téléservice.

Les références atypiques sont conservées : R*765-1 et R*766-1 citent
Wallis-et-Futuna dans les adaptations de R*732-3. R764-3, R765-3 et
R766-3 adaptent une mention de 48 heures dans R742-1 alors que le texte
de celui-ci comporte 96 heures. R762-3 et R763-3, comme les autres
adaptations territoriales de ce groupe, citent d'anciens renvois au
code de justice administrative dans R753-5 et R754-8. R752-5 et R753-4
prévoient aussi un avis médical relatif au transfert vers l'État
responsable. L'annexe 1 répète la lettre a) pour la Nouvelle-Zélande.
Ces éléments ne sont pas corrigés par supposition. Les longues
adaptations et les annexes nécessitent de consulter le texte intégral.
Les contrôles automatiques ne valent pas validation juridique indépendante.

Arrêt à 2 495 sur 2 498 avant Annexe 10, `LEGIARTI000049820920`.


## Resume-011 du 21 décembre 2026 — Codex

[Lot validé](../codex/2026-12-21-resume-011/resume.json) : Annexe 10,
article 2496, identifiant `LEGIARTI000049820920`. Versions vérifiées
par le script commun : corpus `394b6764479dbef9fe9db095e82d73ea4ed82aea`,
YAML `0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`. Volume de 252 132
caractères de texte et note (252 005 caractères de texte).

Lecture intégrale par sept portions avec
[outil local de lecture](../codex/2026-12-21-resume-011/lire-annexe.py).
Les lignes non vides (1 690 sur 3 100) sont présentées dans l'ordre
source. Les répétitions exactes après retrait des espaces périphériques
sont remplacées par un renvoi au numéro de première occurrence, ce
qui permet d'examiner les 911 lignes distinctes et toutes leurs
occurrences sans répéter les longues pièces communes.

| Lignes examinées | Rubriques | Contenu |
| --- | --- | --- |
| 1–320 | 1–4 | En-tête, salarié, travailleur temporaire, entrepreneur, talent |
| 321–796 | 5–15 | Talent, carte bleue, recherche, investissement, famille |
| 797–1226 | 16–28 | ICT, saisonnier, études, recherche d'emploi |
| 1227–1705 | 29–37 | Motifs familiaux, regroupement, ASE, liens privés |
| 1706–2203 | 38–52 | Protection, humanitaire, santé, autres cartes de résident |
| 2204–2717 | 53–64 | Rentes, retraité, résident UE, autres motifs, DCEM, renouvellement |
| 2718–3100 | 65–69 | Regroupement familial, admission exceptionnelle, titres locaux |

Le tableau associe catégorie, libellé, références CESEDA et pièces
justificatives. La synthèse rend compte de cette organisation et de
la distinction entre pièces communes et spécifiques, des étapes de
demande et des adaptations territoriales. Elle conserve l'exigence
de rédaction ou traduction en français et la nota de renvoi aux
articles 4 à 6 de l'arrêté du 4 mai 2022 (NOR INTV2212654A).

Quelques références et formulations témoignent de versions antérieures
du dispositif : les rubriques 5, 7, 10 et 11 renvoient notamment à
L421-10, L421-13, L421-17 et L421-18, avec la terminologie « passeport
talent ». La rubrique 6 mentionne dix-huit mois dans un autre État
membre pour la carte bleue européenne. La rubrique 29 mentionne une
certification A2 pour la carte de résident. Les rubriques sont
résumées comme liste documentaire, sans réinterpréter ni actualiser
les conditions juridiques au-delà du texte fourni. Consulter la
rubrique exacte, ses références, ses dispenses et les textes
applicables. La synthèse ne permet pas de reconstituer la liste
exhaustive des justificatifs.

Un checkpoint et un résultat de 116 mots, validés par le script
partagé. Le contrôle jq indépendant confirme le couple id/numero et
la couverture exacte ; cmp confirme l'identité au checkpoint. Aucun
null et aucun identifiant commun aux 158 résumés historiques.
Les contrôles structurels ne valent pas validation juridique indépendante.

Arrêt à 2 496 sur 2 498 avant Annexe 11, `LEGIARTI000049991119`.


## Resume-012 du 21 décembre 2026 — Codex

[Lot validé](../codex/2026-12-21-resume-012/resume.json) des annexes 11
et 12, articles 2497 et 2498, 15 017 caractères de texte et notes.
Versions vérifiées par le script commun : corpus
`394b6764479dbef9fe9db095e82d73ea4ed82aea`, YAML
`0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`.

Lecture intégrale séparée des deux annexes et validation de chaque
checkpoint. L'annexe 11 présente les cinq rubriques du traitement
France-Visas, notamment les données d'identification, la demande,
les consultations et les décisions. L'annexe 12 décrit les sept
engagements du contrat de respect des principes de la République,
avec distinction du refus de délivrance en cas de non-souscription
et des conséquences possibles d'agissements délibérés, graves et
constitutifs d'un trouble à l'ordre public. Aucune note particulière
ni anomalie de structure relevée pour ces deux textes.

Les deux checkpoints et leur assemblage sont validés par le script
partagé. Le contrôle jq indépendant confirme les deux couples
id/numero, leur ordre et leur unicité ; cmp confirme l'identité
avec les checkpoints concaténés. Résumés en texte brut non vides,
sans balises, inférieurs à 120 mots (maximum 109). Aucun null et
aucun recoupement avec les 158 résumés historiques.

Arrêt à 2 498 sur 2 498, fin du corpus. Les douze tâches de production
des lots de résumés sont achevées. La consolidation globale et sa
validation relèvent de la tâche de fusion prévue au registre.


## Consolidation du 21 décembre 2026 — Codex

La tâche [merge-001](../tasks/merge-001.md) assemble les douze lots
produits les 20 et 21 décembre 2026 sur un corpus et une consigne
identiques. Les 165 checkpoints concordent avec leurs douze résultats
finaux. Le [rapport de provenance](../codex/2026-12-21-merge-001/provenance.md)
identifie les sources, les chemins et les empreintes des fichiers.
Le modèle a rédigé les résumés article par article à partir de la
projection YAML. Les lots consignent les modèles utilisés et les
notes temporelles. L'assemblage est déterministe, sans nouvelle
inférence sur les articles.

Le [résultat](../out/resume.json) comporte 2 498 chaînes de texte brut
distinctes, 2 498 couples id/numero uniques et ordonnés, aucun null,
sur 2 437 359 caractères de texte et notes en entrée. Le nombre de
mots (séparation sur espaces) est de 103 349 au total, de 6 à 117
par article, médiane 36 et moyenne 41,37.

| Longueur (mots) | Résumés |
| --- | ---: |
| 1–20 | 389 |
| 21–40 | 1 056 |
| 41–60 | 582 |
| 61–80 | 292 |
| 81–100 | 135 |
| 101–119 | 44 |
| Total | 2 498 |

Le [corpus fusionné](../out/ceseda-text+local.json) conserve exactement
l'ordre et toutes les données d'origine. Le retrait des quatre nouveaux
champs restitue le JSON source à l'identique structurelle ; les valeurs
ajoutées correspondent exactement aux sorties type, priorite,
territorialite et resume. Les quatre tests du script passent ; une
deuxième exécution des trois cibles Make ne rejoue aucune recette.

La projection P2 dans `tmp/ceseda-p2-resume.json` comporte uniquement
id, numero, chemin et local.resume et couvre les 1 287 articles de
priorité 2 dans l'ordre, dont 151 outre_mer, 18 mixte, 7 metropole,
1 102 general et 9 a_verifier. Le filtre territorial interviendra
seulement à la sélection du deck selon le plan autorisé.

Les 158 résumés historiques ont tous une formulation révisée dans le
résultat complet. Les six lots concernés documentent leur comparaison
sémantique (37, 35, 4, 42, 30 et 10 articles). Le fichier
[comparaison-historique.json](../codex/2026-12-21-merge-001/comparaison-historique.json)
présente les deux formulations par id/numero pour chaque article.
Les quatre fichiers partiels sont intacts, empreintes vérifiées.

Exemples : L421-1 précise les conditions d'obtention et de prolongation
du titre salarié en cas de perte involontaire d'emploi ; R532-10
distingue les délais de recours CNDA et l'application temporelle.
R921-2-1 distingue le délai ordinaire de 48 heures et les exceptions
de cinq et sept jours. L'annexe 10 présente les 69 rubriques de pièces
justificatives, avec conditions de traduction et renvoi à l'arrêté
du 4 mai 2022. L'annexe 12 distingue le refus de délivrance et les
conséquences possibles d'un manquement grave au contrat.

Les limites et références atypiques relevées lors de la production
sont décrites dans les bilans précédents. Les résumés des tableaux,
annexes et adaptations ultramarines aident à repérer les sujets et
les renvois ; leur détail doit être lu dans les textes. Les anciennes
références d'annexe 10, les délais de R742-1 cités dans les adaptations
ultramarines et les renvois de R431-6/R431-15-1 nécessitent une
vérification juridique dans les sources pertinentes. La validation
est structurelle et documentaire ; les synthèses ne valent pas
validation juridique indépendante.

La consolidation de resume est terminée. Les critères comparatifs
et le deck restent soumis aux tâches prévues au registre.
