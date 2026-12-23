# CESEDA — Instructions pour les agents

## Point d'entrée

Tous les chemins de démarrage ci-dessous sont relatifs à la racine du dépôt.
Lire explicitement les modules applicables, et pas seulement leurs titres :

- [agents/common/dialogue.md](agents/common/dialogue.md) avant toute
  réponse au dialogue ; le dialogue courant est [dialog.md](dialog.md).
- [agents/common/task.md](agents/common/task.md) avant toute création ou
  exécution de tâche ; registre : [tasks.md](tasks.md).
- [agents/common/markdown.md](agents/common/markdown.md) avant toute
  modification documentaire ou rédaction de bilan.
- [agents/ceseda.md](agents/ceseda.md) avant toute intervention spécifique
  au CESEDA (corpus, enrichissements, résultats, decks).

Exécuter uniquement la tâche approuvée par Thierry, dans son périmètre.
Ne pas régénérer le corpus ni télécharger les archives LEGI. Ne pas
fusionner les enrichissements que sur demande explicite d'une tâche de
fusion ; ne pas produire le deck sans autorisation explicite. Ne pas
engager de dépenses supplémentaires sans autorisation.

## Politique Git

Demander avant git add et commit, et avant tout push. Seule exception :
la réponse de dialogue sous You, autorisée sans approbation supplémentaire.
Cette exception ne couvre aucun autre fichier ni l'exécution de la proposition.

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
