# Enrichissement — territorialité

19 décembre 2026 — ChatGPT.

Entrée : [ceseda-text.json](../out/ceseda-text.json), blob Git
`394b6764479dbef9fe9db095e82d73ea4ed82aea`.
Consigne : [ceseda-prompt.yaml](../src/ceseda-prompt.yaml), blob Git
`8931a38541a6603a4407ce6d1102c9b0dbcdffce`.

La projection suit le schéma `input` du YAML ; la sortie
[territorialite.json](../out/territorialite.json) suit `output` et `values`.
Elle contient un objet par article, dans le même ordre, sans duplication des
textes. La jointure se fera sur `id`.

Première qualification assistée par ChatGPT : préclassement des titres
relatifs à l'outre-mer (424 articles), recherche de mentions territoriales
dans les chemins, textes et notas, puis examen ciblé des cas particuliers.
Il ne s'agit pas de 2 498 inférences indépendantes par LLM. Les mentions
institutionnelles sans restriction de portée (ministre des outre-mer, etc.)
ne suffisent pas à changer la qualification. Les dispositions qui ont des
effets en métropole malgré un chemin ultramarin ne sont pas exclues d'emblée.
Les renvois et la portée juridique implicite n'ont pas tous été vérifiés :
c'est un classement pédagogique initial, non une validation juridique.

| Valeur | Articles |
| --- | ---: |
| `outre_mer` | 402 |
| `mixte` | 34 |
| `metropole` | 11 |
| `general` | 2042 |
| `a_verifier` | 9 |
| Total | 2498 |

Il reste 2 096 articles si l'on exclut uniquement `outre_mer`. Les neuf
`a_verifier` restent dans le corpus à examiner. Aucun enrichissement n'a été
fusionné dans le JSON source.

Contrôles : 2 498 identifiants uniques, correspondance exacte des couples
`id` / `numero` avec l'entrée, ordre conservé, valeurs autorisées uniquement.
Le fichier a été relu depuis GitHub et comparé à la sortie produite.

Depuis la racine du projet (`$CESEDA_REPO`), pour retrouver les effectifs et les cas à vérifier :

```sh
jq 'group_by(.local.territorialite) | map({territorialite: .[0].local.territorialite, n: length})' out/territorialite.json
jq -r '.[] | select(.local.territorialite == "a_verifier") | .numero' out/territorialite.json
```
