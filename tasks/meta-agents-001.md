# meta-agents-001 — Modulariser les instructions des agents

**TL;DR :** Rendre AGENTS.md plus court et les protocoles dialogue et task
réutilisables dans d'autres projets, sans changer les règles en vigueur.
Proposer d'abord une architecture, puis l'appliquer si le quota le permet.

Responsable : chatgpt. Demande orale de Thierry le 23 décembre 2026.

## Architecture proposée

Depuis la racine du dépôt CESEDA :

- AGENTS.md : point d'entrée court, règles essentielles et ordre de lecture.
- agents/common/markdown.md : conventions Markdown, TOC, liens et TL;DR.
- agents/common/dialogue.md : protocole de dialogue, transcription et reprise.
- agents/common/task.md : registre, fiches, responsables, périmètre, budget,
  validation, idempotence et arrêt.
- agents/ceseda.md : corpus, YAML, projections, lots et contrôles CESEDA.

Conserver la politique Git et les interdictions critiques dans AGENTS.md.
Les modules communs doivent rester utilisables indépendamment du CESEDA.
Éviter de créer un fichier supplémentaire pour chaque règle.

## Portabilité

Utiliser des fichiers Markdown ordinaires et des chemins relatifs explicites.
Indiquer dans AGENTS.md quels fichiers sont à lire et à quel moment.
Ne pas supposer que les liens Markdown entraînent automatiquement leur lecture.
Pour les moteurs ne reconnaissant pas AGENTS.md, une consigne de démarrage
ou un adaptateur minimal peut pointer vers le même ensemble, sans duplication.
Ne pas créer de skill, de générateur ni d'adaptateur propre à un moteur dans
cette première tâche.

## Périmètre et méthode

1. Lire [AGENTS.md](../AGENTS.md) et les conventions déjà approuvées dans
   [meta-conventions-001](meta-conventions-001.md).
2. Inventorier les règles, leur destination et leurs dépendances ; séparer
   conventions générales et exigences propres au CESEDA.
3. Proposer le contenu des points d'entrée et des modules. Appliquer le
   découpage sans changer la sémantique si le temps et le quota le permettent.
   Sinon conserver la proposition et le point de reprise.
4. Signaler les éléments CESEDA qui subsistent dans le protocole task ;
   leur généralisation pourra faire l'objet d'une tâche ultérieure.

## Livrables et contrôle

- Proposition d'arborescence et contenu des points d'entrée, avec
  correspondance entre anciennes règles et nouveaux modules.
- Si mise en œuvre : fichiers réorganisés, bilan des différences et
  contrôle des liens locaux avec `make check-links`.
- Préserver toutes les règles applicables, notamment les responsables,
  l'exception de dialogue sous You, =fix, le contrôle préalable des tâches
  utilisateur, la politique Git, les règles de reprise et les contraintes
  CESEDA. Ne pas modifier le corpus, le YAML, les résultats ni les decks.
- Actualiser la fiche et le [journal](../chatgpt.md) ; cocher la tâche
  uniquement après validation complète de son périmètre.
- Pas de JSON de lot, ni de dossier codex/ pour cette méta-tâche.
- Quota hebdomadaire annoncé par Thierry : environ 4 % au moment de la
  demande ; consommation non mesurée. Proposition prioritaire, aucune
  dépense supplémentaire. Respecter les règles d'approbation Git.

## Mise en œuvre — 23 décembre 2026

Le point d'entrée passe de 208 à 39 lignes. Les règles sont réparties
comme suit :

- Dialogue et tâches : [dialogue](../agents/common/dialogue.md),
  [task](../agents/common/task.md), politique Git dans [AGENTS.md](../AGENTS.md).
- Sources, périmètre et espace de travail : [CESEDA](../agents/ceseda.md),
  task pour les bornes.
- Lots et reprise : task pour l'idempotence et l'arrêt ; CESEDA pour les articles.
- Documentation : [Markdown](../agents/common/markdown.md).
- Budget et arrêt : task.
- Validation finale : CESEDA pour les résultats ; task pour la clôture ;
  AGENTS.md pour Git.

Les liens entre modules sont explicites ; aucun mécanisme d'inclusion propre
à un moteur n'est requis. Le module task conserve volontairement les noms
(tasks.md, tasks/, ChatGPT, Codex, user) et les conventions Make et checkpoint.
Leur généralisation éventuelle est différée. Aucun changement de données
ni des règles de validation et de publication.

Contrôle : `make check-links` sur l'instantané du dépôt reconstruit localement
(au contenu Markdown vérifié), 70 fichiers et 835 liens locaux, aucune erreur.
La consommation de quota n'est pas mesurable ici. Aucun test de moteur
supplémentaire : la portabilité repose sur la lecture explicite des modules.
