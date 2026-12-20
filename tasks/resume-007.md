# resume-007 — 400 résumés

## Budget

- Estimation ChatGPT : 31 points de quota cinq heures (provisoire).
- Mesure Thierry : à renseigner.
- Quota restant avant / après : à renseigner.
- Heure de réinitialisation avant / après : à renseigner.
- Modèle, durée et crédits débités : à renseigner.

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
