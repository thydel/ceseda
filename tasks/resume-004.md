# resume-004 — 100 résumés

## Budget

- Estimation ChatGPT : 5 points de quota cinq heures (provisoire).
- Mesure Thierry : 9%
- Quota restant avant / après : 77% / 68%
- Heure de réinitialisation avant / après : Resets in 3h 40m / Resets in 3h 34m
- Modèle, durée et crédits débités : GPT-6, 3 min 36 s

Extrapolation du pilote : 5 points pour 79 011 caractères, proportionnelle
au volume texte et nota. Une seule mesure ; recalibrer avant lancement
avec les tâches achevées. Ne pas engager de crédits supplémentaires.

## Périmètre

Articles 301 à 400 inclus dans [ceseda-text.json](../out/ceseda-text.json),
de L421-24 à L426-18. Suivant : L426-19.
Corpus : 2 498 articles, blob 394b6764479dbef9fe9db095e82d73ea4ed82aea.
Volume texte et nota : 76 753 caractères.
Appliquer uniquement resume dans [le YAML](../src/ceseda-prompt.yaml).

## Livrables et contrôle

Respecter [AGENTS.md](../AGENTS.md). Réutiliser ou généraliser les outils
du pilote dans codex/2026-12-20-resume/ ; conserver les résultats et
checkpoints individuels dans codex/YYYY-MM-DD-resume-004/.
Produire resume.json avec 100 objets, vérifier ordre, couples id/numero,
unicité, schéma et résumés selon le YAML. Préserver les lots précédents.
Mettre à jour la fiche, tasks.md et les rapports ; arrêter à 400.
Ne pas produire le JSON global ni exécuter git add, commit ou push.

## Prompt Codex

```text
Read the applicable AGENTS.md files and execute only tasks/resume-004.md
in the CESEDA project. Reuse shared tools. Stop after the 100 validated
summaries or a documented actual blocker. Do not start another task
or run git add, commit or push.
```

## Exécution du 20 décembre 2026 — Codex

[Dossier individuel](../codex/2026-12-20-resume-004/) et
[outil partagé](../codex/2026-12-20-resume/lot.py) réutilisé sans modification.
[Résultat](../codex/2026-12-20-resume-004/resume.json) validé sur 100 articles
en sept checkpoints, 76 753 caractères en entrée. Aucun blocage.
[Contrôles et limites](../md/resume.md). Arrêt avant L426-19.

GPT-6, de 19 h 01 min 16 s à 19 h 04 min 52 s, heure de Paris, soit 3 min 36 s.
Les trois mesures précédentes totalisent 22 points pour 269 733 caractères,
soit une estimation proportionnelle de 6,3 points pour ce lot.
Quota final, réinitialisation et crédits débités non observés par Codex.
