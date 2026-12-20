# resume-003 — 100 résumés

## Budget

- Estimation ChatGPT : 8 points de quota cinq heures (provisoire).
- Mesure Thierry : 10%
- Quota restant avant / après : 87% / 77%
- Heure de réinitialisation avant / après : Resets in 3h 49m / Resets in 3h 43m
- Modèle, durée et crédits débités : GPT-6, 4 min 06 s

Extrapolation du pilote : 5 points pour 79 011 caractères, proportionnelle
au volume texte et nota. Une seule mesure ; recalibrer avant lancement
avec les tâches achevées. Ne pas engager de crédits supplémentaires.

## Périmètre

Articles 201 à 300 inclus dans [ceseda-text.json](../out/ceseda-text.json),
de L343-5 à L421-23. Suivant : L421-24.
Corpus : 2 498 articles, blob 394b6764479dbef9fe9db095e82d73ea4ed82aea.
Volume texte et nota : 122 979 caractères.
Appliquer uniquement resume dans [le YAML](../src/ceseda-prompt.yaml).

## Livrables et contrôle

Respecter [AGENTS.md](../AGENTS.md). Réutiliser ou généraliser les outils
du pilote dans codex/2026-12-20-resume/ ; conserver les résultats et
checkpoints individuels dans codex/YYYY-MM-DD-resume-003/.
Produire resume.json avec 100 objets, vérifier ordre, couples id/numero,
unicité, schéma et résumés selon le YAML. Préserver les lots précédents.
Mettre à jour la fiche, tasks.md et les rapports ; arrêter à 300.
Ne pas produire le JSON global ni exécuter git add, commit ou push.

## Prompt Codex

```text
Read the applicable AGENTS.md files and execute only tasks/resume-003.md
in the CESEDA project. Reuse shared tools. Stop after the 100 validated
summaries or a documented actual blocker. Do not start another task
or run git add, commit or push.
```

## Exécution du 20 décembre 2026 — Codex

[Dossier individuel](../codex/2026-12-20-resume-003/) et
[outil partagé](../codex/2026-12-20-resume/lot.py) réutilisé sans changement.
[Résultat](../codex/2026-12-20-resume-003/resume.json) validé sur 100 articles
en neuf checkpoints, 122 979 caractères en entrée. Aucun blocage.
[Contrôles et limites](../md/resume.md). Arrêt avant L421-24.

GPT-6, de 18 h 52 min 11 s à 18 h 56 min 17 s, heure de Paris, soit 4 min 06 s.
Les deux relevés antérieurs totalisent 12 points pour 146 754 caractères,
soit une estimation proportionnelle de 10,1 points pour ce lot.
Quota final, réinitialisation et crédits débités non observés par Codex.
