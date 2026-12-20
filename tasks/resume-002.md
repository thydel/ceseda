# resume-002 — 100 résumés

## Budget

- Estimation ChatGPT : 4 points de quota cinq heures (provisoire).
- Mesure Thierry : 7%
- Quota restant avant / après : 94% / 87%
- Heure de réinitialisation Resets in 4h 1m / Resets in 3h 54m
- Modèle, durée et crédits débités : GPT-6, 3 min 20 s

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

## Exécution du 20 décembre 2026 — Codex

[Dossier individuel](../codex/2026-12-20-resume-002/) et
[outil commun](../codex/2026-12-20-resume/lot.py) adapté du pilote.
[Résultat](../codex/2026-12-20-resume-002/resume.json) validé sur les
100 articles prévus, six checkpoints, 67 743 caractères en entrée.
[Contrôles et limites](../md/resume.md). Aucun blocage.

GPT-6, de 18 h 41 min 20 s à 18 h 44 min 40 s, heure de Paris, soit
3 min 20 s du premier relevé à la validation de l’assemblage.
L’extrapolation du pilote donne environ 4,3 points pour ce volume.
Quota final, réinitialisation et crédits débités non observés par Codex.
