# merge-001 — consolidation et fusion du corpus

## Budget et prérequis

- Estimation ChatGPT : 2 à 5 points de quota (contrôles et rapport, sans LLM
  appliqué aux articles). Temps machine attendu : quelques secondes à
  quelques dizaines de secondes selon le disque.
- Mesure Thierry, quota avant/après, reset, modèle, durée, crédits : 10%

Toutes les tâches resume-001 à resume-012 doivent être validées, ou leurs
successeures explicitement enregistrées si les bornes ont changé.
Le corpus doit toujours avoir 2 498 articles et correspondre au blob
394b6764479dbef9fe9db095e82d73ea4ed82aea ; le YAML des résumés au blob
0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155. Vérifier également la provenance
de type, priorite et territorialite. Ne pas importer de nouvelle base LEGI.

## Assemblage

1. Vérifier les fiches, bornes, effectifs et versions des résumés validés.
   Consigner les chemins et SHA de chaque résultat dans un rapport de
   provenance sous codex/YYYY-MM-DD-merge-001/.
2. Créer codex/2026-12-20-resume/manifest.mk avec RESUME_BASE_BLOB :=
   suivi du SHA du corpus vérifié, puis RESUME_LOTS := suivi des chemins
   réels des seuls resume.json finaux dans l'ordre des articles, un par
   tâche. Les dates correspondent aux
   dossiers effectivement créés ; ne pas les deviner. Ne pas prendre les
   checkpoints lot-*.json ni out/resume-partiel.json.
3. Employer [enrich.mk](../src/enrich.mk) et
   [merge-local.py](../src/merge-local.py). Depuis le projet :

```sh
cd "$CESEDA_REPO" && make -f src/enrich.mk resume
cd "$CESEDA_REPO" && make -f src/enrich.mk local
cd "$CESEDA_REPO" && make -f src/enrich.mk p2
```

La dernière cible produit la projection réutilisable des 1 287 prioritaires
dans tmp/ceseda-p2-resume.json. Les trois cibles sont indépendantes de
LEGI_WORK ; aucun import, téléchargement ou changement du corpus.

## Livrables et contrôles

- out/resume.json : 2 498 objets avec id, numero, local.resume.
- out/ceseda-text+local.json : mêmes articles et ordre que le corpus ; seuls
  local.type, local.priorite, local.territorialite et local.resume sont ajoutés.
- tmp/ceseda-p2-resume.json : projection id, numero, chemin, local.resume,
  sans scores ni HTML ni texte intégral.
- Contrôler couples, couverture, schéma, valeurs autorisées du YAML,
  null autorisés, absence de doublons et de collisions de champs.
- Vérifier que supprimer les quatre nouveaux champs restitue exactement
  le JSON source ; vérifier les valeurs ajoutées contre leurs sorties.
- Vérifier le nombre de 1 287 P2 sans appliquer de filtre territorial.
- Relancer Make : aucune recette ne doit être rejouée si rien n'a changé.
- Mettre à jour md/resume.md, la fiche et le journal ; consigner en plus
  les réserves sémantiques des résumés longs ou renvois.
- Préserver les quatre anciens fichiers *-partiel.json. Ne pas les fusionner.
- S'arrêter ; ne lancer ni pilote comparatif ni deck.

Le script et le Makefile ont été préparés et testés par ChatGPT ; refaire
les [tests](../src/test-merge-local.py) et le contrôle sur le corpus complet.

## Prompt Codex

```text
Read the applicable AGENTS.md files. Execute only tasks/merge-001.md.
Verify all completed resume tasks and the pinned inputs, build the exact
manifest, run the prepared Make targets and validate the full corpus and
P2 projection. No LLM enrichment, no historical overwrite, no new task.
Stop if any required resume task is incomplete. Do not run git add,
commit or push.
```


## Exécution du 21 décembre 2026 — Codex

[Dossier de travail et provenance](../codex/2026-12-21-merge-001/provenance.md).
[Manifeste](../codex/2026-12-20-resume/manifest.mk) des douze lots finaux.
[Résumés complets](../out/resume.json), [corpus fusionné](../out/ceseda-text+local.json)
et projection `tmp/ceseda-p2-resume.json` validés. 2 498 résumés, 165
checkpoints, 1 287 P2 sans filtre territorial. Quatre tests réussis ;
Make à jour à la seconde invocation. Entrées historiques préservées,
couverture, schéma, valeurs et identité structurelle contrôlés.
[Bilan complet et limites](../md/resume.md). Aucun blocage.

GPT-6.2-Sol, de 16 h 22 min 11 s à 16 h 23 min 51 s, heure de Paris,
soit 1 min 40 s jusqu'au contrôle des sorties et de la réexécution.
Quota, réinitialisation et crédits non observés par Codex.
