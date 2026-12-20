# CESEDA — Instructions de reprise pour Codex

## Sources et périmètre

Lire la section pertinente de [chatgpt.md](chatgpt.md), l'entrée demandée
dans [src/ceseda-prompt.yaml](src/ceseda-prompt.yaml) et son bilan dans md/
s'il existe. Le YAML fait autorité pour la projection, les consignes, les
valeurs et les sorties. Ne pas charger les autres entrées inutilement.

Une tâche autorisée porte sur un seul enrichissement complet des 2 498
articles de out/ceseda-text.json. Ne pas lancer le suivant sans demande.
Type, territorialité et priorité sont déjà produits ; les préserver.
Restent importance, fréquence, danger et résumé, dans cet ordre proposé.
Ne pas régénérer le corpus ni télécharger les archives LEGI.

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
- Sauvegarder chaque lot validé dans out/<id>-reprise.json, avec écriture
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

## Validation finale et arrêt

Produire le fichier indiqué par file dans le YAML, dans l'ordre source,
avec exactement une entrée par article. Contrôler globalement les couples
id/numero, l'unicité, la couverture, la structure, les valeurs autorisées,
les justifications spécifiques non vides et les résumés selon la consigne.
Distinguer absence de résultat, null autorisé et zéro. Vérifier la cohérence
sémantique entre lots et signaler les limites, notamment pour les annexes.
Comparer les 158 résultats historiques du critère, s'ils existent, et
documenter les révisions sans écraser les fichiers historiques.

Finaliser le bilan indiqué par result dans le YAML : méthode, provenance,
effectifs, distribution, contrôles, exemples, révisions et limites.
Actualiser chatgpt.md. Signaler le temps et la consommation si observables,
sans les inventer. Présenter le bilan et s'arrêter, même si d'autres
enrichissements restent à produire.

Respecter la politique Git de la racine : demander avant git add et commit,
et avant tout push. Ne pas fusionner les enrichissements ni produire le deck.
