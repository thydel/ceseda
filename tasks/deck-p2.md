# Plan — premier deck à partir des priorités 2

## Population et ordre de travail

Après [merge-001](merge-001.md), les 2 498 articles restent disponibles dans
out/ceseda-text+local.json. La priorité ordonne les prochains traitements,
elle ne constitue pas un score de danger ni une note d'importance.

Sur le corpus actuel, 1 287 articles ont local.priorite.valeur == 2 :

| Territorialité | Effectif P2 |
|---|---:|
| general | 1 102 |
| metropole | 7 |
| mixte | 18 |
| outre_mer | 151 |
| a_verifier | 9 |
| Total | 1 287 |

Ne pas éliminer les articles exclusivement ultramarins au stade des
évaluations : leur champ est indépendant du score. Les 886 P1 et 325 P0
sont différés, et non évalués à zéro. Les 9 territorialités à vérifier
seront revues avant la sélection du deck.

## Validation de l'entrée résumé

Le YAML actuel prescrit le texte et la nota. Ne pas le modifier avant que
les pilotes ne soient contrôlés ; conserver sa version pour les résumés.
Comparer les deux entrées pour chaque critère sur les mêmes 100 P2 :
[importance](eval-importance-001.md),
[fréquence](eval-frequence-001.md), [danger](eval-danger-001.md).

La population du pilote est définie avant toute note comparative. Elle
contient 98 articles espacés par quantiles de longueur du texte + nota
sur les P2, en excluant deux cas de stress ajoutés séparément : L446-2
(le plus long P2) et Annexe 1. Trier par longueur puis id, choisir les
positions floor((i + 0.5) * N / 98) pour i de 0 à 97, puis restituer
l'ordre source. Le volume de texte + nota est de 133 499 caractères.
L'extrait résumé n'inclut ni priorité, ni autres scores.

Pour chaque critère, comparer les distributions, les écarts signés et
absolus, le taux d'accord exact et à un point près, les null, et les
justifications. Examiner systématiquement les écarts de deux points
ou plus et les valeurs élevées sous-estimées. Rendre compte séparément
des deux cas de stress. Proposition de seuil pour la discussion :
au moins 90 % des notes numériques à un point près, sans sous-estimation
grave inexpliquée sur les notes élevées ni perte de conditions décisives.
Le texte intégral n'est pas une vérité terrain ; la validation est une
décision pédagogique de Thierry, pas une validation juridique.

## Production comparative en priorité

Si l'entrée résumé est validée, documenter son schéma et son prompt dans
le YAML, avec un mécanisme explicite de retour au texte intégral (notamment
résumé null, exception, renvoi ou note indispensable). Pour chaque résultat,
conserver l'origine résumé/texte intégral et le motif éventuel du retour
dans le journal de tâche, associé à l'id. Le schéma du score reste inchangé.

Les tâches sont nommées importance-p2-001, importance-p2-002, etc., puis
frequence-p2-001, etc., puis danger-p2-001, etc. Les bornes portent sur
les rangs de la projection P2, dans l'ordre du code, et non sur les rangs
du corpus complet. Utiliser des sous-lots selon la mesure de quota du
pilote ; prévoir 100 articles pour la première tâche de production, puis
ajuster. Conserver un manifeste des id et les versions de la projection.
Terminer un critère sur tous les P2 avant de lancer le suivant.
Réutiliser les évaluations du pilote uniquement si elles ont été
explicitement validées et si prompt, versions et périmètre concordent.

Les sorties intermédiaires et checkpoints restent dans codex/ ; après
validation de chaque critère, assembler exactement les 1 287 résultats
dans un fichier explicite importance-p2.json, frequence-p2.json ou
danger-p2.json dans son dossier commun. Les sorties canoniques YAML
(out/importance.json, etc.) restent réservées à la couverture du corpus
complet. La fusion partielle utilisera merge-local.py --priority 2 ;
les champs absents signifient non évalué et null signifie évalué mais
indéterminable. Contrôler que les 1 211 P1/P0 n'ont subi aucun changement
et ne portent aucun des trois champs. Garder l'enrichi initial intact ;
produire out/ceseda-text+local-p2.json comme instantané complet.

## Sélection du premier deck

Préparer une analyse de la distribution des trois scores sur les P2 et
des candidats à une centaine de fiches. Appliquer le filtre géographique
à cette étape : écarter outre_mer, examiner a_verifier et préférer les
articles exploitables en métropole. Ne pas inventer une pondération ou
un seuil définitif. Thierry choisira la règle de sélection, les thèmes,
le format des cartes et les critères de contrôle. Les exceptions et
garanties seront rapprochées du texte officiel avant diffusion.

Le deck est un outil pédagogique et ne remplace pas le texte de droit.
La fréquence est une hypothèse qualitative, pas une statistique mesurée.
Aucun deck ne doit être généré sans autorisation explicite. P1 puis P0
pourront être traités ensuite selon les retours du premier deck.
