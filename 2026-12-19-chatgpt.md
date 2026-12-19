# CESEDA — Comparaison du PDF Légifrance et de l’extraction LEGI

ChatGPT, 17 décembre 2026. Complément à [gemini.md](gemini.md).

## Table des matières

- [Quelle version retenir pour AnkiDroid ?](#quelle-version-retenir-pour-ankidroid-)
- [Comment Légifrance produit le PDF](#comment-légifrance-produit-le-pdf)
- [Quelles références manquent ?](#quelles-références-manquent-)
- [Pourquoi les textes diffèrent-ils ?](#pourquoi-les-textes-diffèrent-ils-)
- [Récupérer les publications LEGI avec Wget](#récupérer-les-publications-legi-avec-wget)
  - [Ordre des mises à jour](#ordre-des-mises-à-jour)
  - [Extraction déjà réalisée avec Make](#extraction-déjà-réalisée-avec-make)
- [Prochaine séance — importer les archives avec Legilibre](#prochaine-séance--importer-les-archives-avec-legilibre)
  - [Installer depuis Git sur Debian 12](#installer-depuis-git-sur-debian-12)
  - [Construire puis actualiser la base](#construire-puis-actualiser-la-base)
  - [Mettre à jour la base avec les nouvelles livraisons](#mettre-à-jour-la-base-avec-les-nouvelles-livraisons)
  - [Extraire le CESEDA en JSON depuis SQLite](#extraire-le-ceseda-en-json-depuis-sqlite)
  - [Enrichir le JSON avec le texte des articles](#enrichir-le-json-avec-le-texte-des-articles)
  - [Comparer les projections textuelles](#comparer-les-projections-textuelles)
  - [Valider le CESEDA avant de produire les fiches](#valider-le-ceseda-avant-de-produire-les-fiches)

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

Comparaison des en-têtes « Article » extraits par `pdftotext -nopgbrk -layout` avec le champ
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

### Extraction déjà réalisée avec Make

Le [Makefile](Makefile) a été lancé depuis `/data/legi`. Il lit `tar/LEGI_*.tar.gz`
et crée les témoins dans `.cache/`. Chaque incrément extrait possède son propre
répertoire horodaté. Les témoins indiquent uniquement le succès de l’extraction.
Les listes de suppression restent distinctes et le stock extrait reste à consolider.

## Prochaine séance — importer les archives avec Legilibre

Utiliser directement les archives compressées de `/data/legi/tar`, stock et
incréments ensemble. Laisser en place les répertoires extraits. Cette voie évite
d’avoir à consolider les XML à la main.

### Installer depuis Git sur Debian 12

Le [dépôt Legilibre](https://github.com/Legilibre/legi.py) fournit le code source.
Le clonage ne crée aucun environnement Python. Le README propose `venv` et `pip`.
On peut aussi employer [uv](https://docs.astral.sh/uv/pip/environments/).
Ici, on garde le Python 3.11 de Debian et on appelle directement le Python du
venv, sans activation. Le dépôt conserve son nom standard `legi.py`.

Commandes proposées par ChatGPT, à tester sur la machine. Les paquets de
développement permettent de compiler le module Python Hunspell si nécessaire.

```sh
sudo apt install git python3-venv python3-dev build-essential libarchive13 hunspell hunspell-fr libhunspell-dev sqlite3
cd /data/legi
git clone https://github.com/Legilibre/legi.py.git
cd legi.py
git rev-parse HEAD
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m legi.tar2sqlite --help
```

`git rev-parse HEAD` affiche le SHA du commit courant, pour la traçabilité.
Cette commande est facultative et ne modifie rien.

### Construire puis actualiser la base

Vérifier l’espace disponible. Le premier import porte sur tout le fonds LEGI.
Prévoir de la marge pour les fichiers temporaires et une éventuelle reconstruction.

```sh
cd /data/legi/legi.py
df -h ..
.venv/bin/python -u -m legi.tar2sqlite ../legi.sqlite ../tar
sqlite3 -readonly ../legi.sqlite "SELECT value FROM db_meta WHERE key='last_update'"
```

Le premier argument désigne la base, le second le répertoire des archives.
L’option `-u` permet de suivre les messages sans attendre le vidage des tampons.
Après chaque collecte par Wget, relancer la même commande d’import. Le programme
s’appuie sur `last_update` pour ignorer les archives déjà traitées. Un stock global
plus récent que ce repère déclenche une reconstruction. Comparer le repère final
à l’horodatage de la dernière archive attendue.

### Mettre à jour la base avec les nouvelles livraisons

Le premier import, terminé le 18 décembre 2026, a produit une base de 150 628
textes en 3 h 52 min 46 s, avec `last_update = 20261217-214803`.
La révision de Legilibre utilisée est `3f29cf3640a6f837fdd83f7ab6d5661aac1d470d`.

Commandes proposées par ChatGPT, depuis `/data/legi`, avec le Makefile actualisé :

```sh
cd /data/legi
make fetch && (cd legi.py && .venv/bin/python -u -m legi.tar2sqlite ../legi.sqlite ../tar)
sqlite3 -readonly legi.sqlite "SELECT value FROM db_meta WHERE key='last_update'"
```

La cible `fetch` télécharge les fichiers manquants sans extraction. L'importateur
reprend la base existante et traite les nouvelles archives. Ne pas supprimer la
base ni lancer la cible `all` pour cette opération. En cas de téléchargement
interrompu, vérifier l'archive concernée avec `gzip -t` avant de reprendre.

Le 18 décembre, la nouvelle livraison disponible est
`LEGI_20261218-213518.tar.gz`. Le repère attendu après import est donc
`20261218-213518`, sauf publication ultérieure. La mise à jour reste à tester.

### Extraire le CESEDA en JSON depuis SQLite

Toutes les commandes suivantes sont lancées depuis `/data/legi`, après
obtention de la base. Les archives DILA sont dans `tar/`, le dépôt externe
Legilibre dans `legi.py/`, notre code dans `cmd/` et les résultats dans
le répertoire courant.

Depuis le répertoire du projet CESEDA dans notre dépôt Git, préparer le code
local (à refaire après une modification des scripts) :

```sh
mkdir -p /data/legi/cmd
cp ceseda.sql textualize.py compare-text.py /data/legi/cmd/
cd /data/legi
```

Le [module export.py][export] de Legilibre fournit déjà un parcours du sommaire.
Tester les vingt premiers éléments :

```sh
PYTHONPATH=legi.py legi.py/.venv/bin/python -m legi.export legi.sqlite 20 --cid LEGITEXT000006070158
```

Cet export parcourt toutes les versions, en largeur, et affiche une succession
d'objets plutôt qu'un document JSON unique. Il sert ici à explorer les données.

Le [schéma SQL][schema] permet de faire directement une extraction à date donnée
avec une CTE récursive. Les racines du sommaire sont identifiées par
`_source = 'struct/' || textes_versions.id`. Les descendants sont reliés par
`sommaires.parent = sections.id`. Les positions sont locales à chaque parent ;
leur concaténation avec des zéros initiaux restitue l'ordre documentaire.

Commencer par vérifier les versions du code :

```sh
sqlite3 -header -column -readonly legi.sqlite "SELECT id, etat, date_debut, date_fin FROM textes_versions WHERE cid='LEGITEXT000006070158' ORDER BY date_debut"
```

La requête [ceseda.sql](ceseda.sql) (code ChatGPT) sélectionne les articles au
15 décembre 2026, date du PDF de référence. Les intervalles sont semi-ouverts
(début inclus, fin exclue). Ne pas filtrer uniquement sur l'état VIGUEUR :
une abrogation différée peut laisser un article applicable.

```sh
set -o pipefail
sqlite3 -bail -readonly -json legi.sqlite < cmd/ceseda.sql | jq . > ceseda-sql.json
```

Le mode JSON de sqlite3 représente le chemin JSON interne comme une chaîne.
Le convertir en tableau avec jq avant de poursuivre :

```sh
jq 'map(.chemin |= fromjson)' ceseda-sql.json > ceseda-sql-structure.json
jq 'length' ceseda-sql-structure.json
jq -r '.[].numero' ceseda-sql-structure.json | sort | uniq -d
```

La CTE a produit 2 498 articles, soit exactement la cardinalité du PDF.
Vérifier qu'une seule version du code couvre la date cible et comparer la liste,
l'ordre et le contenu au PDF. Les bornes, états particuliers, rattachements
manquants et éventuels doublons restent à contrôler. Ne pas masquer les écarts
avec DISTINCT.

### Enrichir le JSON avec le texte des articles

L'inventaire des balises HTML effectué par Thierry montre notamment 218
occurrences de table, 6 476 de tr et 11 705 de td. Un parseur HTML est donc
préférable à une suppression des balises par expressions régulières.

Le script [textualize.py](textualize.py) (code ChatGPT, sans dépendance externe)
conserve tous les champs sources, notamment html, nota et le tableau chemin.
Depuis le 19 décembre 2026, le sous-objet `local` regroupe nos enrichissements.
Le même parseur HTML produit `local.texte` et `local.nota_texte`. Pour migrer,
recopier les deux scripts Python dans `/data/legi/cmd/` et régénérer le JSON
depuis le fichier de structure avec la commande ci-dessous.

Une note absente donne une chaîne vide. La projection TXT ajoute les notes non
vides après le corps de chaque article, séparément du texte normatif.
Utiliser systématiquement jq pour rendre les fichiers JSON lisibles.

Toujours depuis `/data/legi` :

```sh
python3 cmd/textualize.py < ceseda-sql-structure.json | jq . > ceseda-text.json
jq -r '.[] | "Article \(.numero)\n\n\(.local.texte)\n" + (if .local.nota_texte != "" then "\nNota :\n\(.local.nota_texte)\n" else "" end)' ceseda-text.json > ceseda-text.txt
```

Le parseur décode les entités HTML et conserve le contenu des exposants.
Les tabulations séparent les cellules des tableaux. Cette première projection
ne reproduit pas encore les titres hiérarchiques ni la mise en page du PDF.
La textualisation et la comparaison restent à tester.

### Comparer les projections textuelles

Le [TXT de référence](LEGITEXT000006070158.txt) provient de `pdftotext -nopgbrk -layout`.
Son début a été inspecté : les titres d'articles occupent une ligne et les
pieds de page peuvent interrompre un article.

Le script [compare-text.py](compare-text.py) (code ChatGPT) produit une ligne
par article, numéro puis texte séparés par une tabulation. Il normalise les
espaces et Unicode NFC, sans modifier la ponctuation. Côté PDF, il retire les
pieds de page identifiés et les titres hiérarchiques connus en fin de bloc.
Les notes sont exclues de la projection comparative JSON : le PDF ne les
reproduit pas systématiquement. Elles restent dans le JSON enrichi et dans
la projection TXT complète, notamment pour les conditions d'application et
les réserves d'interprétation constitutionnelles.

Après git pull, depuis le répertoire du projet dans notre dépôt :

```sh
cp compare-text.py /data/legi/cmd/
cp LEGITEXT000006070158.txt /data/legi/
cd /data/legi
```

Puis, depuis /data/legi :

```sh
python3 cmd/compare-text.py ceseda-text.json > ceseda-compare-json.txt
python3 cmd/compare-text.py ceseda-text.json LEGITEXT000006070158.txt > ceseda-compare-pdf.txt
wc -l ceseda-compare-{json,pdf}.txt
diff -w ceseda-compare-{json,pdf}.txt > ceseda-compare.diff
```

Après correction de la conversion PDF avec -nopgbrk, les deux projections
comportent 2 498 lignes. Le diff des premières colonnes est vide : les numéros
et leur ordre concordent exactement. La comparaison des corps reste à faire.

Le diff sans contexte et avec -w ignore les différences d'espacement.
Le parseur PDF tolère désormais les espaces dans les titres hiérarchiques
et retire les répétitions de l'en-tête « Articles applicables / Dans leur
rédaction résultant de », en conservant sa première occurrence par article.
Ces corrections restent à vérifier sur le corpus complet.

Diff retourne 1 en présence d'écarts. Vérifier les cardinalités avant
d'interpréter le diff. Cette première version ne reconnaît que les numéros
connus du JSON ; elle ne constitue donc pas une validation indépendante de
la liste des articles. Les annexes, les titres et les tableaux restent à
contrôler sur le résultat réel. Aucun écart de ponctuation n'est neutralisé.

### Valider le CESEDA avant de produire les fiches

1. Reconstituer en SQL le sommaire de `LEGITEXT000006070158` à la date du PDF,
   en suivant les liens parent-enfant et la position dans chaque section.
2. Comparer numéros, ordre et textes avec le PDF du 15 décembre 2026. Vérifier
   en priorité les 29 articles législatifs absents du premier JSON.
3. Définir une vue SQL pour les fiches AnkiDroid. Un export intermédiaire en JSON
   ou en Parquet reste possible si cela facilite les contrôles.

[pdf]: LEGITEXT000006070158.pdf
[url]: https://www.legifrance.gouv.fr/download/file/pdf/LEGITEXT000006070158.pdf/LEGI
[fop]: https://xmlgraphics.apache.org/fop/2.11/running.html
[ce]: https://www.legifrance.gouv.fr/ceta/id/CETATEXT000049097087
[stock]: https://echanges.dila.gouv.fr/OPENDATA/LEGI/
[decret]: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000055111384/2026-11-22
[legi]: https://echanges.dila.gouv.fr/OPENDATA/LEGI/DILA_LEGI_Presentation_20170824.pdf
[etat]: https://huggingface.co/datasets/AgentPublic/legi/blob/main/README.md
[loi]: https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000049040318

[export]: https://github.com/Legilibre/legi.py/blob/3f29cf3640a6f837fdd83f7ab6d5661aac1d470d/legi/export.py
[schema]: https://github.com/Legilibre/legi.py/blob/3f29cf3640a6f837fdd83f7ab6d5661aac1d470d/legi/sql/schema.sql
