# resume-005 — 100 résumés

## Budget

- Estimation ChatGPT : 11 points de quota cinq heures (provisoire).
- Mesure Thierry : 14%
- Quota restant avant / après : 68% / 54%
- Heure de réinitialisation avant / après : Resets in 3h 32m / Resets in 3h 23m
- Modèle, durée et crédits débités : GPT-6, 5 min 16 s

Extrapolation du pilote : 5 points pour 79 011 caractères, proportionnelle
au volume texte et nota. Une seule mesure ; recalibrer avant lancement
avec les tâches achevées. Ne pas engager de crédits supplémentaires.

## Périmètre

Articles 401 à 500 inclus dans [ceseda-text.json](../out/ceseda-text.json),
de L426-19 à L510-1. Suivant : L511-1.
Corpus : 2 498 articles, blob 394b6764479dbef9fe9db095e82d73ea4ed82aea.
Volume texte et nota : 169 431 caractères.
Appliquer uniquement resume dans [le YAML](../src/ceseda-prompt.yaml).

## Livrables et contrôle

Respecter [AGENTS.md](../AGENTS.md). Réutiliser ou généraliser les outils
du pilote dans codex/2026-12-20-resume/ ; conserver les résultats et
checkpoints individuels dans codex/YYYY-MM-DD-resume-005/.
Produire resume.json avec 100 objets, vérifier ordre, couples id/numero,
unicité, schéma et résumés selon le YAML. Préserver les lots précédents.
Mettre à jour la fiche, tasks.md et les rapports ; arrêter à 500.
Ne pas produire le JSON global ni exécuter git add, commit ou push.

## Prompt Codex

```text
Read the applicable AGENTS.md files and execute only tasks/resume-005.md
in the CESEDA project. Reuse shared tools. Stop after the 100 validated
summaries or a documented actual blocker. Do not start another task
or run git add, commit or push.
```

## Exécution du 20 décembre 2026 — Codex

Estimation recalibrée sur les quatre lots précédents, soit 31 points pour
346 486 caractères. Pour 169 431 caractères, prévoir environ 15,2 points.
Modèle GPT-6. Du premier relevé à la validation par le script commun,
de 19 h 09 min 39 s à 19 h 14 min 55 s, soit 5 min 16 s. Quota final,
réinitialisation finale et crédits débités non observés.

[Outil commun](../codex/2026-12-20-resume/lot.py) réutilisé sans modification.
[Onze checkpoints](../codex/2026-12-20-resume-005/) et
[100 résumés validés](../codex/2026-12-20-resume-005/resume.json).
Le [bilan](../md/resume.md) détaille les contrôles et leurs limites.
Aucun blocage. Arrêt à 500 sur 2 498 avant L511-1.
