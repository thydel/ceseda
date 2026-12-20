# CESEDA — Instructions de reprise pour Codex

## Sources et périmètre

Lire la section pertinente de [chatgpt.md](chatgpt.md), l'entrée demandée
dans [src/ceseda-prompt.yaml](src/ceseda-prompt.yaml) et son bilan dans md/
s'il existe. Le YAML fait autorité pour la projection, les consignes, les
valeurs et les sorties. Ne pas charger les autres entrées inutilement.

Le registre [tasks.md](tasks.md) définit les tâches autorisées et leurs
fiches dans tasks/. Exécuter uniquement l'id demandé, dans les bornes de
sa fiche. Un enrichissement complet peut nécessiter plusieurs tâches.
Commencer par resume ; les tailles des tâches sont définies dans tasks.md.
Type, territorialité et priorité sont déjà produits ; les préserver.
Ne pas régénérer le corpus ni télécharger les archives LEGI.

## Espace de travail

Pour chaque tâche, créer codex/YYYY-MM-DD-<task_id>/ à la date de son
premier lancement. Y conserver scripts, notes, projections utiles,
checkpoints et résultat du lot ; réutiliser ce dossier lors des reprises.
Indiquer son chemin dans la fiche. Ces artefacts sont destinés à Git,
sous réserve de la politique Git de la racine. tmp/ reste jetable.
Réserver out/ aux résultats finaux complets et conserver les anciens
artefacts historiques à leur emplacement pour ne pas casser les liens.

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

- Vérifier une fois au démarrage les versions du corpus et du YAML, les
  identifiants et les éventuels résultats de reprise du critère demandé.
- Projeter uniquement les champs d'entrée requis par le YAML. Traiter les
  articles dans l'ordre source, par lots adaptés à leur longueur et à la
  capacité de contexte ; isoler les annexes volumineuses si nécessaire.
- Analyser réellement chaque article. Aucun classement lexical, par chapitre
  ou par déduction des autres notes. Ne pas inventer de contenu ou de
  statistiques. Ne pas filtrer selon la priorité ou la territorialité.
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

## Budget et arrêt par tâche

Lire l'estimation de quota de la fiche avant exécution. Ne pas acheter
de crédits ni autoriser de dépenses supplémentaires. Thierry relève
le quota avant/après ; ne pas inventer ces mesures. Consigner durée,
effectif, volume traité et éventuel blocage. Arrêter à la borne de la
tâche, même si le quota permet de poursuivre. Mettre à jour la fiche et
cocher la tâche dans tasks.md seulement après validation de son périmètre.

## Validation finale et arrêt

Pour chaque tâche, produire son JSON de lot dans le dossier codex, dans
l'ordre source, avec une entrée par article du périmètre. Ne produire le
fichier final indiqué par file dans le YAML qu'après couverture complète,
assemblage et contrôle de tous les lots. Contrôler globalement les couples
id/numero, l'unicité, la couverture, la structure, les valeurs autorisées,
les justifications spécifiques non vides et les résumés selon la consigne.
Distinguer absence de résultat, null autorisé et zéro. Vérifier la cohérence
sémantique entre lots et signaler les limites, notamment pour les annexes.
Comparer les 158 résultats historiques du critère, s'ils existent, et
documenter les révisions sans écraser les fichiers historiques.

À la fin de l'enrichissement complet, finaliser le bilan indiqué par result dans le YAML : méthode, provenance,
effectifs, distribution, contrôles, exemples, révisions et limites.
Pour chaque tâche, actualiser sa fiche et chatgpt.md. Signaler le temps et la consommation si observables,
sans les inventer. Présenter le bilan et s'arrêter, même si d'autres
enrichissements restent à produire.

Respecter la politique Git de la racine : demander avant git add et commit,
et avant tout push. Ne pas fusionner les enrichissements ni produire le deck.
