# deck-002-csv — Import du deck P2 complet

**TL;DR :** Générer 1 136 cartes en HTML avec des tags hiérarchiques,
puis importer le CSV dans Anki. Le premier deck reste inchangé.

Responsable : user. Préparation : [deck-002-csv-prepare](deck-002-csv-prepare.md).

Depuis la racine du dépôt :

```sh
make deck-002-csv
```

Sortie : `out/ceseda-deck-002.csv`. Le fichier contient les directives
Anki suivantes, suivies de trois champs CSV à virgules par carte :

```text
#separator:comma
#html:true
#tags column:3
```

- Front : numéro, puis chemin à partir du livre (chemin[1:]).
- Back : résumé et lien cliquable Légifrance ; aucun score.
- Tags : hiérarchie Livre/Titre et partie, séparés par un espace.
  Exemple : Livre-IV::Titre-II législative.
  Six articles directement sous Livre II ont le seul tag Livre-II
  pour la hiérarchie ; deux annexes ont le tag Annexes. Titre Ier
  est normalisé en Titre-I.

Importer en type Basic, vérifier les colonnes Front / Back / Tags et
l'aperçu HTML. Pour conserver le premier deck sans risque de mise à jour
de ses notes, utiliser un type de note Basic distinct ou un profil
de test séparé. Contrôler les 1 136 cartes et les tags dans Anki.
Une fois le résultat validé, cocher la tâche puis committer et pousser.
