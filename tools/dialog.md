<!-- markdown-toc-generate-toc -->
<!-- https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1036359 -->
<!--
mkdir -p tmp; echo '$table-of-contents$' > ../tmp/toc.md
< dialog.md pandoc -f gfm -t gfm --toc --toc-depth=6 --template ../tmp/toc.md --columns=196 | grep -v Table.of.Contents

date -Iminutes
-->

- [Notes](#notes)
- [API](#api)
  - [2026-12-21T13:04+01:00 THIS](#2026-12-21t13040100-this)
    - [ME](#me)
    - [You](#you)
      - [Model choices and next experiments](#model-choices-and-next-experiments)
      - [Codex logs: useful activity versus sensitive contents](#codex-logs-useful-activity-versus-sensitive-contents)
      - [Language feedback](#language-feedback)
      - [Dialog tooling](#dialog-tooling)
  - [2026-12-21T12:01+01:00](#2026-12-21t12010100)
    - [ME](#me-1)
    - [You](#you-1)
      - [1. Batch API : activation, facturation et premier essai](#1-batch-api--activation-facturation-et-premier-essai)
      - [2. Capturer les logs Codex dans le contexte d'une tâche](#2-capturer-les-logs-codex-dans-le-contexte-dune-tâche)

# Notes

- This MD section are store newest first
- Use tool to extract the section ending with "THIS"
- Use tool to insert relpy
- add needed tools in tools/src
- use python only when needed, prefer jq for json extract or trasnsform and jq, perl, bash, etc for oneliner style tools
- use jq for simple action generator (< data.json jq generate-bash | bash)

# API

## 2026-12-21T13:04+01:00 THIS

### ME

1) next setp for workaround to plan limmits

- API batch option imply up to 24h wait in queue, I'm not organized to do that yet
- seems we didn't even tried GPT-6 Luna which sould be 10 times cheaper
- and doing a short summary of a never really big chunk of text
  shouldn't be such a problem (and anyway we're talking about a output
  that is neither like code or reference stuff)
- I would go up to try a local model (I can wait if I don't have to manage batch)

2) about codex log

- clarify what could be the *dangerous* data info in them, because
  extracting some kind of markdown summary of codex activity could
  also help to better understand the tool (so keeping more than just
  ressource usage is an option)

3) about typo and language in general

- very generic directive to maybe store where it is appropriate to put
  it for you (and explain that)
- from time to time I would like you review my text input for typo and
  correction (orthographic, grammar, style) in french and english
  (french native, so be more didatic for english)
- How to best do that outband of intercation flow is to be seen

### You

#### Model choices and next experiments

Agreed: postpone Batch until the workflow is worth the setup. It is an option,
not a prerequisite. For now, keep the CESEDA work moving.

Luna is worth testing even before Terra: at Standard speed its published paid
credit rates are 20 times lower than GPT-6.2 Sol (input and output; cached input
10 times lower). The included-usage ratio is not guaranteed by those rates.
See [model pricing](https://learn.chatgpt.com/docs/pricing).

I suggest:

- Pilot Luna on 20–50 varied articles already summarized by Sol. Reuse the
  same prompt, source projection and validation; compare completeness,
  exceptions, numbers and dates, not just fluency. Avoid a full agent run
  with many subsequent checks for this first comparison.
- If acceptable, use Luna for the next bounded resume task, with Standard
  speed and a fixed reasoning level. Record both quota windows and tokens.
  If not, try Terra or return to Sol; retain prior results unchanged.
- Also try local inference using your existing llama.cpp installation.
  Before choosing a model, benchmark a small quantized instruction model
  on the same articles, CPU first, record time and output quality. A
  7–8B model is a reasonable starting experiment with your available RAM,
  not a guarantee of adequacy. No need for a batch queue or GPU purchase
  yet. Long exceptions and annexes may need a stronger model.

A summary is less constrained than executable code, but this legal corpus
requires accuracy. It remains a learning aid, not a substitute for the law.
We should not confuse plausible French with faithful summarization.

#### Codex logs: useful activity versus sensitive contents

Yes, preserving a human-readable activity trace is useful. There are several
types of potentially sensitive information in a rollout:

- Prompts and tool outputs can contain unpublished documents, personal
  information, emails, hostnames, usernames and private filesystem paths.
- Commands, environment dumps, error messages and output may expose tokens,
  API keys, passwords, SSH connection details or configuration. Not every
  log contains them; we must not assume automatic redaction.
- Context, compaction and response records may include earlier tasks or
  unrelated data, even when the current task is public.
- Session/response IDs may link activities; no need to publish raw IDs.

I propose two projections instead of simply throwing away all activity:

1. Public JSONL for resource usage and event metadata, as planned.
2. An optional Markdown activity report (time, model, event type, task
   milestones, command names or sanitized commands, outcomes, errors),
   generated locally. Exclude command arguments and tool outputs by default;
   allow reviewed excerpts for richer traces.

Keep originals locally, outside Git, protected by normal filesystem permissions.
Inspect the actual schema before deciding what additional fields to retain.
For a public repo, a whitelist and human review are safer than trying to
blacklist every possible secret. We can initially produce both projections
for one task and inspect them before committing. No need to send raw logs to
the assistant.

#### Language feedback

I like the out-of-band idea. Keep the substantive conversation intact:
on request, or occasionally when genuinely useful, append a small
**Language note** with corrections, not a rewrite of the whole prompt.
In French, prioritize actual errors and your intended meaning; in English,
also explain idiomatic choices and grammar. Clearly distinguish typos from
stylistic alternatives. Never silently modify the ME sections.

For a general preference across conversations, ChatGPT's Custom Instructions
are more appropriate than a public CESEDA project file. Suggested text:
"Occasionally give brief language feedback after the substantive answer,
in a separate section. Distinguish typos, grammar and style; be more
didactic for English than French." We can adopt an explicit marker such
as =lang when you want a fuller review. I haven't changed your account
settings or saved a new global preference here.

For this prompt, a small example: *next step* (not *next setp*),
*plan limits* (not *plan limmits*), *resource usage* (not *ressource usage*).
"Out of band" is understandable and appropriate in your technical register.

#### Dialog tooling

The [md-section](src/md-section) Perl utility selects the unique level-2
heading ending in THIS, ignoring fenced code and standalone HTML comments.
It can extract the marked section or fill its empty ### You section from
stdin, emitting the updated journal on stdout. It leaves THIS in place;
the operator removes the marker when marking another section. It refuses
ambiguous selections and existing replies. This is intentionally a small tool
for these journals, not a complete Markdown parser.

From the repo root:

```bash
perl tools/src/md-section extract tools/dialog.md
perl tools/src/md-section reply tools/dialog.md < reply.md > tmp/dialog.md
```

The latter prepares a new file, rather than overwriting the original. Inspect
the diff before installing it and committing. The tool should let the web
assistant read only the marked section and pass the updated file to GitHub
without exposing the rest of the journal to the model.

Next tasks: the lightweight model pilot and log projections, not Batch setup
for now. No runs or expenses initiated by this reply.

## 2026-12-21T12:01+01:00

### ME

trop de choses à faire, les deux prios

- tester Batch API, comment l'activer comment se passe la facturation
- avoir une méthode et un outil pour préserver des élement de log
  codex "en contexte" dans le repos pour analyse fine ultérieure (genre tasks/task-id.jsonl) avant commit)

### You

Je suis d'accord : deux chantiers indépendants, avec priorité à la mise en
route de Batch et à la préservation des mesures dès la prochaine tâche Codex.
Le [bilan initial](costs.md) reste notre point de départ.

#### 1. Batch API : activation, facturation et premier essai

L'API est facturée séparément de ChatGPT Plus et de ses crédits. Les appels
ne diminuent pas les quotas ChatGPT/Codex de cinq heures et hebdomadaires.

1. Se connecter à [la plateforme API](https://platform.openai.com/) avec
   le compte OpenAI habituel.
2. Ouvrir [Billing](https://platform.openai.com/settings/organization/billing/overview),
   ajouter un moyen de paiement et, si proposé, acheter le minimum de 5 USD
   en crédits prépayés. Désactiver le rechargement automatique.
3. Créer un projet CESEDA ; régler son budget et, si disponible, un véritable
   hard spend limit à 5 USD. Une simple alerte de budget ne bloque pas les
   requêtes. Le hard limit n'est pas instantané non plus : un léger
   dépassement est possible.
4. Dans ce projet, créer une clé depuis [API keys](https://platform.openai.com/api-keys).
   Ne jamais la mettre dans le dépôt, ni dans le journal, ni la transmettre
   à ChatGPT ou Codex.

Pour un test interactif dans Bash, saisir la clé sans l'inscrire dans
l'historique du shell :

```bash
read -rsp 'OpenAI API key: ' OPENAI_API_KEY; echo; export OPENAI_API_KEY
curl -fsS https://api.openai.com/v1/models -H "Authorization: Bearer $OPENAI_API_KEY" | jq -r '.data[].id' | sort
```

Cette consultation vérifie l'authentification et les modèles accessibles ;
elle ne soumet pas de tâche de génération.

Batch ne nécessite pas, en principe, une souscription supplémentaire : c'est
un endpoint de l'API, soumis à la disponibilité des modèles et aux limites
du compte API. Le processus se prête très bien à curl et jq :

- Générer un JSONL : une requête indépendante par article, sur /v1/responses,
  avec l'id LEGIARTI comme custom_id unique, le prompt YAML et sa projection.
- Déposer le JSONL via POST /v1/files (purpose=batch).
- Soumettre le batch via POST /v1/batches (completion_window=24h).
- Interroger GET /v1/batches/{id}, télécharger la sortie et les erreurs ;
  joindre par custom_id, jamais par position.
- Conserver les compteurs usage de chaque réponse, valider le schéma et
  la couverture, calculer les coûts, puis comparer aux enrichissements Codex.

Le délai de traitement prévu est de 24 h, avec possibilité d'expiration ou de
résultats partiels. La facturation est au token pour les requêtes traitées,
pas au nombre de fichiers ni au temps d'attente. Les résultats peuvent arriver
dans un ordre différent des demandes.

Tarifs Batch en contexte court, par million de tokens (USD, 21 décembre 2026) :

| Modèle | Entrée | Sortie |
| --- | ---: | ---: |
| GPT-6.2 Sol | 1 | 5 |
| GPT-6.1 Terra | 0,50 | 2,50 |
| GPT-6 Luna | 0,05 | 0,25 |

Exemple indicatif : 20 articles à 2 000 tokens d'entrée et 1 000 de sortie
facturable (raisonnement compris) chacun, avec Sol, reviendraient à 0,14 USD.
Le réel dépend des compteurs. On peut limiter max_output_tokens pour borner
le coût, en contrôlant les réponses incomplètes ; pas de relance automatique.

Je propose un premier lot de 20 articles déjà résumés par Codex, choisis
pour varier longueur et structure, avec exactement la même consigne.
Comparer qualité, omissions, conditions et exceptions, ainsi que le coût.
Préparer le JSONL et une estimation hors ligne, puis soumettre uniquement
après validation explicite de Thierry. Pas de production intégrale avant
ce pilote.

Documentation :
- [Facturation distincte](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform)
- [Prépaiement](https://help.openai.com/en/articles/8264644-setting-up-and-managing-prepaid-api-billing)
- [Limites de dépenses](https://developers.openai.com/api/docs/guides/spend-limits)
- [Batch API](https://developers.openai.com/api/docs/guides/batch)
- [Tarifs API](https://developers.openai.com/api/docs/pricing)

#### 2. Capturer les logs Codex dans le contexte d'une tâche

Je valide le principe de tasks/<task-id>.jsonl, à côté de la fiche Markdown.
Mais ce fichier doit être une projection publique des événements, pas une
copie du rollout brut. Les logs peuvent contenir prompts, commandes, données
privées, chemins locaux et secrets.

Je propose un outil local réutilisable (tools/codex-usage.py, bibliothèque
standard Python, lecture JSONL en flux). Il ne nécessite ni LLM ni API
payante et doit fonctionner également après coup.

Données à conserver par requête :

- timestamp, ordinal, modèle, effort/vitesse si effectivement observés ;
- identifiants locaux de session, tour et réponse, pseudonymisés de façon
  cohérente, permettant regroupement et dédoublonnage ;
- usage : entrée totale, cache lu, cache écrit, sortie, raisonnement, total ;
- les compteurs cumulatifs turn_token_usage et thread_token_usage pour
  contrôle, ainsi que les événements de compactage, sans leur contenu ;
- quota cinq heures/hebdomadaire et dates de reset, lorsqu'ils sont présents
  dans des événements identifiés ; sinon relevés manuels distincts.

Ne conserver que des champs explicitement autorisés ; exclure toute chaîne
de texte de conversation et toute donnée d'authentification. Détecter un
schéma inconnu et ne pas inventer les métriques manquantes.

Deux modes :

- **Rétrospectif** : nom du rollout, borne de début et de fin ou turn_id ;
  extraction des lots 006 à 008 et comparaison des agrégats à ccusage.
  Si l'association tâche/tour n'est pas certaine, ne pas la deviner.
- **Prospectif** : démarrer/terminer une mesure d'une tâche identifiée,
  conserver les bornes locales ; après la fin du tour Codex et avant
  git add/commit, exporter le JSONL filtré. Ne pas prendre simplement
  le dernier compteur cumulatif du thread : plusieurs tâches se succèdent
  dans une même session, et une reprise peut changer de session.

Prévoir des tests sur un petit log synthétique (deux tâches, doublons,
compteurs cumulatifs, compactage, reprise, champ inattendu et secret factice).
Vérifier sur les vrais logs chez Thierry sans les envoyer au LLM. Les sorties
publiques doivent être inspectables avec jq et directement lisibles par
DuckDB. Les métriques ne doivent pas être mélangées aux articles.

Ensuite, ajouter une étape explicite de capture avant commit dans AGENTS.md,
une fois l'outil testé. Les relevés du compte peuvent être automatisés plus
tard à l'aide de codex app-server ; ne pas rendre cette dépendance obligatoire
pour la première version.

**Ordre proposé :** activer l'API sans lancer de batch, préparer le pilote
hors ligne et mettre en place la capture avant resume-009 si possible.
Ces deux unités peuvent avancer indépendamment. Aucun achat ni appel
facturable n'a été exécuté ici, aucun outil n'a encore été implémenté.
