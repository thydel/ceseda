# Reproduction technique

Ce document décrit l'état du projet au 20 décembre 2026. Toutes les
commandes concernant le dépôt sont à exécuter depuis sa racine CESEDA,
qu'il soit encore un sous-dossier ou devenu un dépôt autonome.

## Sommaire

- [Exploiter le corpus fourni](#exploiter-le-corpus-fourni)
- [Reconstruire le corpus depuis LEGI](#reconstruire-le-corpus-depuis-legi)
- [Enrichissements et fusion](#enrichissements-et-fusion)
- [Contrôler les liens Markdown](#contrôler-les-liens-markdown)
- [Organisation des fichiers](#organisation-des-fichiers)

## Exploiter le corpus fourni

Le [corpus JSON](../out/ceseda-text.json) est déjà disponible. Il comporte
2 498 entrées, avec les champs suivants :

- `id` : identifiant LEGIARTI de la version, clé des jointures.
- `numero`, `ordre`, `chemin` : numéro, ordre et hiérarchie du code.
- `etat`, `date_debut`, `date_fin` : état et période de validité.
- `html`, `nota` : corps et note sources.
- `local.texte`, `local.nota_texte` : textualisation des deux champs HTML.

Les autres enrichissements sont encore des fichiers séparés, chacun
contenant `id`, `numero` et le champ ajouté dans `local`. Ne pas confondre
une valeur nulle (évaluation indéterminée) avec un champ absent (non évalué).

```sh
jq length out/ceseda-text.json
jq 'group_by(.etat) | map({etat: .[0].etat, n: length})' out/ceseda-text.json
git hash-object out/ceseda-text.json src/ceseda-prompt.yaml
```

Le corpus employé pour les enrichissements correspond au blob Git
`394b6764479dbef9fe9db095e82d73ea4ed82aea`. Le repère des archives importées
est documenté dans le [journal initial](../2026-12-19-chatgpt.md).
Il s'agit d'un instantané de travail, pas d'une source juridique en ligne.

Le [PDF de référence](../data/LEGITEXT000006070158.pdf) et
[son texte](../out/LEGITEXT000006070158.txt) permettent de contrôler
le corpus. Pour reproduire la comparaison à partir des fichiers présents :

```sh
make txt
mkdir -p tmp
python3 src/compare-text.py out/ceseda-text.json > tmp/ceseda-compare-json.txt
python3 src/compare-text.py out/ceseda-text.json out/LEGITEXT000006070158.txt > tmp/ceseda-compare-pdf.txt
diff -w tmp/ceseda-compare-{json,pdf}.txt
```

Les notes sont exclues de la comparaison des corps, mais conservées
dans le corpus. Le PDF sert de contrôle, pas de source de l'extraction.

## Reconstruire le corpus depuis LEGI

Deux espaces indépendants : le code et les petits produits versionnés
dans le dépôt, les archives et la base SQLite dans un espace de travail
local (plusieurs gigaoctets).

```sh
export CESEDA_REPO="$PWD"
export LEGI_WORK=/data/legi
mkdir -p "$LEGI_WORK"
make install
```

Outils : Bash, GNU Make et coreutils, jq, SQLite 3, Python 3 ; pour
le téléchargement wget, et pour le PDF pdftotext (poppler-utils).

Si la base SQLite n'existe pas, installer et utiliser
[legi.py](https://github.com/Legilibre/legi.py), conformément aux commandes
du [journal](../2026-12-21-chatgpt.md#installation-de-legilibre-et-premier-import--reconstitution-a-posteriori).
La version employée est le commit
`3f29cf3640a6f837fdd83f7ab6d5661aac1d470d`.

Le stock complet et les mises à jour successives proviennent de
[la DILA](https://echanges.dila.gouv.fr/OPENDATA/LEGI/). Le Makefile
de téléchargement fonctionne sans décompresser les archives :

```sh
cd "$LEGI_WORK" && make -f cmd/fetch-tar.mk fetch
```

Cette commande récupère les archives disponibles, pas un stock figé à la
date de référence. L'import initial et les mises à jour coûtent du temps
et de l'espace disque. Les opérations suivantes supposent que legi.py,
son environnement Python et les archives nécessaires sont en place.

```sh
cd "$LEGI_WORK/legi.py" && .venv/bin/python -u -m legi.tar2sqlite ../legi.sqlite ../tar
sqlite3 -readonly ../legi.sqlite "SELECT value FROM db_meta WHERE key='last_update'"
```

Une fois la base disponible, l'extraction est indépendante de legi.py :

```sh
cd "$LEGI_WORK" && ./cmd/legi.mk controle
```

Le [SQL](../src/ceseda.sql) suit les liens du sommaire de
LEGITEXT000006070158 et sélectionne les versions valides au jour local
de l'exécution. [legi.mk](../src/legi.mk) enchaîne extraction,
structuration et [textualisation](../src/textualize.py) dans out/.

Le résultat est `$LEGI_WORK/out/ceseda-text.json`. Après contrôle,
`./cmd/legi.mk export` depuis LEGI_WORK ou `make json` depuis CESEDA_REPO
le rapatrie dans le dépôt. **Ne pas remplacer le corpus versionné en cours
d'enrichissement sans prévoir la migration des résultats.** Les identifiants
de version et les textes peuvent changer à la prochaine extraction.

La reconstruction de la base et la comparaison ont été expérimentées ;
une reconstruction intégrale automatisée depuis un clone vide n'a pas
encore été validée. Les archives actuelles ne garantissent pas la
reproduction bit pour bit de l'instantané fourni.

## Enrichissements et fusion

Le [YAML](../src/ceseda-prompt.yaml) spécifie champ par champ la projection,
le domaine de valeurs, le prompt et le format de sortie. Le type est
déterministe ; la territorialité associe préclassement et examen ciblé ;
la priorité a fait l'objet d'une évaluation assistée par LLM de chaque
article, avec une justification. Les autres critères sont sémantiques.

Le traitement LLM n'est pas un programme autonome ni un appel API
automatique. Il est actuellement exécuté par Codex, par tâches supervisées.
Les prompts et les lots permettent de retracer la démarche, pas de
garantir la reproduction à l'identique d'une inférence sémantique.

Voir [AGENTS.md](../AGENTS.md), le [registre des tâches](../tasks.md),
les fiches de tasks/ et le [journal des artefacts](../codex/README.md).
Chaque lot est contrôlé et conservé avec ses résultats et checkpoints.

Le script de fusion et ses tests sont disponibles :

```sh
python3 src/test-merge-local.py
```

La [tâche merge-001](../tasks/merge-001.md) est préparée mais ne pourra
être exécutée qu'après la validation de tous les résumés et la création
du manifeste des lots. Les futures cibles Make sont :

```sh
make -f src/enrich.mk resume
make -f src/enrich.mk local
make -f src/enrich.mk p2
```

Elles produiront successivement `out/resume.json`,
`out/ceseda-text+local.json` et `tmp/ceseda-p2-resume.json`.
La fusion préserve les champs d'origine ; les résultats incomplets ou
incohérents sont refusés. Elle n'accède pas à la base LEGI.

Le [plan P2](../tasks/deck-p2.md) prévoit ensuite la comparaison de
l'évaluation sur texte intégral et sur résumé, puis l'évaluation des
critères restants sur les articles prioritaires. La fabrication du deck
Anki est une étape ultérieure.

## Contrôler les liens Markdown

Depuis la racine CESEDA, avec Python 3, Git et Pandoc :

```sh
make check-links
```

[Le script](../src/check-links.py) utilise le parseur GFM de Pandoc pour
contrôler les destinations locales (liens et images, liens de référence,
ancres de titres Markdown y compris les titres répétés). Il examine les
Markdown suivis par Git et les nouveaux fichiers non ignorés. Les blocs
de code ne sont pas interprétés comme des liens. Un résultat non nul indique
une erreur ; les seules sorties détaillées sont les liens invalides.

Le contrôle ne nécessite ni réseau ni LLM : aucun quota de tokens si la
commande est lancée directement dans le shell. Les URL externes, les ancres
dans des fichiers non Markdown et les définitions de référence non utilisées
ne sont pas vérifiées. Les identifiants de titres sont ceux du lecteur GFM
de Pandoc ; ils peuvent diverger de GitHub dans des cas particuliers.

## Organisation des fichiers

| Chemin | Rôle |
| --- | --- |
| [src/](../src/) | SQL, scripts, Makefiles spécialisés, prompts |
| [data/](../data/) | PDF de référence et provenance |
| [out/](../out/) | Corpus et résultats JSON, dont essais historiques |
| [md/](../md/) | Bilans et contrôles de chaque enrichissement |
| [tasks/](../tasks/) | Fiches des tâches et prompts de lancement |
| [codex/](../codex/) | Outils auxiliaires, lots validés, checkpoints |
| tmp/ | Fichiers jetables, ignorés par Git |
| [attic/](../attic/) | Expérimentations antérieures, hors chaîne active |

Les [journaux](../chatgpt.md) retracent les décisions ; leurs anciennes
commandes et chemins reflètent parfois des états antérieurs à la
réorganisation. Les commandes ci-dessus tiennent compte de la disposition
actuelle. Le code du projet a été produit avec l'assistance de ChatGPT
et Codex sous la supervision de Thierry.
