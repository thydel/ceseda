# Tâches CESEDA

Recalibrer les estimations avant chaque lancement. Ne lancer que la tâche
explicitement demandée. Les tâches futures restent à valider et les tailles
peuvent être ajustées avant leur lancement.

Responsable : (chatgpt), (codex) ou (user). Les indications techniques
(Make, sans LLM, etc.) sont complémentaires. Une préparation et une
production distinctes peuvent avoir leurs propres tâches.

## Méta-tâches

- [x] Conventions de dialogue, tâches et TOC — [meta-conventions-001](tasks/meta-conventions-001.md) (chatgpt).

- [x] Modularisation des instructions — [meta-agents-001](tasks/meta-agents-001.md) (chatgpt).

## Résumés du corpus complet

- [x] Résumé, articles 1 à 100 — [resume-001](tasks/resume-001.md) (codex)

- [x] Résumé, articles 101 à 200 — [resume-002](tasks/resume-002.md) (codex)
- [x] Résumé, articles 201 à 300 — [resume-003](tasks/resume-003.md) (codex)
- [x] Résumé, articles 301 à 400 — [resume-004](tasks/resume-004.md) (codex)
- [x] Résumé, articles 401 à 500 — [resume-005](tasks/resume-005.md) (codex)
- [x] Résumé, articles 501 à 1000 — [resume-006](tasks/resume-006.md) (codex)
- [x] Résumé, articles 1001 à 1400 — [resume-007](tasks/resume-007.md) (codex)
- [x] Résumé, articles 1401 à 1800 — [resume-008](tasks/resume-008.md) (codex)
- [x] Résumé, articles 1801 à 2200 — [resume-009](tasks/resume-009.md) (codex)
- [x] Résumé, articles 2201 à 2495 — [resume-010](tasks/resume-010.md) (codex)
- [x] Résumé, articles 2496 à 2496 — [resume-011](tasks/resume-011.md) (codex)
- [x] Résumé, articles 2497 à 2498 — [resume-012](tasks/resume-012.md) (codex)

## Assemblage et premier deck

- [x] Consolidation des résumés et fusion — [merge-001](tasks/merge-001.md) (codex)
- [x] Comparaison texte intégral / résumé : importance — [eval-importance-001](tasks/eval-importance-001.md) (codex)
Pilotes différés (non exécutés, non validés) :
[eval-frequence-001](tasks/eval-frequence-001.md) (codex) et
[eval-danger-001](tasks/eval-danger-001.md) (codex).

## Production du premier deck — P2 hors outre_mer

- [x] Trois critères, rangs filtrés 1 à 100 — [scores-p2-001](tasks/scores-p2-001.md) (codex)

- [x] Trois critères, rangs filtrés 101 à 300 — [scores-p2-002](tasks/scores-p2-002.md) (codex)
- [x] Trois critères, rangs filtrés 301 à 500 — [scores-p2-003](tasks/scores-p2-003.md) (codex)
- [x] Trois critères, rangs filtrés 501 à 700 — [scores-p2-004](tasks/scores-p2-004.md) (codex)
- [x] Trois critères, rangs filtrés 701 à 900 — [scores-p2-005](tasks/scores-p2-005.md) (codex)
- [x] Trois critères, rangs filtrés 901 à 1100 — [scores-p2-006](tasks/scores-p2-006.md) (codex)
- [x] Trois critères, rangs filtrés 1101 à 1136 — [scores-p2-007](tasks/scores-p2-007.md) (codex)

Une passe par article pour importance, frequence et danger. Voir [le plan révisé](tasks/deck-p2.md).
- [x] Fusion des scores et statistiques — [merge-p2-001](tasks/merge-p2-001.md) (user) — Make, sans LLM.
- [x] Préparation des cibles et filtres du premier deck — [deck-001-prepare](tasks/deck-001-prepare.md) (chatgpt).
- [x] Correction du filtre Livre IV / Titre II — [deck-001-fix-001](tasks/deck-001-fix-001.md) (chatgpt).
- [x] Extraction et JSON du premier deck — [deck-001](tasks/deck-001.md) (user) — Make, sans LLM.
- [x] Préparation de l'export CSV Anki — [deck-001-csv-prepare](tasks/deck-001-csv-prepare.md) (chatgpt).
- [x] Génération CSV et premier import Anki — [deck-001-csv](tasks/deck-001-csv.md) (user).
Ne pas lancer les autres priorités ni les P2 exclusivement ultramarins.

## Deuxième deck — P2 complet

- [x] Préparation de l'export HTML et tags — [deck-002-csv-prepare](tasks/deck-002-csv-prepare.md) (chatgpt).
- [x] Génération CSV et import Anki — [deck-002-csv](tasks/deck-002-csv.md) (user).

## Mesure du quota

Relever le pourcentage restant de la fenêtre de cinq heures avant et après
chaque tâche, ainsi que l'heure de réinitialisation. Si la fenêtre change
pendant la tâche, signaler la mesure comme non comparable. Noter le modèle,
la durée, les crédits éventuellement débités et le volume de texte.
Comparer les points de pourcentage consommés par 100 articles et par
100 000 caractères. Ne pas confondre temps de travail et quota consommé.
