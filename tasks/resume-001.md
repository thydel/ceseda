# resume-001 — pilote de 100 résumés

## Budget

- Estimation ChatGPT : 5 % de la limite de cinq heures (hypothèse de
  calibration, confiance très faible ; plage indicative 2 à 10 %).
- Mesure Thierry : à renseigner.
- Quota restant avant / après : à renseigner.
- Heure de réinitialisation avant / après : à renseigner.
- Modèle, durée et crédits débités : à renseigner.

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
