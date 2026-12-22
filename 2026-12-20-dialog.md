<!-- markdown-toc-generate-toc -->
<!-- https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1036359 -->
<!--
mkdir -p tmp; echo '$table-of-contents$' > tmp/toc.md
< dialog.md pandoc -f gfm -t gfm --toc --toc-depth=6 --template tmp/toc.md --columns=196 | grep -v Table.of.Contents

date -Iminutes
-->

-   [Update `src/ceseda-prompt.yaml`](#update-srcceseda-promptyaml)
    -   [One](#one)
        -   [ME](#me)
        -   [You](#you)
    -   [Two](#two)
        -   [ME](#me-1)
        -   [You](#you-1)
-   [tasks and prompts](#tasks-and-prompts)
    -   [2026-12-20T16:36+01:00](#2026-12-20t16360100)
        -   [ME](#me-2)
        -   [You](#you-2)
    -   [2026-12-20T16:58+01:00](#2026-12-20t16580100)
        -   [ME](#me-3)
        -   [You](#you-3)
-   [tasks and codex artifacts](#tasks-and-codex-artifacts)
    -   [2026-12-20T17:01+01:00](#2026-12-20t17010100)
        -   [ME](#me-4)
        -   [You](#you-4)
    -   [2026-12-20T18:10+01:00](#2026-12-20t18100100)
        -   [ME](#me-5)
        -   [You](#you-5)

-   [Loop on tasks](#loop-on-tasks)
    -   [2026-12-20T18:24+01:00](#2026-12-20t18240100)
        -   [ME](#me-6)
        -   [You](#you-6)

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

Je valide. Je propose les précisions suivantes avant de modifier le dépôt.

- `md/territorialite.md` recevra la section existante, avec ses liens relatifs
  adaptés au déplacement. Le journal gardera un lien vers ce document.
- `result: md/territorialite.md` désignera le bilan de l'enrichissement ;
  `file: out/territorialite.json` restera le résultat exploitable par machine.
  Les deux chemins du YAML seront relatifs à la racine du projet.
- Le protocole commun sera décrit dans une section de `chatgpt.md` :
  définition de la consigne et des schémas, projection de l'entrée, méthode
  d'application, contrôle des clés et des valeurs, production du JSON séparé
  et bilan dans `md/`. Le bilan indiquera les versions des entrées, la
  méthode effectivement utilisée, les effectifs et les limites. La fusion
  dans le corpus sera une étape distincte.

Je propose les entrées suivantes, chacune limitée à `id` et `description`
pour l'instant :

| id | description |
| --- | --- |
| `type` | Nature de l'article : législatif, réglementaire (R, R*, D, D*) ou annexe. |
| `importance` | Priorité d'apprentissage pour les permanences de la Cimade en métropole. |
| `danger` | Risque pour les droits de l'étranger : restrictions, exceptions et dispositions opposables par l'administration. |
| `resume` | Synthèse fidèle des articles, notamment des articles longs. |

L'importance et le danger restent deux axes distincts : un article défavorable
peut être prioritaire à apprendre. Le type pourra être calculé à partir du
numéro sans inférence par LLM. Les thèmes et les renvois entre articles
pourront être ajoutés ultérieurement si nécessaire.

Je n'effectue pour l'instant que cet ajout à `dialog.md`. J'attends ton
accord avant la réorganisation.

# tasks and prompts

## 2026-12-20T16:36+01:00

### ME

look at last two commits, see how to devise a policy to better manage
batches of tasks for codex (la cible devient un enrichissement à la
fois, mais complet). note that the last round hit the 5 hour limit and
consume ~200 Credits. Revise agent.md accordingly. when requested add
prompt (do for this one) in new chatgpt.md section

### You

Les commits 68e169f et 66a6674 confirment la priorité complète après
48 min 03 s sur les deux dernières exécutions et trois compactages.
Thierry signale la limite de cinq heures atteinte et environ 200 crédits.
La politique devient un enrichissement complet par tâche, avec lots
internes, checkpoints, contrôles et reprise par id, sans commit automatique.
Les deux AGENTS.md et chatgpt.md ont été modifiés (dernier commit b70ffa9).
Le prompt de lancement de l'importance figure dans chatgpt.md.
Le prompt utilisateur ci-dessus n'avait pas été reproduit dans le journal.

## 2026-12-20T16:58+01:00

### ME

pas très clair. tu n'as pas inclus mon précédent prompt comme demandé.

je vais être plus précis : un prompt via le web (vs via le fichier
dialog.md) doit générer une nouvelle section dans dialog (nom de
section format "date -Iminutes" si demandé ("=dialog" en fin prompt).

update dialog.md for last two prompt =dialog

### You

Les deux prompts utilisateur sont reproduits ici intégralement, sans
reformulation. Le suffixe =dialog déclenche désormais une nouvelle section
horodatée au format date -Iminutes dans dialog.md, avec le prompt utilisateur
sous ME et la réponse sous You. Sans ce suffixe, aucun ajout systématique.
Le prompt Codex et le prompt utilisateur sont deux objets distincts.

# tasks and codex artifacts

## 2026-12-20T17:01+01:00

### ME

1) nouvelle contrainte organisationelle pour la gestion des ressource
   du plan et un découpage maitrisable en lots

- vu qu'on ext obligé découper les tâches pour codex en morceaux de taille limité
- vu qu'on veut éviter de consommer du crédit
- vu qu'on se sait pas aujourdhui estimer le coût d'une tâche

donc

- creation d'un fichier `tasks.md` et d'un dossier `tasks`
- `tasks.md` contient une liste de `[ ] tâche with id foo [foo](tasks/foo.md)`
- les MD dans tasks contiennent

  - estimation du pourcentage de la "5-hour limit" consomé attendu (by you)
  - rapport pourcentage de la "5-hour limit" consomé constaté (by me)
  - desciption de la task avec tous les pointer utiles

pour

- tenter de developper une intuition de la taille des lots compatible
  avec mon plan

note : toutes propositions d'outils de maitrise (anticipation) de la
       consomation du plan bievenu en annexe

2) nouvelle contrainte de structuration de l'espace de fichier

- vu les artefacts de codex and tmp (scripts python et notes)
- vu la production de fichiers d'états temporaires (.e.g. `priorite-reprise.json`)

donc

- creation d'un dossier `codex` pour tous les fichier de travails de codex
- organisé comme un journal (`codex/$(date +%F)-$task_id` `$task_id` from `tasks.md`)
- destiné à être conservé (commité), `tmp` reste pour les *vrais* fichiers temporaires
- modification du `agents.md` pour spécifier ça

3) la prochaine task à spécifier est le résumé (intrinsèque) plutot que l'importance (comparative)

4) valide et commente avant action

### You

Validé : registre tasks.md, fiches tasks/, journal codex/ daté par tâche.
Thierry confirme des paquets de 100 pour calibrer le quota. Le pilote
resume-001 couvre les 100 premiers articles, de L110-1 à L251-5, avec
une estimation initiale de 5 % (très incertaine). Les mesures constatées
restent à renseigner par Thierry. Les anciennes sorties restent intactes.

## 2026-12-20T18:10+01:00

### ME

complète les directives pour préciser que pour les traitements par
lots codex peut/doit produire si besoin un .e.g `2026-12-20-resume` en
plus des `2026-12-20-resume-[0-9]{3}` destiné à recevoir le code et
les données/infos/rapports commun =dialog

### You

Directives complétées dans AGENTS.md et codex/README.md. Le dossier commun
est daté du début de la série et réutilisé même si les tâches suivantes
sont exécutées à une autre date. Il reçoit le code, les données, les
informations et les rapports communs ; les checkpoints et résultats
individuels restent dans les dossiers des tâches. Aucun déplacement des
artefacts existants ni création anticipée du dossier commun.

# Loop on tasks

## 2026-12-20T18:24+01:00

### ME

1) TOC

- I've added a TOC on this file (useful to catch inconsistencies in growing text flow)
- See if mentionned bug top of file (still here) can be workedaround
- always try to andd missing TOC and keep them uptodate (use tools if available in your working env)

2) new tasks

- generate new set of taks for upto 200, 300, 400, 500
- add a task for 501-1000
- keep adding codex prompt in each task files

### You

Cinq nouvelles fiches créées : resume-002 à resume-005 (100 articles
chacune), puis resume-006 (501 à 1000). Chaque fiche contient le prompt
Codex et une estimation provisoire proportionnelle au volume texte et
nota, calibrée sur les 5 points du pilote. Recalibrer avant lancement.
Les directives acceptent désormais des tailles variables.

TOC de dialog.md actualisée ; règle de maintenance ajoutée à AGENTS.md
racine. Le contournement Pandoc avec un template contenant uniquement
$table-of-contents$ fonctionne sur Pandoc 3.1.11.1 dans mon environnement,
y compris pour les titres répétés et les dates ISO. Le bug Debian cité
n'a pas été reproduit sur sa version d'origine ; conserver le contournement.
Aucun enrichissement exécuté.
