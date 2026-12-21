# resume-009 — 400 résumés

## Budget

- Estimation ChatGPT : 25 points de quota cinq heures (provisoire).
- Mesure Thierry : 13%
- Quota restant avant / après : 42% / 29%
- Heure de réinitialisation avant / après : Resets in 11m / Resets in 2m
- Modèle, durée et crédits débités : GPT-6.2-Sol medium, 8 min 25 s

Extrapolation des cinq lots validés : 45 points pour 515 917 caractères,
soit 8,72 points par 100 000 caractères. Recalibrer avec les mesures
suivantes ; les tableaux et les annexes rendent cette règle incertaine.
Ne pas engager de crédits supplémentaires.

## Périmètre

Articles 1801 à 2200 inclus dans [ceseda-text.json](../out/ceseda-text.json),
de D445-5 à R655-2. Suivant : R655-3.
Prérequis : [resume-008](resume-008.md) validée.
Corpus : 2 498 articles, blob 394b6764479dbef9fe9db095e82d73ea4ed82aea.
Volume texte et nota : 281 782 caractères.
Appliquer uniquement resume dans [le YAML](../src/ceseda-prompt.yaml).

## Livrables et contrôle

Respecter [AGENTS.md](../AGENTS.md). Réutiliser ou généraliser les outils
de codex/2026-12-20-resume/ ; conserver résultats et checkpoints dans
codex/YYYY-MM-DD-resume-009/.
Produire resume.json avec 400 objets, vérifier ordre, couples id/numero,
unicité, schéma et résumés selon le YAML. Préserver les lots précédents.
Mettre à jour la fiche, tasks.md et les rapports ; arrêter à 2200.
Ne pas produire le JSON global ni exécuter git add, commit ou push.

## Prompt Codex

```text
Read the applicable AGENTS.md files and execute only tasks/resume-009.md
in the CESEDA project. Reuse shared tools. Stop after the 400 validated
summaries or a documented actual blocker. Do not start another task
or run git add, commit or push.
```


## Exécution du 21 décembre 2026 — Codex

[Dossier individuel](../codex/2026-12-21-resume-009/) et
[outil partagé](../codex/2026-12-20-resume/lot.py) réutilisé sans changement.
[Résultat](../codex/2026-12-21-resume-009/resume.json) validé sur 400 articles,
19 checkpoints, 281 782 caractères en entrée. Aucun blocage.
[Contrôles et limites](../md/resume.md). Arrêt avant R655-3.

GPT-6.2-Sol medium, de 15 h 31 min 12 s à 15 h 39 min 37 s, heure de
Paris, soit 8 min 25 s jusqu'au contrôle final. Les mesures précédentes
totalisent 132 points pour 1 628 649 caractères (estimation
proportionnelle de 22,8 points pour ce lot, incertaine).
Quota final, réinitialisation et crédits débités non observés par Codex.
