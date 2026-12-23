# deck-002-csv-prepare — Préparer le deck P2 complet

**TL;DR :** Exporter les 1 136 entrées P2 vers trois colonnes CSV Anki,
avec HTML, lien Légifrance et tags Livre/Titre/partie. Aucun LLM.

- Responsable : chatgpt.
- Entrée : [ceseda-p2.json](../out/ceseda-p2.json), inchangé.
- Sorties : [filtre jq](../src/deck-002-csv.jq), cible deck-002-csv
  du [Makefile](../Makefile), [fiche d'import](deck-002-csv.md).
- Contrôles : 1 136 cartes dans l'ordre source, trois champs,
  en-têtes Anki exacts, texte échappé, liens, tags et exceptions
  (Livre-II sans titre, Annexes, normalisation de Titre Ier).
  Vérifier la réexécution de Make sans nouvelle recette.

Préserver le deck-001 et tous les JSON. Production locale et import
distincts : [deck-002-csv](deck-002-csv.md).

Tests réalisés sur le corpus P2 réel : relecture indépendante du CSV,
1 136 cartes et trois champs exacts, texte HTML décodé identique,
1 136 liens conformes à leur source, 45 hiérarchies, 655/481 tags de
partie, exceptions traitées. Make idempotent avec la projection P2
validée. Contrôle : 816 liens locaux, aucune erreur.
