# resume-011 — 1 résumé

## Budget

- Estimation ChatGPT : 22 points de quota cinq heures (provisoire).
- Mesure Thierry : à renseigner.
- Quota restant avant / après : à renseigner.
- Heure de réinitialisation avant / après : à renseigner.
- Modèle, durée et crédits débités : à renseigner.

Extrapolation des cinq lots validés : 45 points pour 515 917 caractères,
soit 8,72 points par 100 000 caractères. Recalibrer avec les mesures
suivantes ; les tableaux et les annexes rendent cette règle incertaine.
Ne pas engager de crédits supplémentaires.

## Périmètre

Articles 2496 à 2496 inclus dans [ceseda-text.json](../out/ceseda-text.json),
de Annexe 10 à Annexe 10. Suivant : Annexe 11.
Prérequis : [resume-010](resume-010.md) validée.
Corpus : 2 498 articles, blob 394b6764479dbef9fe9db095e82d73ea4ed82aea.
Volume texte et nota : 252 132 caractères.
Appliquer uniquement resume dans [le YAML](../src/ceseda-prompt.yaml).

Annexe 10 : lire la structure et les différentes parties du tableau par
portions ; noter les limites. Ne pas chercher à reproduire ses 252 132
caractères dans une seule lecture ni à résumer des lignes non examinées.
Produire une seule synthèse de l'annexe, pas un résultat par ligne.

## Livrables et contrôle

Respecter [AGENTS.md](../AGENTS.md). Réutiliser ou généraliser les outils
de codex/2026-12-20-resume/ ; conserver résultats et checkpoints dans
codex/YYYY-MM-DD-resume-011/.
Produire resume.json avec 1 objet, vérifier ordre, couples id/numero,
unicité, schéma et résumés selon le YAML. Préserver les lots précédents.
Mettre à jour la fiche, tasks.md et les rapports ; arrêter à 2496.
Ne pas produire le JSON global ni exécuter git add, commit ou push.

## Prompt Codex

```text
Read the applicable AGENTS.md files and execute only tasks/resume-011.md
in the CESEDA project. Reuse shared tools. Stop after the 1 validated
summary or a documented actual blocker. Do not start another task
or run git add, commit or push.
```
