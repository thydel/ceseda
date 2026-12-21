# resume-012 — 2 résumés

## Budget

- Estimation ChatGPT : 1 points de quota cinq heures (provisoire).
- Mesure Thierry : à renseigner.
- Quota restant avant / après : 78% / 75%
- Heure de réinitialisation avant / après : Resets in 4h 31m / Resets in 4h 28m
- Modèle, durée et crédits débités : GPT-6.2-Sol medium, 19 s

Extrapolation des cinq lots validés : 45 points pour 515 917 caractères,
soit 8,72 points par 100 000 caractères. Recalibrer avec les mesures
suivantes ; les tableaux et les annexes rendent cette règle incertaine.
Ne pas engager de crédits supplémentaires.

## Périmètre

Articles 2497 à 2498 inclus dans [ceseda-text.json](../out/ceseda-text.json),
de Annexe 11 à Annexe 12. Fin du corpus.
Prérequis : [resume-011](resume-011.md) validée.
Corpus : 2 498 articles, blob 394b6764479dbef9fe9db095e82d73ea4ed82aea.
Volume texte et nota : 15 017 caractères.
Appliquer uniquement resume dans [le YAML](../src/ceseda-prompt.yaml).

## Livrables et contrôle

Respecter [AGENTS.md](../AGENTS.md). Réutiliser ou généraliser les outils
de codex/2026-12-20-resume/ ; conserver résultats et checkpoints dans
codex/YYYY-MM-DD-resume-012/.
Produire resume.json avec 2 objets, vérifier ordre, couples id/numero,
unicité, schéma et résumés selon le YAML. Préserver les lots précédents.
Mettre à jour la fiche, tasks.md et les rapports ; arrêter à 2498.
Ne pas produire le JSON global ni exécuter git add, commit ou push.

## Prompt Codex

```text
Read the applicable AGENTS.md files and execute only tasks/resume-012.md
in the CESEDA project. Reuse shared tools. Stop after the 2 validated
summaries or a documented actual blocker. Do not start another task
or run git add, commit or push.
```


## Exécution du 21 décembre 2026 — Codex

[Dossier individuel](../codex/2026-12-21-resume-012/) et
[outil partagé](../codex/2026-12-20-resume/lot.py) réutilisé sans changement.
[Résultat](../codex/2026-12-21-resume-012/resume.json) validé : deux
résumés, deux checkpoints, 15 017 caractères en entrée. Aucun blocage.
[Contrôles et limites](../md/resume.md). Fin du corpus, arrêt à 2498.

GPT-6.2-Sol medium, de 16 h 15 min 20 s à 16 h 15 min 39 s, heure
de Paris, soit 19 s jusqu'au contrôle final. Les mesures précédentes
totalisent 167 points pour 2 422 342 caractères (estimation
proportionnelle de 1,0 point pour ce lot, incertaine).
Quota final, réinitialisation et crédits débités non observés par Codex.
