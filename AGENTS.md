# CESEDA — Instructions de reprise pour Codex

## Conventions de dialogue et de tâches

Le [dialogue courant](dialog.md) est une boucle de discussion : lire la
section pertinente, analyser, commenter (y compris les critiques et
suggestions), puis proposer une mise en œuvre sous `### You`. Compléter
cette réponse et la committer/pousser ne constitue pas une tâche et ne
requiert aucune approbation supplémentaire. Cette exception est limitée
à la réponse de dialogue, pas à l'exécution de la proposition.
Attendre l'accord de Thierry avant cette exécution.

Toute demande approuvée (web ou dialogue) qui conduit à un changement
du dépôt donne lieu à une ou plusieurs tâches selon les livrables
distincts. Les inscrire dans [tasks.md](tasks.md) et créer leurs fiches :
objectif, entrées, sorties, critères de validation et dépendances utiles.
Indiquer le responsable dans le registre :

- (chatgpt) : modifications du dépôt par ChatGPT.
- (codex) : fiche contenant les directives ou le prompt à exécuter par Codex.
- (user) : commande à lancer ou autre production à réaliser par Thierry.

Séparer préparation et exécution lorsqu'elles relèvent de responsables
différents. Les tâches relatives aux conventions, directives et à la
structure du dépôt sont des méta-tâches ; les déduire des demandes
approuvées et les inscrire dans la section dédiée. La tenue du registre,
des fiches et du journal fait partie de la tâche correspondante, sans
créer de tâches récursives. Ne pas reconstituer artificiellement une
liste exhaustive des tâches historiques.

Pour chaque nouvelle tâche, actualiser le journal courant, ajouter si
utile une cible au Makefile principal et la documentation nécessaire.
Les tâches sans traitement d'articles n'ont pas à produire de JSON ni
à créer de dossier codex/.


Exception `=fix` : une demande explicitement marquée =fix, limitée à une
correction mineure et circonscrite (oubli simple, coquille, ligne manquante),
peut être traitée sans créer de tâche ni d'entrée au journal. Le commit
reste explicite et soumis aux règles habituelles d'approbation et de
synchronisation. Si la correction dépasse ce périmètre, demander une
validation avant de créer une tâche.

Avant tout commit ChatGPT, consulter le registre distant et vérifier
que les tâches (user) préalables annoncées comme terminées sont cochées
et que leurs livrables attendus ont effectivement été poussés. Si une
tâche préalable reste ouverte ou si un livrable annoncé manque,
signaler le risque de commit concurrent et suspendre toute écriture
sur le dépôt, même si Thierry a déjà approuvé le commit. Attendre la
confirmation du push (ou une clarification explicite de la situation),
relire le nouvel état distant et reprendre à partir de celui-ci.
Ne pas prétendre connaître l'état non publié du poste de Thierry.
Vérifier également la tête de branche avant publication et ne jamais
écraser un commit concurrent.

## Sources et périmètre

Lire la section pertinente de [chatgpt.md](chatgpt.md), l'entrée demandée
dans [src/ceseda-prompt.yaml](src/ceseda-prompt.yaml) et son bilan dans md/
s'il existe. Le YAML fait autorité pour la projection, les consignes, les
valeurs et les sorties. Une tâche de comparaison explicitement autorisée
peut tester une projection et un prompt dérivés, sans modifier le YAML
canonique. Ne pas charger les autres entrées inutilement.

Le registre [tasks.md](tasks.md) définit les tâches autorisées et leurs
fiches dans tasks/. Exécuter uniquement l'id demandé, dans les bornes de
sa fiche. Un enrichissement complet peut nécessiter plusieurs tâches.
Les résumés sont consolidés. Pour la production scores-p2, appliquer la
variante [ceseda-p2-prompt.yaml](src/ceseda-p2-prompt.yaml) : trois critères
par article à partir du résumé, avec retour ciblé au texte si nécessaire.
Traiter les P2 non exclusivement ultramarins ; voir [le plan](tasks/deck-p2.md).
Les critères et échelles canoniques restent inchangés. Les tailles
et périmètres des tâches sont définis dans tasks.md et dans leurs fiches.
Type, territorialité et priorité sont déjà produits ; les préserver.
Ne pas régénérer le corpus ni télécharger les archives LEGI.

## Espace de travail

Pour chaque tâche Codex d'enrichissement, créer codex/YYYY-MM-DD-<task_id>/ à la date de son
premier lancement. Y conserver scripts, notes, projections utiles,
checkpoints et résultat du lot ; réutiliser ce dossier lors des reprises.
Indiquer son chemin dans la fiche. Ces artefacts sont destinés à Git,
sous réserve de la politique Git de la racine. tmp/ reste jetable.
Réserver out/ aux résultats finaux complets et conserver les anciens
artefacts historiques à leur emplacement pour ne pas casser les liens.
Les résultats d'un seul niveau de priorité restent dans codex/. Un
instantané du corpus entier portant des champs partiels, explicitement
nommé et autorisé par une tâche de fusion, peut être placé dans out/.

Pour un enrichissement réparti en plusieurs tâches, créer si nécessaire
un dossier commun codex/YYYY-MM-DD-<enrichissement>/, daté du début de
la série, en plus des dossiers individuels. Par exemple :
codex/2026-12-20-resume/ et codex/2026-12-20-resume-001/.
Le dossier commun reçoit les scripts réutilisables, données partagées,
informations de provenance, contrôles et rapports transversaux.
Réutiliser ce dossier pour les tâches suivantes, même à une autre date ;
indiquer son chemin dans les fiches concernées. Mutualiser plutôt que
dupliquer le code ou les données. Les checkpoints et résultats propres
à chaque tâche restent dans son dossier individuel.

## Lots et reprise

Les tâches doivent être autant que possible idempotentes, à entrées et
consignes identiques. Avant toute inférence ou écriture, vérifier l'état
existant : si la tâche est déjà achevée et ses résultats valides, effectuer
seulement les contrôles déterministes utiles, annoncer qu'elle est déjà
terminée et s'arrêter. Ne pas régénérer les résultats, réécrire les
fichiers identiques, ajouter un bilan redondant ou lancer la tâche suivante.
Si la tâche est partielle, reprendre depuis le dernier checkpoint validé.
Si les entrées, consignes ou résultats ne concordent plus, signaler le
blocage et préserver les artefacts ; ne pas relancer silencieusement le
traitement. Privilégier les dépendances Make et les contrôles réutilisables
lorsque c'est possible. L'idempotence vise aussi à économiser le quota.

- Vérifier une fois au démarrage les versions du corpus et du YAML, les
  identifiants et les éventuels résultats de reprise du critère demandé.
- Projeter uniquement les champs d'entrée requis par le YAML. Traiter les
  articles dans l'ordre source, par lots adaptés à leur longueur et à la
  capacité de contexte ; isoler les annexes volumineuses si nécessaire.
- Analyser réellement chaque article. Aucun classement lexical, par chapitre
  ou par déduction des autres notes. Ne pas inventer de contenu ou de
  statistiques. Sélectionner la priorité uniquement si la fiche définit
  ce périmètre ; ne jamais déduire une note de ce classement. Les rangs
  sont alors ceux de la projection filtrée, conservée dans l'ordre source.
  Exception explicite : les tâches scores-p2 excluent outre_mer dès la
  projection, sans déduire aucun score de cette sélection.
- Utiliser des contrôles programmatiques réutilisables, sans réécrire les
  mêmes scripts ni relire l'ensemble des résultats à chaque petit lot.
- Sauvegarder chaque lot validé dans le dossier de travail de la tâche, avec écriture
  atomique, formatage jq et contrôle des nouveaux couples id/numero,
  de leur unicité, structure et valeurs. Reprendre par id, sans retraiter
  les articles déjà validés. Préserver les anciens fichiers *-partiel.json.
- Tenir md/<id>.md à jour aux jalons significatifs : versions des sources,
  nombre traité/total, prochain id, anomalies et décisions. Ne pas multiplier
  les entrées de journal pour chaque petit lot ; chatgpt.md reçoit le bilan
  de fin de tâche ou d'interruption.
- Enchaîner les lots sans attendre une réponse de Thierry. Un compactage
  de contexte n'est pas un point d'arrêt ; reprendre depuis le checkpoint.
  Ne pas inventer une limite de session. En cas de blocage réel ou d'arrêt
  demandé, sauvegarder et indiquer la cause observée et le travail restant.
- Limiter les lectures répétées et les sorties de commandes volumineuses.
  Ne pas engager de dépenses API externes sans autorisation. Ne pas
  supposer connaître le solde de crédits ou le quota restant.

## Documentation

Pour faciliter la supervision de Thierry, documenter à deux niveaux :
- Commencer tout rapport substantiel et toute section longue ou décisionnelle
  de chatgpt.md (ou autre documentation) par un **TL;DR** clairement repérable.
  Le placer juste sous le titre, avant le détail. Viser environ 30 secondes
  de lecture pour cinq minutes de détail (ordre de grandeur : 60 à 80 mots
  pour une section de cinq minutes), et proportionner aux besoins réels.
- Donner les résultats utiles à la décision, l'avancement, les anomalies ou
  réserves significatives, la consommation si connue et la prochaine action.
  Distinguer une décision demandée d'une simple information. Un TL;DR doit
  pouvoir être lu seul pour superviser le travail sans relire le rapport.
- Conserver ensuite les détails, preuves, statistiques, méthodes, limites et
  références nécessaires à la traçabilité et à la reproductibilité. Ne pas
  supprimer d'information utile pour raccourcir artificiellement le rapport.
- Une section déjà concise n'a pas besoin d'un résumé redondant. Ne pas
  répéter le TL;DR global dans chaque sous-section courte. La règle vaut
  aussi pour les comptes rendus de fin de tâche ; n'ajouter aucune inférence
  ou lecture du corpus uniquement pour fabriquer le TL;DR.

Lorsqu'un Markdown possède déjà une table des matières, la mettre à jour
si ses titres changent ou si une section est ajoutée (convention Pandoc
indiquée dans les documents concernés). Ne pas en imposer une aux autres.

Après modification de liens, de titres ou réorganisation des fichiers,
exécuter `make check-links` depuis le projet. Corriger les liens locaux
invalides avant de présenter le bilan ; contrôle hors ligne, sans LLM.

## Budget et arrêt par tâche

Lire l'estimation de quota de la fiche avant exécution, si applicable. Ne pas acheter
de crédits ni autoriser de dépenses supplémentaires. Thierry relève
le quota avant/après ; ne pas inventer ces mesures. Consigner durée,
effectif, volume traité et éventuel blocage. Arrêter à la borne de la
tâche, même si le quota permet de poursuivre. Mettre à jour la fiche et
cocher la tâche dans tasks.md seulement après validation de son périmètre.

## Validation finale et arrêt

Pour chaque tâche d'enrichissement par lots, produire son JSON de lot dans le dossier codex, dans
l'ordre source, avec une entrée par article du périmètre. Pour scores-p2,
chaque entrée contient les trois scores et justifications ; documenter
séparément les retours au texte par id et critère. Ne produire le
fichier final indiqué par file dans le YAML qu'après couverture complète,
assemblage et contrôle de tous les lots. Contrôler globalement les couples
id/numero, l'unicité, la couverture, la structure, les valeurs autorisées,
les justifications spécifiques non vides et les résumés selon la consigne.
Pour les tâches à périmètre P2, vérifier la couverture exacte de la
projection, sans exiger celle du corpus complet à ce stade.
Distinguer absence de résultat, null autorisé et zéro. Vérifier la cohérence
sémantique entre lots et signaler les limites, notamment pour les annexes.
Pour scores-p2, reporter les comparaisons historiques au bilan global
plutôt que les répéter à chaque lot. Ne pas écraser les fichiers historiques.

À la fin de l'enrichissement complet, finaliser le bilan indiqué par result dans le YAML : méthode, provenance,
effectifs, distribution, contrôles, exemples, révisions et limites.
Pour chaque tâche, actualiser sa fiche et chatgpt.md. Signaler le temps et la consommation si observables,
sans les inventer. Présenter le bilan et s'arrêter, même si d'autres
enrichissements restent à produire.

Respecter la politique Git de la racine : demander avant git add et commit,
et avant tout push, sauf pour la réponse de dialogue sous You, autorisée
sans approbation supplémentaire. Cette exception ne couvre aucun autre fichier. Ne fusionner les enrichissements que sur demande
explicite d'une tâche de fusion ; ne pas produire le deck sans autorisation.
