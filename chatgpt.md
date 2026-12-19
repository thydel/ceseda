# CESEDA — Journal de travail

## Réorganisation

19 décembre 2026 — Notes de ChatGPT d’après les choix de Thierry.

### Première étape — rangement du dépôt

- `src/` contient `ceseda.sql`, `textualize.py`, `compare-text.py` et l’ancien
  Makefile renommé `fetch-tar.mk`. Le contenu des quatre fichiers est inchangé.
- `data/` contient le [PDF de référence](data/LEGITEXT000006070158.pdf).
- `out/` contient [son extraction texte](out/LEGITEXT000006070158.txt).
- `tmp/` est réservé aux intermédiaires. Git ignore les fichiers de travail.
- `attic/` conserve `gemini.md`, `legi.py`, `ceseda.json` et `ceseda.parquet`.
  La copie `ceseda-jq.json` a été retirée. Elle reste dans l’historique Git.

### Deux contextes indépendants

Exporter une fois par shell deux chemins absolus. Remplacer les exemples par
les chemins locaux. `CESEDA_REPO` désigne le dossier du projet contenant ce
journal. `LEGI_WORK` désigne le dossier contenant `legi.sqlite`. Les deux
peuvent se trouver sur des disques différents.

```sh
export CESEDA_REPO=/chemin/vers/4llm/2026-12-17-ceseda
export LEGI_WORK=/autre/disque/legi
```

### Produire le CESEDA depuis la base existante

Prérequis : GNU Make, Bash, GNU coreutils, sqlite3, jq et Python 3.
Le dossier de travail doit exister et contenir `legi.sqlite`. Les archives
et Legilibre ne sont pas nécessaires pour cette étape.

```sh
cd "$CESEDA_REPO" && make install
cd "$LEGI_WORK" && ./cmd/legi.mk
```

Le Makefile de tête crée `cmd/` et utilise `install -C` pour éviter les copies
inutiles. Il installe `ceseda.sql`, `textualize.py`, `fetch-tar.mk`, `controle.jq` et `legi.mk`.
Le script de comparaison reste dans le dépôt. Code et commandes de ChatGPT.

Depuis le dossier de travail, `./cmd/legi.mk` équivaut à
`make -f cmd/legi.mk texte`. Les cibles se succèdent dans cet ordre.

1. `extraction` produit `out/ceseda-sql.json` avec SQLite en lecture seule.
2. `structure` produit `out/ceseda-sql-structure.json` en décodant `chemin`
   avec jq pour obtenir un tableau.
3. `texte` produit `out/ceseda-text.json` avec `local.texte` et
   `local.nota_texte`. C’est la cible par défaut.

Le 15 décembre 2026 servait à comparer le code au PDF. Désormais, SQLite
sélectionne les versions en vigueur au jour local de l’extraction parmi celles
présentes dans la base. Make renouvelle l’extraction au changement de jour.
Cela ne télécharge aucune mise à jour. Pour vérifier le résultat et le dernier
import depuis le dossier de travail :

```sh
jq length out/ceseda-text.json
sqlite3 -readonly legi.sqlite "SELECT value FROM db_meta WHERE key='last_update'"
```

### Installation de Legilibre et premier import — reconstitution a posteriori

Étapes déjà réalisées sous Debian 12, résumées d’après le journal précédent.
Commandes adaptées aux chemins actuels, sans nouvelle exécution. Ne pas les
relancer pour produire le CESEDA depuis la base existante.

```sh
sudo apt install git python3-venv python3-dev build-essential libarchive13 hunspell hunspell-fr libhunspell-dev sqlite3
cd "$LEGI_WORK" && git clone https://github.com/Legilibre/legi.py.git
cd "$LEGI_WORK/legi.py"
git checkout 3f29cf3640a6f837fdd83f7ab6d5661aac1d470d
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m legi.tar2sqlite --help
```

Premier import depuis les archives déjà présentes dans `tar/`. Cette commande
écrit dans la base et peut la reconstruire lors d’un changement de stock.

```sh
cd "$LEGI_WORK/legi.py" && .venv/bin/python -u -m legi.tar2sqlite ../legi.sqlite ../tar
```

Le 18 décembre 2026, le premier import a produit 150 628 textes en 3 h 52 min 46 s.
Le repère relevé était `last_update = 20261217-214803`.

### Contrôler et exporter le JSON intégral

Après `make install`, avec les deux variables définies, lancer au choix :

```sh
cd "$LEGI_WORK" && ./cmd/legi.mk controle
cd "$LEGI_WORK" && ./cmd/legi.mk export
```

La cible `export` inclut le contrôle. Elle copie le fichier complet dans
`$CESEDA_REPO/out/ceseda-text.json` sans commit. Les anomalies sont signalées
sans filtrage. Vérifier que `numeros_absents` vaut zéro et `doublons` est vide
avant d’utiliser `numero` comme clé pour cette extraction. Le SQL applique
un intervalle de validité dont la date de fin est exclue.

Pour la territorialité, conserver `chemin`, `numero`, `local.texte` et
`local.nota_texte` selon `src/ceseda-prompt.yaml`. Garder `id` pour la jointure.

### Opérations indépendantes

Depuis le projet, `make txt` extrait le texte du PDF avec `pdftotext`
(paquet poppler-utils). Le [PDF Légifrance][pdf] se récupère manuellement
avec un navigateur. Le téléchargement automatisé a renvoyé une erreur 403.
Après export du JSON complet, utiliser `src/compare-text.py` dans le projet
et placer les projections dans `tmp/`.

Après installation, télécharger les archives uniquement sur demande.

```sh
cd "$LEGI_WORK" && make -f cmd/fetch-tar.mk fetch
```

Traiter la reconstruction de SQLite séparément. À terme, documenter dans
`HOWTO.md` la séquence testée depuis un clone propre.

[pdf]: https://www.legifrance.gouv.fr/download/file/pdf/LEGITEXT000006070158.pdf/LEGI

## Enrichissement — territorialité

19 décembre 2026 — ChatGPT.

Entrée : [ceseda-text.json](out/ceseda-text.json), blob Git
`394b6764479dbef9fe9db095e82d73ea4ed82aea`.
Consigne : [ceseda-prompt.yaml](src/ceseda-prompt.yaml), blob Git
`8931a38541a6603a4407ce6d1102c9b0dbcdffce`.

La projection suit le schéma `input` du YAML ; la sortie
[territorialite.json](out/territorialite.json) suit `output` et `values`.
Elle contient un objet par article, dans le même ordre, sans duplication des
textes. La jointure se fera sur `id`.

Première qualification assistée par ChatGPT : préclassement des titres
relatifs à l'outre-mer (424 articles), recherche de mentions territoriales
dans les chemins, textes et notas, puis examen ciblé des cas particuliers.
Il ne s'agit pas de 2 498 inférences indépendantes par LLM. Les mentions
institutionnelles sans restriction de portée (ministre des outre-mer, etc.)
ne suffisent pas à changer la qualification. Les dispositions qui ont des
effets en métropole malgré un chemin ultramarin ne sont pas exclues d'emblée.
Les renvois et la portée juridique implicite n'ont pas tous été vérifiés :
c'est un classement pédagogique initial, non une validation juridique.

| Valeur | Articles |
| --- | ---: |
| `outre_mer` | 402 |
| `mixte` | 34 |
| `metropole` | 11 |
| `general` | 2042 |
| `a_verifier` | 9 |
| Total | 2498 |

Il reste 2 096 articles si l'on exclut uniquement `outre_mer`. Les neuf
`a_verifier` restent dans le corpus à examiner. Aucun enrichissement n'a été
fusionné dans le JSON source.

Contrôles : 2 498 identifiants uniques, correspondance exacte des couples
`id` / `numero` avec l'entrée, ordre conservé, valeurs autorisées uniquement.
Le fichier a été relu depuis GitHub et comparé à la sortie produite.

Depuis le dépôt, pour retrouver les effectifs et les cas à vérifier :

```sh
jq 'group_by(.local.territorialite) | map({territorialite: .[0].local.territorialite, n: length})' out/territorialite.json
jq -r '.[] | select(.local.territorialite == "a_verifier") | .numero' out/territorialite.json
```
