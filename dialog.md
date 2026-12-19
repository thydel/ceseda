territorialite
ok, ajoute la liste des champs utilisé par le prompt dans le yml
ajoute aussi un nom de fichier de sortie (out/territorialite.json

# Update `src/ceseda-prompt.yaml`

## ME

- les champs `input` et `output` doivent etre des *schema*
- les valeurs des nouveauté sont dans `values`
- le champ file est le fichier `josn` de sortie

```yaml
input: { id:, numero:, chemin:, local: { texte:, nota_text: }}
output: { id, numero, local: { territorialite: }}
values: { territorialite: [outre_mer, mixte, metropole, general, a_verifier] }
file: out/territorialite.json
```
- comment on proposal

## You
