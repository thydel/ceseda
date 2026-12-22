# Plan — premier deck à partir des priorités 2

Révision du 21 décembre 2026 ; décision et plan précédent documentés dans
[le journal courant](../chatgpt.md) et son
[archive](../2026-12-21-chatgpt.md).

## Périmètre

Le [corpus fusionné](../out/ceseda-text+local.json) est préservé.
Sélectionner local.priorite.valeur == 2 et local.territorialite !=
"outre_mer", dans l'ordre source. Effectif : 1 136 articles (1 102 general,
7 metropole, 18 mixte, 9 a_verifier). Les 151 P2 exclusivement ultramarins,
886 P1 et 325 P0 sont différés, et non évalués à zéro. La priorité
ne constitue pas un score d'importance ou de danger.

## Validation et consignes

Le [pilote importance](eval-importance-001.md) justifie l'usage des résumés
pour un premier classement : 73 accords exacts, 26 écarts d'un point,
un null. L'extrapolation à la fréquence et au danger reste non validée.
Par décision de Thierry, différer les deux pilotes restants, sans les
déclarer achevés. Leurs fiches et les résultats antérieurs sont conservés.

Le [YAML canonique](../src/ceseda-prompt.yaml) reste inchangé pour la
reproductibilité des travaux antérieurs. Utiliser la variante
[ceseda-p2-prompt.yaml](../src/ceseda-p2-prompt.yaml), qui reprend les
échelles et critères, avec entrée résumé et retour ciblé au texte/nota.
Les trois jugements doivent rester distincts, malgré la lecture commune.
La fréquence est une hypothèse qualitative et non une mesure réelle.

## Production

Les tâches scores-p2-001, scores-p2-002, etc. portent sur les rangs de la
projection filtrée. Le [premier lot](scores-p2-001.md) couvre 100 articles.
Mesurer la consommation et ajuster les suivants, sans lancer un lot non
autorisé. Chaque article donne trois objets valeur/justification dans
local, avec une trace séparée des lectures de retour au texte. Ne pas
réutiliser automatiquement les scores pilotes ou historiques.

Conserver dans codex/YYYY-MM-DD-scores-p2/ la projection, le manifeste,
les empreintes, les outils et rapports communs ; utiliser la date du
premier lancement. Les dossiers individuels contiennent les checkpoints,
les résultats, le suivi des retours au texte et les rapports de lot.

La [tâche de fusion distincte](merge-p2-001.md) assemble exactement les
1 136 triplets dans l'ordre et vérifie les 3 408 notes, à partir de la
projection filtrée. Elle utilise un outil déterministe dédié plutôt que
merge-local.py --priority 2 (qui sélectionne 1 287 P2). Conserver le
corpus enrichi initial et produire un instantané complet explicitement
partiel (out/ceseda-text+local-p2.json) après autorisation.
Les 1 362 articles hors périmètre doivent rester strictement inchangés.
Absence signifie non évalué ; null signifie évalué mais indéterminable.
Les sorties canoniques complètes et les anciens partiels sont préservés.

## Sélection du premier deck

Examiner les distributions, les neuf territorialités a_verifier, les
incertitudes et les candidats à environ 100 fiches. Ne pas inventer une
pondération ou un seuil définitif. Thierry choisira les critères, thèmes
et format des cartes. Les règles, garanties et exceptions seront revues
dans le texte source avant diffusion. Aucun deck avant autorisation
explicite. Les populations différées pourront être traitées ensuite.

## Décision du 22 décembre 2026

Thierry retient les 298 articles du livre IV, titre II, dans la projection
P2 légère, sans autre seuil de scores. Voir [deck-001](deck-001.md) pour
l'extraction et le format du premier JSON de cartes. La production du paquet
Anki constitue une étape distincte.

**Rectificatif :** le motif initial incluait aussi 87 articles du titre III.
Thierry confirme le titre II uniquement, soit 211 articles. Voir
[deck-001-fix-001](deck-001-fix-001.md).
