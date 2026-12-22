# deck-001-fix-001 — Correction du filtre de sélection

**TL;DR :** Le motif non délimité Titre II incluait le titre III.
Délimiter les deux chiffres romains par le deux-points qui suit le titre.
Sur le corpus P2 actuel, 211 articles sont retenus au lieu de 298.

- Responsable : chatgpt.
- Entrée : [projection P2](../out/ceseda-p2.json) ; demande de correction
  de Thierry, suite au [dialogue](../dialog.md).
- Sortie : [filtre jq corrigé](../src/deck-001-extract.jq).
- Validation : 211 identifiants distincts, ordre source, 87 articles du
  titre III exclus, une fréquence null préservée. La réexécution de Make
  sans nouvelle modification ne rejoue aucune recette.

La [production deck-001](deck-001.md) est rouverte : Thierry doit relancer
make deck qui reconstruit les deux JSON par dépendance de fichier. Aucun
nouvel enrichissement ni export CSV dans cette tâche.
