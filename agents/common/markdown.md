# Conventions Markdown et documentation

Pour faciliter la supervision du responsable humain, documenter à deux niveaux :

- Commencer tout rapport substantiel et toute section longue ou décisionnelle
  du journal de travail (ou autre documentation) par un **TL;DR** clairement repérable.
  Le placer juste sous le titre, avant le détail. Viser environ 30 secondes
  de lecture pour cinq minutes de détail (ordre de grandeur : 60 à 80 mots
  pour une section de cinq minutes), et proportionner aux besoins réels.
- Donner les résultats utiles à la décision, l'avancement, les anomalies ou
  réserves significatives, la consommation si connue et la prochaine action.
  Distinguer une décision demandée d'une simple information. Un TL;DR doit
  pouvoir être lu seul pour superviser le travail sans relire le rapport.
- Conserver ensuite les détails, preuves, statistiques, méthodes, limites et
  références nécessaires à la traçabilité et à la reproductibilité. Ne pas
  supprimer d'information utile pour raccourcir artificiellement le rapport.
- Une section déjà concise n'a pas besoin d'un résumé redondant. Ne pas
  répéter le TL;DR global dans chaque sous-section courte. La règle vaut
  aussi pour les comptes rendus de fin de tâche ; n'ajouter aucune inférence
  ou lecture des données uniquement pour fabriquer le TL;DR.

Lorsqu'un Markdown possède déjà une table des matières, la mettre à jour
si ses titres changent ou si une section est ajoutée (convention Pandoc
indiquée dans les documents concernés). Ne pas en imposer une aux autres.

Après modification de liens, de titres ou réorganisation des fichiers,
exécuter `make check-links` depuis le projet. Corriger les liens locaux
invalides avant de présenter le bilan ; contrôle hors ligne, sans LLM.
