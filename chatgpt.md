# CESEDA — Journal de travail

## Réorganisation

19 décembre 2026 — Notes de ChatGPT d’après les choix de Thierry.

### Première étape — rangement du dépôt

- `src/` contient `ceseda.sql`, `textualize.py`, `compare-text.py` et l’ancien
  Makefile renommé `fetch-tar.mk`. Le contenu des quatre fichiers est inchangé.
- `data/` est réservé aux données sources à conserver dans Git.
- `out/` contient le [PDF de référence](out/LEGITEXT000006070158.pdf) et
  [son extraction texte](out/LEGITEXT000006070158.txt).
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

### Plan de restructuration à relire

Les étapes suivantes restent à réaliser après vérification du rangement.

1. Écrire un Makefile de tête court. Depuis le projet, `make install` installera
   les seuls fichiers modifiés de `src/` dans `$LEGI_WORK/cmd/`. Vérifier les
   variables nécessaires avant toute copie.
2. Partir d’un espace de travail contenant `legi.sqlite`. Les archives `tar/`
   et le dépôt Legilibre `legi.py` peuvent y rester. La génération du CESEDA
   doit fonctionner avec la base seule, ouverte en lecture seule. Si elle
   manque, arrêter le traitement. Ne jamais la recréer implicitement.
3. Prévoir un `src/ceseda.mk` installé comme exécutable avec le shebang
   `#!/usr/bin/make -f`. Sa cible par défaut produira `out/ceseda-text.json`
   dans l’espace de travail. Créer les répertoires nécessaires à la demande.
4. Prévoir un export sélectif de `$LEGI_WORK/out/` vers `$CESEDA_REPO/out/`,
   sans commit automatique. Échantillon pour préparer les prompts, articles
   complets pour effectuer les qualifications.
5. Versionner `src/ceseda-prompts.yaml` séparément du JSON. Commencer par la
   territorialité. Décrire les entrées, la consigne, les valeurs admises et
   le champ de sortie sous `local`. Garder la version textualisée pour rejouer
   une qualification.

### Commandes minimales prévues après la deuxième étape

Ces commandes seront utilisables quand les deux nouveaux Makefiles existeront.

```sh
cd "$CESEDA_REPO" && make install
cd "$LEGI_WORK" && ./cmd/ceseda.mk
```

Depuis le dossier de travail, `make -f cmd/ceseda.mk texte` sera équivalent.

### Production attendue dans le dossier de travail

1. `extraction` produit `out/ceseda-sql.json` avec SQLite et `cmd/ceseda.sql`.
2. `structure` produit `out/ceseda-sql-structure.json` avec
   `jq 'map(.chemin |= fromjson)'`. Le chemin devient un tableau JSON.
3. `texte` produit `out/ceseda-text.json` avec `cmd/textualize.py`. Chaque
   article conserve ses champs et reçoit `local.texte` et `local.nota_texte`.

La requête actuelle fixe encore le 15 décembre 2026 pour la comparaison au PDF.
Pour la suite, lever cette date fixe. Hypothèse à valider pour le deck :
retenir tout le CESEDA en vigueur à la date du traitement, sans mélanger les
versions historiques et futures. Consigner la date effective et la version de
la base. Contrôler les effectifs et les doublons. Les 2 498 éléments observés
sont un repère pour l’ancienne extraction.

### Opérations indépendantes

Prévoir dans le Makefile de tête le [téléchargement du PDF][pdf] et la production
du TXT avec `pdftotext -nopgbrk -layout`. L’URL ne fixe pas la date du document.
Conserver le PDF de référence pour reproduire la comparaison historique.
Après export du JSON complet, utiliser `src/compare-text.py` dans le projet
et placer les projections dans `tmp/`.

Après installation, télécharger les archives uniquement sur demande.

```sh
cd "$LEGI_WORK" && make -f cmd/fetch-tar.mk fetch
```

Traiter la reconstruction de SQLite séparément. À terme, documenter dans
`HOWTO.md` la séquence testée depuis un clone propre.

[pdf]: https://www.legifrance.gouv.fr/download/file/pdf/LEGITEXT000006070158.pdf/LEGI
