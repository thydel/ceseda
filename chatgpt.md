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

## Protocole d'enrichissement

Les enrichissements de `local` sont décrits dans
[ceseda-prompt.yaml](src/ceseda-prompt.yaml). Une entrée limitée à `id` et
`description` identifie une tâche à préparer, pas une consigne exécutable.

### Préparer une entrée

- `id` : nom du nouveau champ dans `local` ; `description` : objectif
  pédagogique et sens du champ.
- `key` : clé de jointure, `id` (identifiant LEGIARTI de la version).
- `input` : gabarit de projection du JSON d'entrée, limité aux champs
  nécessaires ; les feuilles `null` désignent les champs à conserver.
- `output` : gabarit d'une réponse par article, comprenant `id`, `numero`
  et le nouveau champ dans `local`.
- `values` : valeurs autorisées pour chaque nouveau champ, lorsqu'il a
  un domaine discret.
- `file` : chemin du JSON produit, normalement `out/<id>.json`.
- `result` : chemin du bilan, normalement `md/<id>.md`.
- `prompt` : consigne autonome, critères de décision, traitement des cas
  ambigus et forme attendue de la réponse.

Les chemins du YAML sont relatifs à la racine du projet. Les gabarits
de projection ne sont pas des JSON Schema formels.

### Exécuter et contrôler

1. Vérifier la clé et projeter uniquement les champs du schéma `input`
   (par exemple avec jq), sans transmettre inutilement l'intégralité
   du corpus au modèle.
2. Appliquer la consigne aux articles. Privilégier un calcul déterministe
   lorsque le champ peut en être déduit ; si un classement combine calcul
   et examen sémantique, distinguer les deux méthodes.
3. Produire un tableau JSON conforme à `output`, sans recopier les textes.
   Formater le JSON avec jq pour faciliter sa lecture.
4. Contrôler l'unicité des clés, la correspondance des couples
   `id` / `numero`, la couverture attendue, les valeurs autorisées et
   les cas non résolus. Conserver l'ordre du corpus dans la sortie.
5. Écrire le bilan dans `md/` : versions des entrées et de la consigne
   (blobs ou commits Git), méthode effectivement employée, effectifs,
   contrôles, cas ambigus et limites. Ajouter un lien dans le journal.
6. Conserver le corpus source intact. La fusion des enrichissements sur
   `id` dans `local` fera l'objet d'une étape distincte.

### Enrichissements réalisés

- [Territorialité](md/territorialite.md) — bilan et contrôles du
  classement des 2 498 articles.

- [Type d'article](md/type.md) — classification déterministe des 2 498 articles ;
  préfixes officiels conservés selon le choix de Thierry.

### Enrichissements sémantiques

- Importance et fréquence : deux champs indépendants dans le YAML.
  La fréquence est une hypothèse qualitative issue de l'analyse juridique
  et sémantique du texte, pas une statistique de dossiers de permanence.
  L'importance s'évalue si la situation se présente ; le danger caractérise
  les effets défavorables possibles. La priorité de sélection du deck
  sera définie séparément, après enrichissement et examen des résultats.

- [Importance pédagogique — lot partiel](md/importance.md) : 158/2498 articles, sortie
  intermédiaire `out/importance-partiel.json` ; reste à traiter.

- [Fréquence présumée — lot partiel](md/frequence.md) : 158/2498 articles, sortie
  intermédiaire `out/frequence-partiel.json` ; reste à traiter.

- [Danger — lot partiel](md/danger.md) : 158/2498 articles, sortie
  intermédiaire `out/danger-partiel.json` ; reste à traiter.

- [Résumé — lot partiel](md/resume.md) : 158/2498 articles, sortie
  intermédiaire `out/resume-partiel.json` ; reste à traiter.
