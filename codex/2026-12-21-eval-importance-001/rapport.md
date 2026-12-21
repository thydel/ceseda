# Pilote importance — texte intégral et résumé

21 décembre 2026 — Codex.

## Méthode et provenance

Le périmètre est celui de la [fiche](../../tasks/eval-importance-001.md)
et du [plan P2](../../tasks/deck-p2.md). L'évaluation porte sur 100 articles
parmi les 1 287 de priorité 2, au sein du corpus de 2 498 articles. La
sélection est fixée avant les évaluations : 98 quantiles de longueur
(texte + nota, départage par id), puis L446-2 et Annexe 1, dans l'ordre
source. Aucun filtre territorial. Cet échantillon de longueurs permet de
comparer les entrées, sans estimer la distribution des notes de l'ensemble
du code.

Le [manifeste partagé](../2026-12-21-eval-p2/manifest.json) ne contient que
les 100 couples id/numero ; son blob Git est
`18cce8ef21356be73c5c381d93571ff657974f94`. La [provenance](../2026-12-21-eval-p2/provenance.json)
recense les blobs des cinq sources et des projections. Le corpus brut, les
sorties priorité et résumé, le corpus fusionné et le YAML ont été contrôlés
avant projection. Les mêmes couples, dans le même ordre, sont exigés pour
les deux évaluations.

| Entrée | Champs sources | Caractères du contenu |
| --- | --- | ---: |
| [Texte](../2026-12-21-eval-p2/texte.json) | id, numero, chemin, local.texte, local.nota_texte | 133 499 |
| [Résumé](../2026-12-21-eval-p2/resume.json) | id, numero, chemin, local.resume | 31 265 |

Le volume du contenu résumé est de 23,42 % de celui du texte et du nota
(réduction de 76,58 %). Ces chiffres excluent les métadonnées et le prompt ;
ils ne mesurent ni les tokens ni le quota.

Le [prompt texte](prompt-texte.txt) reprend exactement l'entrée importance de
[src/ceseda-prompt.yaml](../../src/ceseda-prompt.yaml), blob
`0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`. Le [prompt résumé](prompt-resume.txt)
substitue le résumé au texte et au nota, y compris dans la demande de
justification. Critère, échelle ordinale 0–5, null, interdiction de quotas,
indépendance de la fréquence et de la territorialité et sortie JSON sont
identiques. Aucune modification du YAML.

## Indépendance des passages

Après autorisation explicite de Thierry, deux sous-agents Codex ont été
lancés en parallèle avec des historiques de conversation vides
(`fork_turns=none`), même modèle et même effort de raisonnement hérités.
Chacun reçoit son prompt et seulement sa propre projection par l'outil
partagé. Les checkpoints et fichiers assemblés portent des préfixes distincts.
Les résultats ne sont rapprochés par l'agent principal qu'après verrouillage
et validation des deux séries. L'espace de fichiers est commun ; la
séparation repose sur les contextes et les consignes d'accès. Il s'agit
d'une comparaison des entrées en contexte de lecture isolé, sans validation
juridique ni garantie d'indépendance statistique du modèle.

Pendant l'attente de l'autorisation, l'agent principal avait réalisé un
premier passage texte de 100 articles, avec un contexte déjà exposé à la
préparation du corpus. Il est conservé dans [exploratoire/texte.json](exploratoire/texte.json),
avec ses checkpoints, et exclu du calcul principal. Aucun des deux
sous-agents n'a reçu ses scores. Ce premier passage constitue une dépense
de temps et de quota éventuelle supplémentaire à prendre en compte.

Les outils réutilisables [pilote.py](../2026-12-21-eval-p2/pilote.py) et
[comparer.py](../2026-12-21-eval-p2/comparer.py) assurent la projection, les
checkpoints atomiques formatés par jq, la validation des couples et du
schéma par [merge-local.py](../../src/merge-local.py), et le rapprochement
postérieur. Les agents attribuent les notes et justifications par lecture
sémantique de chaque article.

## Résultats et contrôles

Les [100 évaluations texte](texte.json) et [100 évaluations résumé](resume.json)
ont été assemblées et revérifiées avec succès, respectivement à partir de
10 et 7 checkpoints. Les couples id/numero et l'ordre sont identiques au
manifeste (100 id et 100 numéros uniques). Chaque résultat contient exactement
le champ importance, une valeur autorisée et une justification spécifique
non vide. Aucun incident de validation. Le [rapprochement par article](comparaison.json)
conserve les notes et justifications des deux passages ; les
[statistiques](statistiques.json) sont calculées à partir de ces données.

| Note | Texte | Résumé |
| ---: | ---: | ---: |
| 0 | 0 | 0 |
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 3 | 6 |
| 4 | 37 | 45 |
| 5 | 60 | 48 |
| null | 0 | 1 |
| Total | 100 | 100 |

### Accord et écarts

Les écarts sont calculés comme note résumé moins note texte, sur les
paires numériques. Les pourcentages utilisent l'effectif numérique de
chaque périmètre. La note null reste visible dans la couverture totale.

| Indicateur | Ensemble | Hors stress |
| --- | ---: | ---: |
| Articles | 100 | 98 |
| Paires numériques | 99 | 97 |
| Accord exact | 73 (73,74 %) | 72 (74,23 %) |
| Accord à un point près | 99 (100 %) | 97 (100 %) |
| Écart signé −1 | 21 | 20 |
| Écart signé 0 | 73 | 72 |
| Écart signé +1 | 5 | 5 |
| Écart absolu ≥ 2 | 0 | 0 |
| Écart signé moyen | −0,162 | −0,155 |
| Écart absolu moyen | 0,263 | 0,258 |
| Null texte / résumé | 0 / 1 | 0 / 1 |

Rapporté aux 100 articles, l'accord exact représente 73 % et l'accord à
un point près 99 %. La matrice des passages distingue explicitement le null.

| Texte ↓ / Résumé → | 0 | 1 | 2 | 3 | 4 | 5 | null |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 2 | 0 | 0 | 1 |
| 4 | 0 | 0 | 0 | 4 | 28 | 5 | 0 |
| 5 | 0 | 0 | 0 | 0 | 17 | 43 | 0 |

Le résumé tend à abaisser la note : 21 baisses d'un point pour cinq
hausses, dont 17 notes 5 ramenées à 4. Le seuil numérique de 90 % est
atteint. La forte concentration des notes sur 4 et 5 limite la portée
de ce test pour la discrimination des articles de moindre importance.
Un seuil de sélection strict à 5 aurait écarté 17 des 60 articles notés
5 sur texte, et retenu cinq articles notés 4 sur texte. L'accord ordinal
à un point près reste compatible avec cet effet de seuil.

## Analyse des justifications et des écarts

L'agent principal a rapproché les justifications après les deux validations,
puis consulté les sources pour les divergences et les conditions pertinentes.
La note texte est une référence de comparaison pédagogique.

### Notes élevées abaissées (21 cas)

| Articles | Texte → résumé | Élément décisif et constat |
| --- | --- | --- |
| L421-19, L421-31 | 5 → 4 | Titre talent du représentant légal et seuil de 90 jours pour la mobilité ICT ; conditions centrales conservées. |
| L422-13, L424-2, L424-14 | 5 → 4 | Maintien du séjour familial, droit au travail dès la demande de carte de réfugié, prise en compte du temps d'asile ; règles conservées. |
| L425-2 | 4 → 3 | Allocation sous conditions d'âge et de ressources ; appréciation différente de sa portée matérielle. |
| L426-9, L426-23 | 5 → 4 | Droit du conjoint de retraité et titre stagiaire, y compris dispense possible sous conditions et interdiction du salariat ; présents dans le résumé. |
| L432-7 | 5 → 4 | Retrait possible du titre pour des infractions en matière d'emploi ou activité indépendante non autorisée ; conséquence conservée. |
| L446-2 | 5 → 4 | Adaptations nombreuses du séjour en Nouvelle-Calédonie ; perte de détail, voir cas de stress. |
| L554-3 | 5 → 4 | Autorisation de travail implicite au bout de deux mois, pendant le droit au maintien ; intacte. |
| L595-2 | 5 → 4 | Adaptations de l'asile en Polynésie française ; suppression du mécanisme Dublin conservée, exceptions procédurales et références exactes condensées. |
| R364-4 | 5 → 4 | Appel en zone d'attente de quatre jours à Wallis-et-Futuna conservé ; obligation de déclaration motivée à peine d'irrecevabilité omise, dispenses d'entrée non détaillées. |
| R421-37-4, R421-37-6 | 5 → 4 | Ressources au SMIC brut annuel et régime talent famille aligné sur la carte principale ; conditions présentes. |
| R426-17 | 5 → 4 | Rejet implicite à 90 jours après dossier complet, condition majeure pour le recours ; conservé. |
| R431-13 | 4 → 3 | Durée minimale et renouvellement du récépissé conservés ; la référence à R431-12 suffit à reconnaître la règle, le contexte du téléservice requiert ce renvoi. |
| R523-11, R523-13 | 4 → 3 | Compétence en rétention pour l'enregistrement de l'asile et maintien de la compétence préfectorale pour l'éloignement ; conservés. |
| R532-68 | 5 → 4 | Rectification d'erreur matérielle de la CNDA dans le mois ; délai et condition conservés. |
| R581-8 | 5 → 4 | Rapprochement de proches sous protection temporaire ; le résumé dit « enfants mineurs du couple », alors que la source couvre les enfants mineurs du demandeur ou ceux de son conjoint. La formulation résumée peut réduire la catégorie. |

La plupart de ces écarts reflètent une différence d'appréciation entre les
niveaux voisins malgré une justification portant sur le même élément.
L446-2, L595-2, R364-4 et R581-8 présentent une perte de précision ou de
contenu pertinente. Le résumé peut rester suffisant pour un premier repérage,
avec retour au texte dans ces cas. Aucun écart numérique d'au moins deux
points à examiner.

### Hausses et null

Les cinq hausses (4 → 5) concernent L200-2 (libre circulation et séjour UE),
L414-11 (exclusions du droit au travail, avec une limite d'un an), L573-4
(hébergement jusqu'au transfert effectif), L833-4 (recours suspensif contre
la destruction d'un bien) et R743-8 (fin immédiate du maintien à disposition
de la justice). Les justifications restent liées à des règles présentes
dans les deux entrées. L833-4 conserve les délais de 48 heures et quinze
jours, mais le résumé renvoie au détail des garanties et ne précise pas
expressément que le premier délai court de la notification ; retour au
texte indiqué pour la démarche concrète.

L761-6 (3 → null) énumère uniquement les articles inapplicables en
Martinique. La source et le résumé contiennent la même liste de renvois.
Le passage texte a valorisé l'utilité de repérer une non-applicabilité ; le
passage résumé a jugé le contenu des règles écartées nécessaire pour noter
leur importance. Cette divergence ne résulte pas d'une omission du résumé.
Le texte intégral seul n'apporte pas davantage de substance à ces renvois ;
les règles référencées sont à examiner avant de trancher la note.

### Cas de stress

- L446-2 (23 325 caractères texte + nota, 5 → 4). La résidence habituelle,
  l'activité salariée accessoire et l'examen civique figurent dans les deux
  justifications ou le résumé. Le régime local du séjour pour soins prévoit
  en particulier le recours à un médecin désigné par convention et une
  possible consultation devant une commission médicale, détails absents du
  résumé. Celui-ci indique explicitement de consulter les adaptations
  relatives au travail, aux soins, aux renouvellements et au regroupement
  familial. Retour au texte nécessaire pour apprécier l'ensemble des droits.
- Annexe 1 (17 185 caractères, 4 → 4). Accord sur l'intérêt d'orientation
  par nationalité. Le texte permet d'identifier précisément les accords,
  leurs avenants et publications ; le résumé expose la structure et donne
  quelques exemples. Une nationalité ou un régime non cité exige la recherche
  dans l'annexe puis dans l'accord applicable. La note concordante est
  cohérente avec l'usage de l'annexe comme liste de références.

### Accord et information conservée

Quelques exemples d'accord exact illustrent la fidélité des conditions
et exceptions essentielles : L233-1 (annulation partielle par le Conseil
d'État reprise dans le résumé), L433-3 (limitation d'applicabilité du
second alinéa indiquée en nota), L426-17 (cinq ans et dispenses de ressources),
L561-5 (preuves alternatives d'état civil), L721-4 (restriction au renvoi
vers un pays à risque), R342-12 (dix heures pour l'appel du parquet et
deux heures pour les observations), R911-1 (délai contentieux et note
transitoire du 12 juin 2026), Annexe 12 (non-souscription et conditions de
retrait ou refus). Les justifications ciblent concrètement l'accompagnement.

L'accord exact peut également masquer des omissions importantes :

- L523-2 (5/5), le résumé signale la nécessité de vérifier les critères
  Schengen et les défauts cumulés de coopération ; il ne donne pas les
  conditions complètes permettant de défendre la personne face au risque de
  fuite présumé.
- R431-14 (5/5), la liste exhaustive des récépissés de première demande
  ouvrant droit au travail est condensée ; les références précises et les
  conditions d'activité selon le code du travail doivent être consultées.
- L656-2 (5/5) et R283-2 (4/4), plusieurs adaptations territoriales des
  règles judiciaires ou de fond sont résumées par un renvoi au détail.

Ces exemples, ainsi que R364-4 et R581-8, montrent que l'accord des notes
ne suffit pas à valider la conservation de chaque garantie ou exception.
La revue porte sur le critère pédagogique ; une vérification juridique
exhaustive de chaque résumé reste hors de ce pilote.

## Recoupement historique

Parmi les 158 résultats de [importance-partiel.json](../../out/importance-partiel.json),
10 couples figurent dans l'échantillon. Les anciennes notes sont scalaires ;
le comparateur les conserve sous cette forme. Aucun historique n'a été lu
par les agents avant notation. Les 148 autres restent hors de ce pilote.

| Article | Historique | Texte | Résumé |
| --- | ---: | ---: | ---: |
| L414-11 | 5 | 4 | 5 |
| L425-2 | 3 | 4 | 3 |
| L425-7 | 5 | 5 | 5 |
| L542-3 | 5 | 4 | 4 |
| L542-6 | 5 | 5 | 5 |
| L612-10 | 5 | 5 | 5 |
| L613-6 | 5 | 5 | 5 |
| R431-13 | 4 | 4 | 3 |
| R431-14 | 5 | 5 | 5 |
| R431-21 | 4 | 3 | 3 |

Six accords exacts texte/historique, sept résumé/historique ; tous à un
point près. L414-11 et L425-2 reprennent les mêmes règles sous une
appréciation différente selon le passage. L542-3 et R431-21 sont abaissés
par les deux passages : perte éventuelle de l'attestation après fin du
maintien pour le premier, compétence territoriale du préfet pour le second.
R431-13 est abaissé uniquement dans le passage résumé, qui mentionne
néanmoins la durée minimale du récépissé et sa possibilité de renouvellement.
Les valeurs historiques ont été préservées.

## Recommandation et limites

L'accord numérique dépasse le seuil de discussion de 90 %. Pour ce
critère, l'entrée résumé paraît exploitable pour une première évaluation
pédagogique, sous réserve d'un mécanisme de retour au texte intégral en cas
de résumé null, exception, renvoi nécessaire, liste incomplète, note
indispensable, adaptation complexe ou formulation susceptible de réduire
un droit. Les cas de stress et les omissions identifiées justifient ce
mécanisme avant toute production. L'effet observé sur les notes 5 mérite
une attention particulière si une sélection repose sur ce seuil.

La séparation des agents évite l'ancrage direct sur les résultats de l'autre
passage. Elle laisse subsister la variabilité de notation entre deux
inférences du même modèle ; le test ne permet pas de mesurer isolément
la part de cette variabilité et celle du changement d'entrée. La
concentration des notes élevées et la sélection non aléatoire par longueur
limitent la généralisation au reste des P2. Le volume de caractères ne
permet pas de déduire une économie de quota. L'acceptation de l'entrée
résumé et des éventuels résultats réutilisables relève de Thierry. Aucune
production de notes P2 ni fusion n'a été lancée.

## Durée et consommation

- Début de tâche relevé à 16 h 45 min 51 s (heure de Paris) ; contrôle
  final des données à 16 h 56 min 37 s, soit 10 min 46 s, y compris
  préparation, passage exploratoire, comparaison et rédaction du bilan.
- Passage texte isolé, 16 h 51 min 17 s à 16 h 53 min 36 s, soit 2 min 19 s.
- Passage résumé isolé, premier checkpoint à 16 h 51 min 42 s, validation
  finale à 16 h 53 min 19 s, soit 1 min 37 s entre ces jalons ; début précis
  non chronométré. Les passages ont été lancés presque simultanément.
- Passage exploratoire préalable de 100 articles, achevé à 16 h 50 min 51 s,
  exclu des 200 évaluations du pilote principal.
- Configuration : Codex, modèle et effort de raisonnement hérités à
  l'identique par les deux agents, sans surcharge explicite ; identifiant
  exact de configuration non exposé aux agents. Le quota initial renseigné
  par Thierry est 64 %. Quota final, reset et crédits débités non observés.
  Aucun achat de crédits ni appel API externe engagé.
