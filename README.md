# CESEDA — Vers un deck Anki pour les permanences

Projet expérimental d'aide à l'apprentissage du Code de l'entrée et du séjour
des étrangers et du droit d'asile (CESEDA), destiné notamment à une personne
bénévole accompagnant des étrangers en métropole, dans le contexte de la
Cimade. L'objectif initial est un jeu d'environ 100 fiches Anki, sélectionnées
pour leur utilité pratique, plutôt qu'une mémorisation exhaustive du code.

**Travail en cours : le premier deck n'est pas encore disponible.**
C'est une initiative personnelle, et non une publication officielle de la Cimade.

## Ce qui est déjà produit

| Données | État au 20 décembre 2026 | Résultats |
| --- | --- | --- |
| Corpus LEGI | 2 498 articles et annexes, dans l'ordre du code | [JSON](out/ceseda-text.json) |
| Type | 2 498 classifications déterministes | [JSON](out/type.json) · [bilan](md/type.md) |
| Territorialité | 2 498 qualifications initiales | [JSON](out/territorialite.json) · [bilan](md/territorialite.md) |
| Priorité de traitement | 2 498 articles, dont 1 287 prioritaires | [JSON](out/priorite.json) · [bilan](md/priorite.md) |
| Résumés | En cours, 500 sur 2 498 à cette date | [bilan](md/resume.md) · [tâches](tasks.md) |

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
   Terminer les résumés, puis évaluer en priorité les 1 287 articles classés 2.
5. Sélectionner les premières fiches en combinant importance, fréquence
   présumée, danger et champ territorial. La règle finale reste à définir.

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
  schémas de sortie, critères et prompts rejouables.
- [Plan du premier deck](tasks/deck-p2.md) et [suivi des tâches](tasks.md) :
  prochaine étape, périmètres et état de validation.
- [Journal technique](chatgpt.md) : décisions, historique et résultats.
- [Instructions pour les agents](AGENTS.md) et [artefacts Codex](codex/) :
  déroulement des traitements supervisés et reprise par lots.

Les résumés et classements sont des aides pédagogiques expérimentales,
pas des interprétations juridiquement validées. La fréquence est une
estimation qualitative et non une statistique de fréquentation des
permanences. Le texte officiel, sa version applicable et ses exceptions
restent la référence.
