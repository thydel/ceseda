# Benchmark indépendant — resume-003 (Luna)

- Date : 21 décembre 2026, Europe/Paris.
- Périmètre : indices source `[200:300]` (articles 201 à 300), de L343-5
  à L421-23, dans l’ordre du corpus.
- Effectif : 100 résumés, répartis en 7 checkpoints, puis assemblés dans
  `resume.json`.
- Entrée projetée : `id`, `numero`, `chemin`, `local.texte` et
  `local.nota_texte` uniquement ; 122 979 caractères de texte et notes.
- Sources validées par l’outil partagé : corpus Git blob
  `394b6764479dbef9fe9db095e82d73ea4ed82aea` ; YAML Git blob
  `0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`.
- Configuration de modèle : GPT-6.2-Sol, effort de raisonnement moyen.
- Durée mesurée : 6 min 31 s, du relevé initial à la validation finale
  (15:09:31–15:16:02, heure de Paris).
- Contrôles : l’outil partagé a validé chaque checkpoint, puis l’assemblage
  couvre exactement les 100 entrées dans l’ordre source avec couples
  `id`/`numero` uniques et conformes. Les objets respectent le schéma YAML ;
  les résumés sont des chaînes non vides, en texte brut, terminées par un
  point et de moins de 120 mots (maximum observé : 81). Les dates
  d’application précisées dans les notes ont été reprises dans les résumés.
- Résumés `null` : aucun.

## Indépendance et anomalies observées

Aucun résumé antérieur n’a été lu avant la génération complète. Après celle-ci,
le validateur partagé a seulement mesuré 37 identifiants en commun avec les
158 résultats historiques ; ces résultats n’ont pas servi à la rédaction.

La projection source saute plusieurs numéros d’article, notamment L352-5 et
L352-6, puis L421-10, L421-17 et L421-18. Le texte fourni pour L364-1 se
termine dans son tableau à L352-8 ; L364-2 saute les numéros 18 et 19 dans
sa liste. Ces lacunes ont été conservées telles quelles, sans compléter le
contenu absent.

## Fichiers

- `resume.json` : résultat assemblé des 100 résumés.
- `lot-*.json` : sept checkpoints validés.
- `patch_effective_dates.py` : correctif local qui a intégré les dates
  applicables aux checkpoints et au résultat assemblé.
