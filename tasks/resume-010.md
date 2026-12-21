# resume-010 — 295 résumés

## Budget

- Estimation ChatGPT : 23 points de quota cinq heures (provisoire).
- Mesure Thierry : 15%
- Quota restant avant / après : 100% / 85%
- Heure de réinitialisation avant / après : Resets in 5h 1m /
- Modèle, durée et crédits débités : GPT-6.2-Sol medium, 6 min 40 s

Extrapolation des cinq lots validés : 45 points pour 515 917 caractères,
soit 8,72 points par 100 000 caractères. Recalibrer avec les mesures
suivantes ; les tableaux et les annexes rendent cette règle incertaine.
Ne pas engager de crédits supplémentaires.

## Périmètre

Articles 2201 à 2495 inclus dans [ceseda-text.json](../out/ceseda-text.json),
de R655-3 à Annexe 9. Suivant : Annexe 10.
Prérequis : [resume-009](resume-009.md) validée.
Corpus : 2 498 articles, blob 394b6764479dbef9fe9db095e82d73ea4ed82aea.
Volume texte et nota : 259 779 caractères.
Appliquer uniquement resume dans [le YAML](../src/ceseda-prompt.yaml).

Les dix premières annexes terminent ce lot ; isoler les tableaux volumineux.

## Livrables et contrôle

Respecter [AGENTS.md](../AGENTS.md). Réutiliser ou généraliser les outils
de codex/2026-12-20-resume/ ; conserver résultats et checkpoints dans
codex/YYYY-MM-DD-resume-010/.
Produire resume.json avec 295 objets, vérifier ordre, couples id/numero,
unicité, schéma et résumés selon le YAML. Préserver les lots précédents.
Mettre à jour la fiche, tasks.md et les rapports ; arrêter à 2495.
Ne pas produire le JSON global ni exécuter git add, commit ou push.

## Prompt Codex

```text
Read the applicable AGENTS.md files and execute only tasks/resume-010.md
in the CESEDA project. Reuse shared tools. Stop after the 295 validated
summaries or a documented actual blocker. Do not start another task
or run git add, commit or push.
```


## Exécution du 21 décembre 2026 — Codex

[Dossier individuel](../codex/2026-12-21-resume-010/) et
[outil partagé](../codex/2026-12-20-resume/lot.py) réutilisé sans changement.
[Résultat](../codex/2026-12-21-resume-010/resume.json) validé sur 295 articles,
22 checkpoints dont dix annexes isolées, 259 779 caractères en entrée.
Aucun blocage. [Contrôles et limites](../md/resume.md).
Arrêt avant Annexe 10.

GPT-6.2-Sol medium, de 15 h 43 min 37 s à 15 h 50 min 17 s, heure de
Paris, soit 6 min 40 s jusqu'au contrôle final. Les mesures précédentes
totalisent 145 points pour 1 910 431 caractères (estimation
proportionnelle de 19,7 points pour ce lot, incertaine).
Quota final, réinitialisation et crédits débités non observés par Codex.
