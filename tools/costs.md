# Mesurer et maîtriser le coût des LLM

21 décembre 2026 — synthèse ChatGPT à partir des échanges et mesures de Thierry.

## Contexte

Le projet CESEDA a servi de banc d'essai : enrichissement sémantique d'un corpus
de 2 498 articles avec Codex sur un poste Linux, sous abonnement ChatGPT Plus.
Les résultats et checkpoints sont conservés dans ce dépôt. Ce dossier transversal
reste ici provisoirement ; un dépôt dédié pourra être créé ultérieurement.

Objectif : disposer d'une comptabilité exploitable par des outils Unix, comprendre
les facteurs de consommation, puis réduire le coût sans dégrader la qualité.
Ne pas multiplier le prix de l'abonnement avant d'avoir instrumenté l'usage.

## Quotas et facturation

- ChatGPT et Codex partagent le quota de l'abonnement ; Plus impose deux limites
  indépendantes (cinq heures et semaine). Le reset de cinq heures ne recharge
  pas le quota hebdomadaire.
- Au 21 décembre, Thierry indique 50 % de quota hebdomadaire restant, reset dans
  cinq jours et douze heures.
- Le texte en mode Instant ne consomme pas ce quota ; le raisonnement supérieur,
  la voix et Codex le consomment. Une bascule automatique vers le raisonnement
  peut donc changer la consommation.
- Les crédits supplémentaires sont distincts du quota inclus. Les tarifs en
  crédits ne donnent pas directement le nombre de points de quota consommés.
- Les offres Pro (103 €, 229 €, 510 € par mois dans la documentation consultée)
  n'ont qu'une limite hebdomadaire. Les rapports 5× et 20× autrefois publiés
  pour les deux premières offres ne sont plus chiffrés dans la version actuelle.
- Un reset hebdomadaire payant peut être proposé aux comptes éligibles : il
  restaure aussi la limite de cinq heures sur Plus et décale le prochain reset.
  Prix et disponibilité à vérifier sur le compte, sans achat automatique.

Sources officielles :

- [Quotas partagés](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)
- [Offres Pro](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers)
- [Barème des crédits](https://help.openai.com/fr-fr/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business)
- [Reset payant](https://help.openai.com/en/articles/20001507-paid-weekly-chatgpt-and-codex-rate-limit-resets)
- [Modèles et multiplicateurs de vitesse](https://learn.chatgpt.com/docs/pricing)

## Mesures CESEDA

| Lot | Modèle déclaré | Articles | Caractères source | Durée | Points 5 h |
| --- | --- | ---: | ---: | --- | ---: |
| resume-006 | GPT-6 Astra default | 500 | 411 727 | 11m28s | 31 |
| resume-007 | GPT-6.2 Sol medium | 400 | 357 181 | 9m15s | 22 |
| resume-008 | GPT-6.2 Sol medium | 400 | 343 824 | 9m26s | 34 |

Sources : fiches [006](../tasks/resume-006.md),
[007](../tasks/resume-007.md) et
[008](../tasks/resume-008.md).

À modèle déclaré identique, 008 consomme 55 % de quota de plus que 007, avec
4 % de caractères source en moins, 10 % de caractères de résumé en moins et
30 checkpoints au lieu de 23. Le nombre de checkpoints est une piste, pas une
explication démontrée. Les relevés du compte peuvent inclure d'autres activités.

Le volume du texte source, le nombre d'articles et la durée ne suffisent donc
pas à expliquer la consommation. Les deux lots ne constituent pas un essai
contrôlé ; aucune supériorité qualitative ou économique n'est établie.

## Instrumentation locale

Commandes natives de Codex : /status (session), /usage (compte), /statusline
(compteurs persistants), /model (modèle et raisonnement).

L'outil libre [ccusage](https://github.com/ccusage/ccusage) exploite les sessions
locales. Les chiffres ci-dessous viennent de la commande exécutée par Thierry :

```sh
ccusage codex --since 2026-12-01
```

| Date | Entrée hors cache | Cache lu | Sortie | Raisonnement | Total | USD estimés |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 20 décembre | 981 561 | 41 896 886 | 163 649 | 1 648 | 43 042 096 | 31,16 |
| 21 décembre | 596 147 | 27 106 442 | 84 150 | 1 118 | 27 786 739 | 10,28 |
| Total | 1 577 708 | 69 003 328 | 247 799 | 2 766 | 70 828 835 | 41,44 |

Le raisonnement est une composante de la sortie, pas un volume à ajouter.
Les 41,44 USD sont une estimation de coût API par ccusage, pas une facture.
Environ 97,4 % des tokens totaux sont des lectures du cache. Les logs font
pourtant seulement quelques mégaoctets : les tokens du contexte réutilisé sont
comptabilisés à chaque requête, sans journaliser à nouveau tout le contexte.

ccusage indique GPT-6.3 Astra le 20 décembre et GPT-6.2 Sol / GPT-6.3 Astra
le 21, alors que le modèle sélectionné avant resume-007 était présenté comme
GPT-6 Astra default. Vérifier les champs model des événements avant de conclure.

### Structure des logs

Fichiers JSONL sous ~/.codex/sessions/YYYY/MM/DD/. Types effectivement observés :
compacted, event_msg, response_item, session_meta, token_usage_record,
turn_context et world_state.

Un événement token_usage_record contient, dans payload, des identifiants
thread_id, turn_id, session_id, root_turn_id et response_id, le modèle et trois
compteurs de granularités différentes :

| Compteur | Périmètre | Dernier exemple (tokens) |
| --- | --- | ---: |
| usage | Réponse du modèle | 441 416 |
| turn_token_usage | Tour de dialogue, cumul | 15 268 012 |
| thread_token_usage | Conversation, cumul | 70 828 835 |

Le dernier compteur concorde avec ccusage. Chaque objet de compteurs comporte
input_tokens (cache compris), cached_input_tokens, cache_write_input_tokens,
output_tokens, reasoning_output_tokens et total_tokens.

Sur la dernière requête observée : 441 262 tokens en entrée, dont 439 755
cachés ; 1 507 non cachés et 154 en sortie. Taux de cache d'entrée : 99,66 %.

Pour les agrégations, partir de usage, vérifier l'unicité de response_id
et comparer les sommes aux compteurs cumulatifs. Ne jamais additionner ces
derniers. Vérifier les sémantiques de comptage et les éventuelles évolutions
du format, notamment sur les sessions reprises et les changements de modèle.

## Questions et suites possibles

- Extraire une table de mesures en JSONL avec jq ; exploration par DuckDB :
  chronologie, comptabilité par requête, tour, session, modèle, tâche ;
  cache, raisonnement, compactions, nombre de requêtes et tailles du contexte.
- Relier les tours aux tâches CESEDA et comparer les lots déjà exécutés, sans
  relancer de travail. Distinguer quota effectivement observé et coût théorique.
- Examiner l'interface JSON-RPC de [codex app-server](https://learn.chatgpt.com/docs/app-server),
  en particulier account/rateLimits/read et account/usage/read, pour obtenir les
  compteurs du compte et les enregistrer avant/après chaque tâche.
  Ces interfaces documentées n'ont pas encore été testées sur le poste.
- Comparer le coût estimé de ccusage au tarif en crédits et aux mesures de
  quota : les trois unités ne sont pas interchangeables.
- Vérifier le mode Standard : Fast peut doubler le débit du quota sur Sol.
  Essayer Terra ou Luna sur les mêmes articles, avec contrôle qualitatif.
- Pour les enrichissements répétitifs et indépendants, tester la
  [Batch API](https://developers.openai.com/api/docs/guides/batch) : supprimer
  les relectures de contexte agentique, soumettre des entrées identifiées et
  valider les sorties par programme. Facturation distincte de Plus, tarifs
  [API](https://developers.openai.com/api/docs/pricing) au token, Batch à 50 %
  du tarif Standard pour les modèles considérés. Fixer un budget et tester
  un échantillon avant toute production.
- À plus long terme, évaluer aussi l'inférence locale et le compromis
  qualité, coût, matériel et durée.

Aucune modification de configuration, lancement de lot, dépense ou installation
n'a été effectué pour cette synthèse. Les logs bruts peuvent contenir des
données privées : ne publier que les projections de métriques nécessaires,
sans contenus de conversation, secrets ni identifiants inutiles.
