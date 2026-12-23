# CESEDA — Vers un deck Anki pour les permanences

## TL;DR — données disponibles

- **[Deck Anki complet (CSV)](out/ceseda-deck-002.csv)** : 1 136 cartes P2,
  à importer dans Anki (type Basic). Le CSV configure le séparateur virgule,
  le HTML, le deck `ceseda` et la colonne des tags.
  - Recto : numéro et chemin de l'article.
  - Verso : résumé et lien Légifrance cliquable, sans scores.
  - Tags hiérarchiques Livre/Titre et partie législative ou réglementaire.
    Un seul deck permet de créer des sessions d'étude filtrées sans dupliquer
    les cartes : par exemple `tag:Livre-IV::Titre-II`, limite 100, ordre
    aléatoire. [Instructions](tasks/deck-002-csv.md).

- **[Premier deck Anki (CSV)](out/ceseda-deck-001.csv)** : 211 fiches du
  livre IV, titre II, conservées comme première expérimentation. Choisir
  le séparateur **Comma** et les colonnes Front / Back.
  [Instructions](tasks/deck-001-csv.md).

- **[ceseda-text+local-p2.json](out/ceseda-text+local-p2.json)** : corpus complet
  de 2 498 articles et annexes, avec textes, notes, résumés et enrichissements.
  Les trois scores (importance, fréquence, danger) sont renseignés ou
  explicitement indéterminés pour les 1 136 articles de priorité 2 retenus.
- **[ceseda-p2.json](out/ceseda-p2.json)** : version légère de ces 1 136 articles
  évalués, hors dispositions exclusivement ultramarines, sans texte ni HTML
  ni notes brutes. Elle conserve les résumés, les scores motivés, la hiérarchie
  et les liens vers Légifrance. C'est le point de départ pour sélectionner
  les premières fiches Anki.

Projet expérimental d'aide à l'apprentissage du Code de l'entrée et du séjour
des étrangers et du droit d'asile (CESEDA), destiné notamment à une personne
bénévole accompagnant des étrangers en métropole, dans le contexte de la
Cimade. L'objectif initial est un jeu d'environ 100 fiches Anki, sélectionnées
pour leur utilité pratique, plutôt qu'une mémorisation exhaustive du code.

**Le deck P2 complet et le premier deck expérimental sont disponibles en CSV.**
C'est une initiative personnelle, et non une publication officielle de la Cimade.

## Ce qui est déjà produit

| Données | État au 21 décembre 2026 | Résultats |
| --- | --- | --- |
| Corpus LEGI | 2 498 articles et annexes, dans l'ordre du code | [JSON](out/ceseda-text.json) |
| Type | 2 498 classifications déterministes | [JSON](out/type.json) · [bilan](md/type.md) |
| Territorialité | 2 498 qualifications initiales | [JSON](out/territorialite.json) · [bilan](md/territorialite.md) |
| Priorité de traitement | 2 498 articles, dont 1 287 prioritaires | [JSON](out/priorite.json) · [bilan](md/priorite.md) |
| Résumés | 2 498 résumés validés structurellement | [JSON](out/resume.json) · [bilan](md/resume.md) |
| Corpus enrichi | Fusion des quatre enrichissements, corpus préservé | [JSON](out/ceseda-text+local.json) · [provenance](codex/2026-12-21-merge-001/provenance.md) |
| Scores P2 | 1 136 articles évalués sur trois critères | [Corpus complet](out/ceseda-text+local-p2.json) · [projection légère](out/ceseda-p2.json) |

Les premiers essais d'importance, de fréquence présumée, de danger et de
résumé sur 158 articles sont conservés à titre historique dans
[out/](out/). Ils ne sont pas assimilés aux résultats finaux.

## Démarche

1. Reconstituer une base SQLite à partir des archives ouvertes LEGI de la DILA,
   avec [legi.py](https://github.com/Legilibre/legi.py).
2. Extraire le CESEDA par SQL (CTE récursive), reconstruire sa hiérarchie et
   convertir le HTML en texte, sans perdre les originaux ni les notes.
3. Enrichir les articles par calcul déterministe lorsque possible, sinon par
   lecture assistée par LLM. Conserver les prompts, résultats, justifications,
   points de reprise et contrôles.
4. Consolider les enrichissements sur l'identifiant de version LEGIARTI.
   Les résumés et l'évaluation des 1 136 articles de priorité 2 retenus
   (hors dispositions exclusivement ultramarines) sont terminés. Le pilote
   [importance](tasks/eval-importance-001.md) motive le recours aux résumés
   pour la suite ; les autres critères n'ont pas fait l'objet du même test.
5. Le premier deck retient les 211 articles P2 du livre IV, titre II.
   La sélection combinant les scores reste une piste pour les futurs decks.

Le corpus a été comparé au PDF Légifrance du 15 décembre 2026 : les 2 498
numéros et leur ordre concordent. Les différences de textualisation
résiduelles et les limites de ce contrôle sont documentées dans le
[journal de la comparaison](2026-12-19-chatgpt.md).

## Pour explorer ou reprendre le travail

Aucune installation de SQLite ni téléchargement de LEGI n'est nécessaire
pour consulter les fichiers JSON déjà présents dans le dépôt. Par exemple :

```sh
jq '.[] | select(.numero == "L110-1")' out/ceseda-text.json
jq 'group_by(.local.priorite.valeur) | map({priorite: .[0].local.priorite.valeur, n: length})' out/priorite.json
```

- [Reproduction et organisation technique](doc/reproduction.md) : outils,
  commandes, provenance et distinction entre les opérations déjà testées
  et celles à venir.
- [Spécification des enrichissements](src/ceseda-prompt.yaml) : projections,
  schémas de sortie, critères et prompts rejouables ;
  [variante de production P2](src/ceseda-p2-prompt.yaml) sur les résumés.
- [Suivi des tâches](tasks.md) et [plan du premier deck](tasks/deck-p2.md) :
  état des traitements et plan révisé. Le premier deck CSV est disponible.
- [Instructions pour les agents](AGENTS.md) et [artefacts Codex](codex/) :
  déroulement des traitements supervisés et reprise par lots.

## Journal de travail

Les fichiers `chatgpt.md` constituent le journal de bord du projet, alimenté
au fil du travail avec ChatGPT et Codex. Ils retracent les décisions,
les expérimentations, les difficultés, les commandes et les résultats,
avec des liens vers les scripts et rapports correspondants. Ce journal
historique ne se substitue ni au README ni aux instructions de reproduction.

- [chatgpt.md](chatgpt.md) : journal courant ; commencer ici pour connaître
  les dernières décisions et la prochaine étape.
- [2026-12-19-chatgpt.md](2026-12-19-chatgpt.md) : constitution du corpus,
  extraction et comparaison avec le PDF.
- [2026-12-21-chatgpt.md](2026-12-21-chatgpt.md) : réorganisation, premiers
  enrichissements, résumés, fusion et pilote importance.

Quand un journal devient volumineux, il est archivé sous un nom daté et
un nouveau `chatgpt.md` est ouvert, avec des liens vers les précédents.

Les résumés et classements sont des aides pédagogiques expérimentales,
pas des interprétations juridiquement validées. La fréquence est une
estimation qualitative et non une statistique de fréquentation des
permanences. Le texte officiel, sa version applicable et ses exceptions
restent la référence.
