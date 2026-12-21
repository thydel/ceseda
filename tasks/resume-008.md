# resume-008 — 400 résumés

## Budget

- Estimation ChatGPT : 30 points de quota cinq heures (provisoire).
- Mesure Thierry : 34%
- Quota restant avant / après : 47% / 13%
- Heure de réinitialisation avant / après : Resets in 4h 1m / Resets in 3h 49m
- Modèle, durée et crédits débités : GPT-6.2-Sol medium, 9 min 26 s

Extrapolation des cinq lots validés : 45 points pour 515 917 caractères,
soit 8,72 points par 100 000 caractères. Recalibrer avec les mesures
suivantes ; les tableaux et les annexes rendent cette règle incertaine.
Ne pas engager de crédits supplémentaires.

## Périmètre

Articles 1401 à 1800 inclus dans [ceseda-text.json](../out/ceseda-text.json),
de R313-18 à R445-4. Suivant : D445-5.
Prérequis : [resume-007](resume-007.md) validée.
Corpus : 2 498 articles, blob 394b6764479dbef9fe9db095e82d73ea4ed82aea.
Volume texte et nota : 343 824 caractères.
Appliquer uniquement resume dans [le YAML](../src/ceseda-prompt.yaml).

## Livrables et contrôle

Respecter [AGENTS.md](../AGENTS.md). Réutiliser ou généraliser les outils
de codex/2026-12-20-resume/ ; conserver résultats et checkpoints dans
codex/YYYY-MM-DD-resume-008/.
Produire resume.json avec 400 objets, vérifier ordre, couples id/numero,
unicité, schéma et résumés selon le YAML. Préserver les lots précédents.
Mettre à jour la fiche, tasks.md et les rapports ; arrêter à 1800.
Ne pas produire le JSON global ni exécuter git add, commit ou push.

## Prompt Codex

```text
Read the applicable AGENTS.md files and execute only tasks/resume-008.md
in the CESEDA project. Reuse shared tools. Stop after the 400 validated
summaries or a documented actual blocker. Do not start another task
or run git add, commit or push.
```

## Exécution du 21 décembre 2026 — Codex

GPT-6.2-Sol medium, de 1 h 42 min 49 s à 1 h 52 min 15 s jusqu'au contrôle
final, soit 9 min 26 s. Recalibrage avec resume-007 mesurée à 22 points :
98 points pour 1 284 825 caractères, soit environ 26,2 points pour ce lot.
Quota final, réinitialisation finale et crédits débités non observables.

[Outil partagé](../codex/2026-12-20-resume/lot.py) réutilisé sans modification.
[30 checkpoints](../codex/2026-12-21-resume-008/) pour 343 824 caractères.
[400 résumés validés](../codex/2026-12-21-resume-008/resume.json).
Le [bilan](../md/resume.md) précise les contrôles et les limites.
Aucun blocage. Arrêt à 1 800 sur 2 498 avant D445-5.
