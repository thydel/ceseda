# resume-001 — pilote de 100 résumés

## Budget

- Estimation ChatGPT : 5 % de la limite de cinq heures (hypothèse de
  calibration, confiance très faible ; plage indicative 2 à 10 %).
- Mesure Thierry : 5%
- Quota restant avant / après : 99% / 94% (5-hour limit)
- Heure de réinitialisation avant / après : ... / Resets in 4h 52m
- Modèle, durée et crédits débités : GPT-6, 3 min 34 s, 0 (quota à 94%)

L'estimation n'est pas dérivée d'une mesure fiable : la priorité a épuisé
une fenêtre déjà entamée et consommé environ 200 crédits. Ne pas extrapoler
ce chiffre en pourcentage de quota. Lancer de préférence avec une marge
de quota suffisante et sans recours aux crédits supplémentaires.

## Périmètre

Les 100 premiers articles dans l'ordre de [ceseda-text.json](../out/ceseda-text.json),
de L110-1 à L251-5 inclus. Le suivant est L251-6. Le corpus contient
2 498 articles ; blob 394b6764479dbef9fe9db095e82d73ea4ed82aea.
Volume texte et nota : 79 011 caractères. Longueurs du texte seul :
77 à 4 273 caractères, médiane approximative 477.

Appliquer exclusivement l'entrée resume de
[src/ceseda-prompt.yaml](../src/ceseda-prompt.yaml).
Respecter [AGENTS.md](../AGENTS.md). Ne pas réutiliser les anciens résumés
comme substitut à l'analyse ; préserver out/resume-partiel.json.

## Livrables et contrôle

Créer codex/YYYY-MM-DD-resume-001/ à la date du lancement et noter ici
son chemin. Y conserver resume.json (100 objets), les checkpoints,
scripts et notes utiles. Vérifier les couples id/numero dans l'ordre,
l'unicité, le schéma et les résumés non vides ou null justifiés dans le
rapport. Ne pas produire out/resume.json avant la couverture complète.
Mettre à jour cette fiche, le journal et la case de tasks.md ; arrêter
après le lot, sans git add ni commit.

## Prompt Codex

```text
Read AGENTS.md and execute only task resume-001 in tasks/resume-001.md.
Stop after the 100 validated summaries or a documented actual blocker.
Do not start another task or run git add, commit or push.
```

## Exécution du 20 décembre 2026 — Codex

[Dossier de travail](../codex/2026-12-20-resume-001/) avec sept checkpoints,
script et [résultat](../codex/2026-12-20-resume-001/resume.json).
100 résumés validés sur 100, de L110-1 à L251-5, sans valeur nulle.
Volume vérifié de 79 011 caractères, texte et notes compris.
[Bilan des contrôles et limites](../md/resume.md).

Modèle GPT-6. Du relevé initial à la validation de l’assemblage,
de 17 h 40 min 21 s à 17 h 43 min 55 s (heure de Paris), soit 3 min 34 s.
Quota, réinitialisation et crédits débités non observables par Codex.
Aucun blocage. Arrêt à la borne prévue.
