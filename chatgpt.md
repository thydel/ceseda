# CESEDA — Comparaison du PDF Légifrance et de l’extraction LEGI

ChatGPT, 17 décembre 2026. Complément à [gemini.md](gemini.md).

## Quelle version retenir pour AnkiDroid ?

Pour reproduire le code du 15 décembre, prendre le [PDF du dépôt][pdf] comme
référence pour la liste et l’ordre des articles. Le JSON donne des champs structurés
utiles aux cartes, mais il lui manque 29 des 1 131 articles législatifs du PDF.

## Comment Légifrance produit le PDF

Le [lien direct][url] désigne le code par son identifiant, sans date dans l’URL.
Le 17 décembre, le lecteur affichait les mêmes 918 pages et les mêmes dates que
l’exemplaire du dépôt. L’identité octet par octet n’a pas été vérifiée.

- Dernière modification du code indiquée en pied de page le 21 novembre 2026.
- Génération du fichier le 15 décembre 2026 à 21 h 51 min 53 s, heure de Paris.
- Créateur et producteur selon les métadonnées PDF et XMP, Apache FOP 2.11.
- Texte extractible directement, sans OCR.

[Apache FOP][fop] met en pages du XSL-FO et produit ici un PDF. Une transformation
XSLT des données XML vers XSL-FO est plausible. Le fichier ne révèle ni la source
exacte, ni la feuille de style, ni la règle de sélection des versions. La date de
génération antérieure à la consultation indique que le serveur peut resservir un
document déjà produit. Conserver la copie datée pour reproduire la comparaison.

## Quelles références manquent ?

Comparaison des en-têtes « Article » extraits par `pdftotext -layout` avec le champ
`numero` de [ceseda.json](ceseda.json). Les deux listes sont sans doublon. Chaque
numéro du JSON figure dans le PDF.

| Catégorie                     |   PDF |  JSON | PDF seul |
|-------------------------------|------:|------:|---------:|
| L, partie législative         | 1 131 | 1 102 |       29 |
| R, décret en Conseil d’État   | 1 172 | 1 170 |        2 |
| R\*, idem en Conseil des ministres | 65 | 64 | 1 |
| D, décret simple              |   113 |   113 |        0 |
| D\*, idem en Conseil des ministres | 4 | 4 | 0 |
| Annexes                       |    13 |    13 |        0 |
| **Total**                     | 2 498 | 2 466 |       32 |

Les [préfixes réglementaires][ce] précisent la procédure suivie. Les annexes
contiennent notamment des barèmes et des listes de pièces justificatives.

```text
L121-10   L435-4    L436-13   L441-7    L441-8
L591-4    L722-11   L744-10   L761-8
L812-1    L812-2    L812-3    L812-5
L813-2    L813-3    L813-15   L821-1
L831-2    L831-4    L831-6    L831-8    L831-10
L832-2    L832-4    L833-2    L833-4
L834-2    L835-2    L836-2
R761-4    R761-5    R*761-6
```

Pour isoler les articles législatifs déjà extraits, y compris `L312-1 A`, utiliser
le préfixe du numéro. Seuls 573 des 1 102 articles ont un champ `chemin` commençant
par « Partie législative ». Le tri SQL `ORDER BY numero` suit l’ordre lexical.

```sh
jq '[.[] | select(.numero | startswith("L"))]' ceseda.json
```

## Pourquoi les textes diffèrent-ils ?

Le stock [DILA][stock] utilisé date du 8 novembre. Parmi les numéros communs,
R591-1, R591-4, R591-7, R591-11 et R591-12-1 ont changé depuis, en application
du [décret du 17 novembre][decret]. Le rapprochement des numéros ne garantit donc
pas l’identité des textes. Les tableaux demandent aussi un contrôle de mise en page.

Le classement des codes et textes non codifiés (TNC) concerne le texte entier.
Un code en vigueur peut conserver les anciennes versions de ses articles. Le
répertoire `code_et_TNC_non_vigueur` ne recense donc pas à lui seul tous les
articles abrogés. La [DILA][legi] documente la conservation de ces versions.

[legi.py](legi.py) retient uniquement `ETAT == "VIGUEUR"`. Les 2 466 lignes du JSON
ont bien cet état. Une [abrogation différée][etat] (`ABROGE_DIFF`) peut cependant
laisser une disposition applicable à la date visée. Ainsi,
L435-4 manque dans le JSON alors que [l’article 27 de la loi de 2024][loi] prévoit
l’application de cette mesure jusqu’au 31 décembre 2026.

Pour identifier la cause des 32 absences, examiner toutes les versions XML de ces
numéros, leurs identifiants, `ETAT`, `DATE_DEBUT` et `DATE_FIN`. Mettre le stock à
jour jusqu’à la date cible et contrôler les rattachements au sommaire. Les XML
bruts ne figurent pas dans ce dossier. La cause de chaque absence reste à établir.

## Récupérer les publications LEGI avec Wget

Depuis `/data/legi/tar`, où se trouve déjà le stock complet sous son nom d’origine
`Freemium_legi_global_20261108-140000.tar.gz`, relancer cette commande à volonté.

```sh
wget -r -l1 -np -nd -nc -A '*.tar.gz,*.pdf' https://echanges.dila.gouv.fr/OPENDATA/LEGI/
```

- `-r -l1 -np` suit les liens directs de l’index sans remonter au répertoire parent.
- `-nd` dépose les fichiers dans le répertoire courant.
- `-A` sélectionne les archives et la documentation PDF.
- `-nc` saute tout nom déjà présent. Un nouveau stock portant un autre nom sera
  téléchargé. Les anciens fichiers restent sur disque.

L’horodatage à la seconde distingue les livraisons successives. Le risque pratique
avec `-nc` est de conserver un téléchargement incomplet. Après une interruption,
contrôler l’archive concernée avec `gzip -t`. Si le test échoue, déplacer le fichier
hors du répertoire avant de relancer Wget.
Dans un Makefile, utiliser une cible `.PHONY` pour consulter l’index à chaque appel.

### Ordre des mises à jour

Au 17 décembre 2026, l’[index DILA][stock] contient 43 incréments après le stock
du 8 novembre, soit environ 241 Mio. Le premier est `LEGI_20261108-210452.tar.gz`.
Pour actualiser le stock, traiter les incréments suivants dans l’ordre des noms
horodatés. Certains jours comportent plusieurs livraisons.

Wget se limite au téléchargement. Lors de l’application de chaque incrément,
tenir compte des listes de suppression éventuelles, comme le fait l’importateur
[legi.py de Legilibre](https://github.com/Legilibre/legi.py).

- `liste_suppression_legi.dat`
- `liste_suppression_legi_dossier.dat`

### Appliquer les incréments au stock du 8 novembre 2026

Copier le [Makefile](Makefile) seul dans le dossier `legi/` qui contient directement
`global/`. Les archives se trouvent dans `../tar/`. Le stock initial est déjà extrait.
Le Makefile utilise GNU Make, gzip et Python 3 (bibliothèque standard).

```sh
make check
```

Ce contrôle lit les incréments en attente sans modifier le stock. Vérifier la liste
des archives par rapport à l’index DILA, car un fichier absent du disque ne sera
pas détecté. Une fois le contrôle réussi, lancer en série, sans `-j` ni `-k`.

```sh
make
```

La mise à jour concerne tout le stock LEGI. Chaque archive est traitée dans l’ordre
du nom, avec les retraits après les écritures. Les anciennes données sont déplacées
dans `.sauvegardes/`. Prévoir de la place pour ces copies et un incrément décompressé.
Chaque succès crée un témoin vide dans `.cache/` au nom exact de l’archive.
Conserver ce répertoire avec le stock. Ne pas lancer deux mises à jour concurrentes.

Une interruption peut laisser une archive partiellement appliquée. Corriger la cause
et relancer `make` avant d’utiliser le stock. Le premier incrément sans témoin sera
rejoué. Un incrément arrivé après un autre déjà appliqué mais daté plus tôt provoque
un arrêt pour éviter de remplacer des versions récentes par des versions anciennes.

Tests sur archives synthétiques uniquement. Les formats de suppression sont inspirés
de [tar2sqlite.py](https://github.com/Legilibre/legi.py/blob/master/legi/tar2sqlite.py).

[pdf]: LEGITEXT000006070158.pdf
[url]: https://www.legifrance.gouv.fr/download/file/pdf/LEGITEXT000006070158.pdf/LEGI
[fop]: https://xmlgraphics.apache.org/fop/2.11/running.html
[ce]: https://www.legifrance.gouv.fr/ceta/id/CETATEXT000049097087
[stock]: https://echanges.dila.gouv.fr/OPENDATA/LEGI/
[decret]: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000055111384/2026-11-22
[legi]: https://echanges.dila.gouv.fr/OPENDATA/LEGI/DILA_LEGI_Presentation_20170824.pdf
[etat]: https://huggingface.co/datasets/AgentPublic/legi/blob/main/README.md
[loi]: https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000049040318
