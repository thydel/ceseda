# meta-conventions-001 — Conventions de dialogue et de tâches

**TL;DR :** Formaliser les conventions approuvées par Thierry le
22 décembre 2026. La réponse sous You dans le dialogue n'est pas une
tâche, et son écriture et sa publication ne nécessitent pas d'approbation.

- Responsable : chatgpt.
- Source : [dialogue courant](../dialog.md), section Conventions,
  et précision apportée dans le chat web.
- Sorties : [AGENTS.md](../AGENTS.md), [registre](../tasks.md),
  distinction préparation/production du premier deck et journal courant.
- Contrôles : propriétaires des tâches historiques identifiés, état
  d'achèvement préservé, exception de dialogue explicite, TOC actualisée,
  liens locaux contrôlés.
- Périmètre : aucun enrichissement, aucune régénération des JSON, aucune
  cible Make artificielle pour cette tâche documentaire.

Mise en œuvre approuvée. Le registre conserve les tâches historiques
existantes ; leur découpage n'est pas reconstitué rétroactivement, sauf
pour le premier deck dont la préparation et l'exécution sont distinctes.

Contrôle effectué avec make check-links sur les Markdown du dépôt :
60 fichiers, 764 liens locaux, aucune erreur.
