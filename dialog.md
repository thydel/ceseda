territorialite
ok, ajoute la liste des champs utilisé par le prompt dans le yml
ajoute aussi un nom de fichier de sortie (out/territorialite.json

# Update `src/ceseda-prompt.yaml`

## One

### ME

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

### You

La proposition me convient : les deux schémas décrivent la structure des
objets, indépendamment des valeurs autorisées. Ils peuvent servir à construire
les projections jq et à contrôler les réponses.

- J'utilise `null` comme feuille du schéma (champ à conserver), et non comme
  valeur imposée à la donnée.
- Je corrige `nota_text` en `nota_texte`, conformément au JSON existant.
- Je conserve `key: id` pour la jointure par version d'article. Le numéro
  reste présent dans la sortie pour la lecture humaine.
- `values.territorialite` désigne ici `local.territorialite` dans le schéma
  de sortie. Si une ambiguïté apparaît, on pourra utiliser un chemin complet.
- Le fichier de sortie contiendra un tableau d'objets conformes à `output`,
  sans recopier les textes. Le prompt renvoie un objet par article.

Ce sont des gabarits de projection, pas des JSON Schema formels.
Le YAML a été modifié dans le commit `e0854dec6016963774bfc0f392ae3b79270faf2d`.
Aucun enrichissement n'a encore été exécuté.

## Two

### ME

- ajoute un dossier `md`
- deplace le contenu section `Enrichissement — territorialité` de `chatgpt.md` dans `md/territorialite.md`
- ajoute un lien sur `md/territorialite.md` dans `chatgpt.md`
- ajoute un champ `result` dans `src/ceseda-prompt.yaml` avec un lien vers `md/territorialite.md`
- ajoute une section décrivant de protocole pour les prochaines entrées de `src/ceseda-prompt.yaml`
- ajoute une entrée pour chacuns des enrichissement dont on a parlé avec seulement `id` et `description` pour le moment
- valide et commente avant action

### You
