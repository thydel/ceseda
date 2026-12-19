# CESEDA — Journal de travail

## Réorganisation

19 décembre 2026 — Notes de ChatGPT d’après les choix de Thierry.

L’objectif est de limiter les copies manuelles entre le dépôt et `/data/legi`.
Les archives LEGI et la base SQLite restent sur la machine de travail.

### Organisation prévue dans le dépôt

- `src/` regroupe les scripts Python, `ceseda.sql` et les règles Make spécialisées.
  Le Makefile consacré aux archives devient `src/fetch-tar.mk`.
- `data/` accueille les données sources à conserver dans Git, si nécessaire.
- `tmp/` contient les intermédiaires régénérables et reste exclu de Git.
- `out/` accueille les résultats à partager, dont le PDF Légifrance et le TXT
  extrait avec `pdftotext`. Le Makefile de tête décrit ces deux étapes.
- `attic/` conserve provisoirement `gemini.md`, `legi.py` et ses anciens exports
  `ceseda.json` et `ceseda.parquet`.

### Échanges avec la machine de travail

Depuis le dépôt, `make install` copiera les sources modifiées dans
`/data/legi/cmd/`. Après traitement, une cible d’export permettra de ramener
dans `out/` les seuls résultats choisis pour le partage.

Pour préparer les enrichissements, on pourra commencer par exporter un
échantillon de `ceseda-text.json` avec sa structure et quelques articles réels.
Les prompts seront versionnés séparément. Chaque prompt désignera le champ
qu’il renseigne sous `local`.

### Plan de restructuration à relire

Proposition du 19 décembre 2026. Les cibles Make ci-dessous restent à écrire.
On part de `/data/legi/legi.sqlite` en lecture seule. On conserve son chemin et
celui des archives. Aucune cible ordinaire ne doit reconstruire la base, même
si elle manque. Dans ce cas, Make doit s’arrêter et signaler le fichier absent.

#### 1. Ranger le dépôt

- Déplacer `ceseda.sql`, `textualize.py` et `compare-text.py` dans `src/`.
  Renommer le Makefile actuel en `src/fetch-tar.mk` sans changer ses règles.
- Ranger les anciens travaux dans `attic/` comme indiqué plus haut. Vérifier
  le nom de la copie JSON mise en forme par jq avant de la retirer.
- Conserver les journaux datés en l’état. Exclure `tmp/` dans `.gitignore`.
- Placer `LEGITEXT000006070158.pdf` et son TXT dans `out/`. Prévoir une règle
  pour [télécharger le PDF][pdf] et une autre pour produire le TXT avec
  `pdftotext -nopgbrk -layout`. Garder la référence du 15 décembre 2026
  pour la comparaison. L’URL ne précise pas la date de version.

#### 2. Installer depuis le dépôt

Le nouveau Makefile de tête proposera `make install` pour installer uniquement
les fichiers modifiés de `src/` dans `/data/legi/cmd/`. Cette étape ne lance
aucun téléchargement ni traitement du corpus.

#### 3. Rejouer le CESEDA dans /data/legi

Après installation, la séquence proposée est la suivante.

```sh
cd /data/legi
make -f cmd/ceseda.mk texte
```

La cible `texte` enchaînera les étapes nécessaires. Chaque cible pourra aussi
être appelée séparément. Les chemins ci-dessous sont relatifs à `/data/legi/`.

1. `extraction` produit `out/ceseda-sql.json` avec SQLite en lecture seule
   et `cmd/ceseda.sql`. La requête fixe actuellement la date au 15 décembre 2026.
2. `structure` produit `out/ceseda-sql-structure.json` avec
   `jq 'map(.chemin |= fromjson)'`. Le chemin devient un tableau JSON.
3. `texte` produit `out/ceseda-text.json` avec `cmd/textualize.py`. Chaque
   article conserve ses champs sources et reçoit `local.texte` et
   `local.nota_texte`.

Contrôler les effectifs et les numéros en double. Les 2 498 éléments observés
servent de repère pour cette extraction. Pour la comparaison facultative,
proposer de lancer `src/compare-text.py` depuis le dépôt après export du JSON
complet. Le TXT du PDF y est déjà disponible. Garder les projections dans `tmp/`.

#### 4. Rapporter les résultats dans le dépôt

Depuis `/data/legi`, une cible `export` de `cmd/ceseda.mk` copiera les résultats
choisis dans le répertoire `out/` du dépôt, sans commit automatique. Préciser
le chemin du dépôt à l’installation ou à l’export. Un échantillon suffit pour
préparer les prompts. Pour qualifier tout le corpus, le modèle devra avoir
accès au contenu de chaque article à traiter.

#### 5. Préparer les qualifications

Versionner les prompts dans `src/ceseda-prompts.yaml` (nom proposé). Commencer
par la territorialité. Décrire les champs lus, la consigne, les valeurs admises
et le champ écrit sous `local`. Conserver le JSON textualisé pour pouvoir
rejouer une qualification après modification du prompt.

#### Opérations indépendantes et suite

Depuis `/data/legi`, réserver `make -f cmd/fetch-tar.mk fetch` au téléchargement
des archives. La reconstruction de SQLite fera l’objet d’une commande distincte,
hors du premier essai. À terme, documenter dans `HOWTO.md` la séquence testée
depuis un clone propre et proposer une cible globale pour les étapes courantes.

[pdf]: https://www.legifrance.gouv.fr/download/file/pdf/LEGITEXT000006070158.pdf/LEGI
