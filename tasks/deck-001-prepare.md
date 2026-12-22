# deck-001-prepare — Préparation du premier deck

- Responsable : chatgpt.
- Entrée : [projection P2](../out/ceseda-p2.json), filtre Livre IV / Titre II
  retenu par Thierry.
- Sorties : [filtre d'extraction](../src/deck-001-extract.jq),
  [projection des cartes](../src/deck-001.jq), cibles du [Makefile](../Makefile)
  et [fiche de production](deck-001.md).
- Validation : tests sur le corpus réel, 298 articles et cartes, ordre
  préservé, un null en fréquence ; deuxième make deck sans recette.

Tâche achevée par ChatGPT dans le commit initial d6905d1. Les sorties
de production sont du ressort de [deck-001](deck-001.md) (user).

**Rectificatif :** le contrôle initial reproduisait le motif trop large
et ne distinguait pas le titre II du titre III. Voir la
[correction](deck-001-fix-001.md) ; 211 cartes attendues après reprise.
