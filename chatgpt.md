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
