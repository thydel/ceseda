# resume-002 — 100 résumés

## Budget

- Estimation ChatGPT : 4 points de quota cinq heures (provisoire).
- Mesure Thierry : à renseigner.
- Quota restant 94% / après : à renseigner.
- Heure de réinitialisation Resets in 4h 1m / après : à renseigner.
- Modèle, durée et crédits débités : à renseigner.

Extrapolation du pilote : 5 points pour 79 011 caractères, proportionnelle
au volume texte et nota. Une seule mesure ; recalibrer avant lancement
avec les tâches achevées. Ne pas engager de crédits supplémentaires.

## Périmètre

Articles 101 à 200 inclus dans [ceseda-text.json](../out/ceseda-text.json),
de L251-6 à L343-4. Suivant : L343-5.
Corpus : 2 498 articles, blob 394b6764479dbef9fe9db095e82d73ea4ed82aea.
Volume texte et nota : 67 743 caractères.
Appliquer uniquement resume dans [le YAML](../src/ceseda-prompt.yaml).

## Livrables et contrôle

Respecter [AGENTS.md](../AGENTS.md). Réutiliser ou généraliser les outils
du pilote dans codex/2026-12-20-resume/ ; conserver les résultats et
checkpoints individuels dans codex/YYYY-MM-DD-resume-002/.
Produire resume.json avec 100 objets, vérifier ordre, couples id/numero,
unicité, schéma et résumés selon le YAML. Préserver les lots précédents.
Mettre à jour la fiche, tasks.md et les rapports ; arrêter à 200.
Ne pas produire le JSON global ni exécuter git add, commit ou push.

## Prompt Codex

```text
Read the applicable AGENTS.md files and execute only tasks/resume-002.md
in the CESEDA project. Reuse shared tools. Stop after the 100 validated
summaries or a documented actual blocker. Do not start another task
or run git add, commit or push.
```
