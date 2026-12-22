# Deck-001 — Livre IV, titre II

**TL;DR :** Extraire les 211 articles du livre IV, titre II, déjà évalués
dans le corpus P2 léger, puis produire une carte par article. Aucun LLM.

Responsable : user. Préparation : [deck-001-prepare](deck-001-prepare.md).

## Exécution

Depuis la racine du dépôt :

```sh
make deck-extract
make deck
```

La première cible utilise [le filtre jq](../src/deck-001-extract.jq) sur
[ceseda-p2.json](../out/ceseda-p2.json) et produit
`out/ceseda-deck-001-extract.json` : articles complets de la projection,
parties législative et réglementaire, ordre conservé. Le filtre délimite
les numéros de livre et de titre par leur deux-points, indépendamment
de la partie, pour exclure notamment le titre III.

La seconde utilise [la projection des cartes](../src/deck-001.jq) et produit
`out/ceseda-deck-001.json` (JSON indenté) : une liste d'objets recto/verso.

- recto : numéro et chemin (tableau des titres).
- verso : résumé, valeurs d'importance, de danger et de fréquence,
  ainsi que le lien Légifrance. Un null reste null. Les justifications
  demeurent disponibles dans l'extraction.
- Dans Anki, révéler le verso après avoir essayé de retrouver le contenu ;
  la réponse de l'apprenant détermine l'espacement des révisions.

## Contrôles et périmètre

Attendu sur l'instantané actuel : 298 articles distincts, 211 cartes dans
le même ordre, une fréquence indéterminée. Pas de filtrage supplémentaire,
pas de pondération ni de génération du paquet Anki (.apkg) à ce stade.
Les cibles Make reposent sur les dépendances de fichiers et n'écrasent
les sorties qu'après réussite de jq. Tests de préparation : voir la fiche
liée ci-dessus. La production initiale (298 cartes) est obsolète depuis la
[correction du filtre](deck-001-fix-001.md). Relancer make deck et vérifier :

```sh
jq -r '.[].recto.chemin[2]' out/ceseda-deck-001.json | sort | uniq -c
```

Attendu : 211 occurrences de Titre II uniquement. Les deux sorties
[extraction](../out/ceseda-deck-001-extract.json) et
[cartes](../out/ceseda-deck-001.json) restent à republier après correction.
