# eval-importance-001 — validation de l'entrée résumé

## Budget et prérequis

- Estimation ChatGPT : 12 à 20 points de quota cinq heures (très provisoire).
- Mesure Thierry, quota avant/après, reset, modèle, durée et crédits :
  à renseigner.

100 articles, deux passages indépendants. Le texte + nota du pilote
représente 133 499 caractères, soit environ 12 points au tarif observé
des résumés ; le passage résumé est supplémentaire. Recalibrer en fonction
de sa taille réelle, des justificatifs produits et des mesures des
pilotes précédents. Ne pas engager de crédits supplémentaires.

Prérequis : [merge-001](merge-001.md) validée. Lire [deck-p2.md](deck-p2.md)
et l'entrée importance du [YAML](../src/ceseda-prompt.yaml).

## Périmètre et méthode

Créer puis partager entre pilotes le manifeste ordonné des mêmes 100 id
selon l'algorithme de deck-p2.md, dans le dossier commun
codex/YYYY-MM-DD-eval-p2/ daté du premier lancement. Vérifier corpus,
priorité et résumé, leurs blobs et les 100 couples. Le manifeste ne
contient aucune note comparative.

Évaluer seulement importance :
- passage texte : projection id, numero, chemin, local.texte,
  local.nota_texte selon le YAML, sans autres enrichissements ;
- passage résumé : projection id, numero, chemin, local.resume, sans
  texte, nota ou scores. Conserver une copie exacte du prompt adapté
  au résumé, mêmes critères et échelle ; autoriser null si insuffisant.

Dissocier les contextes de lecture : idéalement deux sessions séparées
sur le même modèle, sans exposer les scores du premier passage au
second. Si cela nécessite un nouveau lancement, checkpoint puis arrêt
explicite pour Thierry ; ne pas prétendre avoir obtenu une comparaison
aveugle si les notes précédentes sont restées visibles. Conserver les
deux séries dans le dossier individuel de la tâche. Aucune fusion
avant la décision. Évaluer les écarts programmatiquement et les
justifications sémantiquement ; consigner les cas insuffisamment
résumés, l'accord et les écarts selon deck-p2.md.

## Arrêt et livrables

Contrôler exactement 100 résultats par passage, justifications, échelle,
paires id/numero et ordre. Rapporter scores et durée, différences,
exceptions omises et recommandation d'utilisation du résumé.
Ne pas changer le YAML canonique ni produire une note globale.
S'arrêter après le pilote et attendre la validation de Thierry.
Mettre à jour la fiche, tasks.md et chatgpt.md.

## Prompt Codex

```text
Read the applicable AGENTS.md files and execute only tasks/eval-importance-001.md.
Use the shared fixed P2 sample and the unchanged criterion rubric.
Keep full-text and summary evaluations independent, document any lack
of independence and produce the comparison report. Do not start
production or another criterion. Do not run git add, commit or push.
```
