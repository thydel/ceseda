# Priorité de traitement — reprise du 20 décembre 2026

Codex a lu les textes, notes et chemins des 750 premiers articles et rédigé
chaque appréciation avant assemblage et formatage avec jq. Le lot suit
l’ordre du corpus sans sélection thématique ni consultation des anciennes
notes pour classer les articles.

- Corpus `out/ceseda-text.json`, blob `394b6764479dbef9fe9db095e82d73ea4ed82aea`.
- Consigne `src/ceseda-prompt.yaml`, blob `0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155`.
- [Point de reprise](../out/priorite-reprise.json) de L110-1 à L613-8 inclus.
  Sur 750 articles, 55 valent 0, 207 valent 1 et 488 valent 2.

La compétence de la CNDA pour les recours visés en L131-2 oriente dès
l’accueil (2). Demander une formation collégiale en L131-7 se discute
une fois la voie de recours connue (1). La nomination de ses membres
en L131-6 relève du contrôle spécialisé (0).

Contrôles du lot par relecture JSON des couples, de l’ordre, des clés,
des entiers autorisés et des justifications non vides. Aucune validation
juridique indépendante. Les adaptations du relevé des empreintes
à Wallis et Futuna (L154-2) précisent une formalité comme L142-1 (1).

Les 1748 articles sans résultat commencent par L613-9,
`LEGIARTI000049044515`. Depuis le projet, retrouver leurs identifiants
exacts dans l’ordre source avec la commande de Codex suivante.

```sh
jq -r --slurpfile fait out/priorite-reprise.json '
  INDEX($fait[0][]; .id) as $vus
  | .[] | select($vus[.id] == null) | .id
' out/ceseda-text.json
```

Vérifier les deux blobs avant reprise. Réserver `out/priorite.json` et la
comparaison avec les 158 articles à la couverture complète. Les quatre
autres enrichissements interprétatifs restent à reprendre ensuite.
