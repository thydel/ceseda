# merge-p2-001 — fusion et statistiques P2

**TL;DR :** Assembler les sept lots validés, sans LLM. Conserver les
2 498 articles et ajouter les trois scores aux seuls 1 136 du périmètre.
Produire les distributions, les retours, la comparaison historique et
les statistiques des tailles des résumés. Ne pas sélectionner le deck.

## Exécution manuelle

Depuis la racine du dépôt, après git pull :

```sh
make -f src/p2.mk
```

[Makefile](../src/p2.mk) ; [fusion](../src/merge-scores-p2.py) ;
[mesure des tailles](../src/resume-size.py).
Le [manifeste](../codex/2026-12-21-scores-p2/merge-manifest.json)
fixe les sept lots et leurs empreintes, contrôlés avec les checkpoints,
la projection et le manifeste initial. Le corpus enrichi initial et
les trois résultats historiques restent intacts.

## Sorties attendues

- out/ceseda-text+local-p2.json : 2 498 articles, dont 1 136 évalués ;
  les 1 362 autres sont strictement inchangés.
- scores.json, retours.json et statistiques.json dans
  codex/2026-12-21-scores-p2/ : triplets, traces, distributions globales,
  par territorialité, combinaisons de notes et comparaison historique
  sur les couples communs (scores scalaires anciens, sans validation
  juridique indépendante).
- resume-size.json dans ce même dossier : longueurs en caractères
  Unicode du résumé comparé au texte seul et au texte + nota, pour le
  corpus complet et les P2 filtrés. Comptages à 80 %, 90 % et 100 %,
  seuil configurable (80 % par défaut), liste des articles au seuil.
  Une taille proche n'implique pas que le résumé soit inutile.

Consultation succincte :

```sh
jq '{articles,criteres,hors_perimetre,retours,distributions,historique}' codex/2026-12-21-scores-p2/statistiques.json
jq '{corpus:.corpus.comparaisons,p2:.p2_hors_outre_mer.comparaisons}' codex/2026-12-21-scores-p2/resume-size.json
```

Relancer Make pour vérifier qu'aucune recette n'est rejouée. Les sorties
de fusion divergentes préexistantes entraînent un refus d'écriture.
Vérifier le bilan avant de cocher cette tâche. Aucun deck généré.
