# resume-007 — 400 résumés

## Budget

- Estimation ChatGPT : 31 points de quota cinq heures (provisoire).
- Mesure Thierry : à renseigner.
- Quota restant avant / après : 69% / 47%
- Heure de réinitialisation avant / après : ... / Resets in 4h 9m
- Modèle, durée et crédits débités : GPT=6.2-Sol medium, 9 min 15 s

Extrapolation des cinq lots validés : 45 points pour 515 917 caractères,
soit 8,72 points par 100 000 caractères. Recalibrer avec les mesures
suivantes ; les tableaux et les annexes rendent cette règle incertaine.
Ne pas engager de crédits supplémentaires.

## Périmètre

Articles 1001 à 1400 inclus dans [ceseda-text.json](../out/ceseda-text.json),
de L766-1 à R313-17. Suivant : R313-18.
Prérequis : [resume-006](resume-006.md) validée.
Corpus : 2 498 articles, blob 394b6764479dbef9fe9db095e82d73ea4ed82aea.
Volume texte et nota : 357 181 caractères.
Appliquer uniquement resume dans [le YAML](../src/ceseda-prompt.yaml).

## Livrables et contrôle

Respecter [AGENTS.md](../AGENTS.md). Réutiliser ou généraliser les outils
de codex/2026-12-20-resume/ ; conserver résultats et checkpoints dans
codex/YYYY-MM-DD-resume-007/.
Produire resume.json avec 400 objets, vérifier ordre, couples id/numero,
unicité, schéma et résumés selon le YAML. Préserver les lots précédents.
Mettre à jour la fiche, tasks.md et les rapports ; arrêter à 1400.
Ne pas produire le JSON global ni exécuter git add, commit ou push.

## Prompt Codex

```text
Read the applicable AGENTS.md files and execute only tasks/resume-007.md
in the CESEDA project. Reuse shared tools. Stop after the 400 validated
summaries or a documented actual blocker. Do not start another task
or run git add, commit or push.
```

## Exécution du 21 décembre 2026 — Codex

GPT-6, de 1 h 22 min 44 s à 1 h 31 min 59 s jusqu'au contrôle final,
soit 9 min 15 s. Recalibrage avec resume-006 mesurée par Thierry à
31 points : 76 points pour 927 644 caractères, soit environ 29,3 points
pour ce lot. Quota, réinitialisation et crédits non observables.

[Outil partagé](../codex/2026-12-20-resume/lot.py) réutilisé sans modification.
[23 checkpoints](../codex/2026-12-21-resume-007/) pour 357 181 caractères.
[400 résumés validés](../codex/2026-12-21-resume-007/resume.json).
Le [bilan](../md/resume.md) précise les contrôles et les limites.
Aucun blocage. Arrêt à 1 400 sur 2 498 avant R313-18.
