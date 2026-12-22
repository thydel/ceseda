# deck-001-csv-prepare — Préparation de l'export Anki

**TL;DR :** Un filtre jq produit deux champs texte par carte, encodés
en CSV UTF-8 à virgules avec @csv. Aucune dépendance Python pour l'export.

- Responsable : chatgpt.
- Entrée : [JSON du deck](../out/ceseda-deck-001.json), après la
  [correction du périmètre](deck-001-fix-001.md).
- Sorties : [filtre jq](../src/deck-001-csv.jq), cible deck-csv du
  [Makefile](../Makefile), [fiche d'import](deck-001-csv.md).
- Contrôles : 211 enregistrements à deux champs, ordre et contenu
  identiques au JSON ; guillemets, virgules et LF internes correctement
  échappés ; null préservé sous la forme « indéterminée ».
  Refuser le deck obsolète contenant le titre III ; deuxième make
  deck-csv sans recette. Aucun appel LLM ni génération .apkg.

La production et l'import effectifs sont une tâche distincte.

Tests réalisés sur le deck corrigé : relecture CSV indépendante avec le
module csv de Python, concordance exacte des 211 lignes logiques avec
le JSON, rejet d'un titre III et idempotence Make (projection P2 déjà
validée). Contrôle des liens : 796, aucune erreur.
