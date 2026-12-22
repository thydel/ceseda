# deck-001-csv — Premier import dans Anki

**TL;DR :** Générer le CSV avec make, puis importer les 211 cartes
dans Anki en choisissant le type de note Basic et deux champs.

Responsable : user. Dépendances :
[deck-001](deck-001.md) et [deck-001-csv-prepare](deck-001-csv-prepare.md).

Depuis la racine du dépôt :

```sh
make deck-csv
```

La cible produit `out/ceseda-deck-001.csv` (sans en-tête).
Elle reconstruit au besoin les JSON intermédiaires. Si un ancien JSON
reste présent et que Make ne le reconstruit pas (dates de checkout),
relancer `make -B deck` puis `make deck-csv`.

- Recto : numéro et chemin à partir du quatrième élément (chemin[3:]),
  un élément par ligne.
- Verso : résumé, trois scores, URL Légifrance. Une valeur null est
  affichée comme « indéterminée ».
- Un enregistrement CSV par carte, deux champs : les vrais sauts de
  ligne à l'intérieur des guillemets font partie du champ. wc -l ne
  compte donc pas les cartes.

Dans Anki, importer le CSV en UTF-8, séparateur virgule, type de note
Basic (une seule carte par note), colonne 1 vers Front et colonne 2
vers Back ; ne pas activer l'HTML. Choisir le deck de destination,
vérifier l'aperçu puis les 211 cartes importées. Le bouton de révision
choisi par l'apprenant gère l'espacement ; les scores du corpus sont
informatifs. Voir le
[manuel d'import Anki](https://docs.ankiweb.net/importing/text-files.html).

Cette tâche ne produit pas encore de fichier .apkg.
