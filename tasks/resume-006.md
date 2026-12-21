# resume-006 — 500 résumés

## Budget

- Estimation ChatGPT : 36 points de quota cinq heures (fourchette indicative 30–50).
- Mesure Thierry : 31%
- Quota restant avant / après : 100% / 69%
- Heure de réinitialisation avant / après : Resets in 5h 1m / Resets in 4h 27m
- Modèle, durée et crédits débités : GPT-6-Astra default, 11 min 28 s

Recalibrage sur les cinq premiers lots : 45 points pour 515 917 caractères,
soit 8,72 points par 100 000 caractères. Les 411 727 caractères de ce lot
représentent environ 36 points ; la fourchette 30–50 est indicative,
non statistique. Durée indicative : 16 à 20 minutes. Vérifier le quota
avant lancement. Ne pas engager de crédits supplémentaires.

## Périmètre

Articles 501 à 1000 inclus dans [ceseda-text.json](../out/ceseda-text.json),
de L511-1 à L765-3. Suivant : L766-1.
Corpus : 2 498 articles, blob 394b6764479dbef9fe9db095e82d73ea4ed82aea.
Volume texte et nota : 411 727 caractères.
Appliquer uniquement resume dans [le YAML](../src/ceseda-prompt.yaml).

## Livrables et contrôle

Respecter [AGENTS.md](../AGENTS.md). Réutiliser ou généraliser les outils
du pilote dans codex/2026-12-20-resume/ ; conserver les résultats et
checkpoints individuels dans codex/YYYY-MM-DD-resume-006/.
Produire resume.json avec 500 objets, vérifier ordre, couples id/numero,
unicité, schéma et résumés selon le YAML. Préserver les lots précédents.
Mettre à jour la fiche, tasks.md et les rapports ; arrêter à 1000.
Ne pas produire le JSON global ni exécuter git add, commit ou push.

## Prompt Codex

```text
Read the applicable AGENTS.md files and execute only tasks/resume-006.md
in the CESEDA project. Reuse shared tools. Stop after the 500 validated
summaries or a documented actual blocker. Do not start another task
or run git add, commit or push.
```

## Exécution du 21 décembre 2026 — Codex

GPT-6, de 0 h 42 min 27 s à 0 h 53 min 55 s jusqu’au contrôle de couverture,
soit 11 min 28 s. Quota, réinitialisation et crédits non observables.
Les 36 points restent une estimation. Aucun achat de crédits.

[Outil partagé](../codex/2026-12-20-resume/lot.py) réutilisé sans modification.
[28 checkpoints](../codex/2026-12-21-resume-006/) pour 411 727 caractères.
[500 résumés validés](../codex/2026-12-21-resume-006/resume.json).
Le [bilan](../md/resume.md) précise les contrôles et les limites.
Aucun blocage. Arrêt à 1 000 sur 2 498 avant L766-1.
