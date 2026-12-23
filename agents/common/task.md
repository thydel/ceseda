# Protocole de tâches

Les chemins texte (hors liens Markdown) sont relatifs à la racine du dépôt.

## Création et périmètre

Toute demande approuvée (web ou dialogue) qui conduit à un changement
du dépôt donne lieu à une ou plusieurs tâches selon les livrables
distincts. Les inscrire dans [tasks.md](../../tasks.md) et créer leurs fiches :
objectif, entrées, sorties, critères de validation et dépendances utiles.
Indiquer le responsable dans le registre :

- (chatgpt) : modifications du dépôt par ChatGPT.
- (codex) : fiche contenant les directives ou le prompt à exécuter par Codex.
- (user) : commande à lancer ou autre production à réaliser par le
  responsable humain.

Séparer préparation et exécution lorsqu'elles relèvent de responsables
différents. Les tâches relatives aux conventions, directives et à la
structure du dépôt sont des méta-tâches ; les déduire des demandes
approuvées et les inscrire dans la section dédiée. La tenue du registre,
des fiches et du journal fait partie de la tâche correspondante, sans
créer de tâches récursives. Ne pas reconstituer artificiellement une
liste exhaustive des tâches historiques.

Pour chaque nouvelle tâche, actualiser le journal courant, ajouter si
utile une cible au Makefile principal et la documentation nécessaire.

Exception `=fix` : une demande explicitement marquée =fix, limitée à une
correction mineure et circonscrite (oubli simple, coquille, ligne manquante),
peut être traitée sans créer de tâche ni d'entrée au journal. Le commit
reste explicite et soumis aux règles habituelles d'approbation et de
synchronisation. Si la correction dépasse ce périmètre, demander une
validation avant de créer une tâche.

Le registre définit les tâches autorisées et leurs fiches dans tasks/.
Exécuter uniquement l'identifiant demandé, dans les bornes de sa fiche.
Un traitement complet peut nécessiter plusieurs tâches. Respecter les
règles d'approbation et de synchronisation du point d'entrée AGENTS.md.

## Idempotence et reprise

Les tâches doivent être autant que possible idempotentes, à entrées et
consignes identiques. Avant toute inférence ou écriture, vérifier l'état
existant : si la tâche est déjà achevée et ses résultats valides, effectuer
seulement les contrôles déterministes utiles, annoncer qu'elle est déjà
terminée et s'arrêter. Ne pas régénérer les résultats, réécrire les
fichiers identiques, ajouter un bilan redondant ou lancer la tâche suivante.
Si la tâche est partielle, reprendre depuis le dernier checkpoint validé.
Si les entrées, consignes ou résultats ne concordent plus, signaler le
blocage et préserver les artefacts ; ne pas relancer silencieusement le
traitement. Privilégier les dépendances Make et les contrôles réutilisables
lorsque c'est possible. L'idempotence vise aussi à économiser le quota.

- Utiliser des contrôles programmatiques réutilisables, sans réécrire les
  mêmes scripts ni relire l'ensemble des résultats à chaque petit lot.
- Enchaîner les lots sans attendre une réponse du responsable humain.
  Un compactage de contexte n'est pas un point d'arrêt ; reprendre depuis
  le checkpoint.
  Ne pas inventer une limite de session. En cas de blocage réel ou d'arrêt
  demandé, sauvegarder et indiquer la cause observée et le travail restant.
- Limiter les lectures répétées et les sorties de commandes volumineuses.
  Ne pas engager de dépenses API externes sans autorisation. Ne pas
  supposer connaître le solde de crédits ou le quota restant.

## Budget et arrêt par tâche

Lire l'estimation de quota de la fiche avant exécution, si applicable.
Ne pas acheter de crédits ni autoriser de dépenses supplémentaires. Le
responsable humain relève le quota avant/après ; ne pas inventer ces mesures.
Consigner durée, effectif, volume traité et éventuel blocage. Arrêter à la borne de la
tâche, même si le quota permet de poursuivre. Mettre à jour la fiche et
cocher la tâche dans tasks.md seulement après validation de son périmètre.

Pour chaque tâche, actualiser sa fiche et le journal courant. Signaler le
temps et la consommation si observables, sans les inventer. Présenter le
bilan et s'arrêter, même si d'autres tâches restent à produire.
