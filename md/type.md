# Enrichissement — type d'article : étude préparatoire

19 décembre 2026 — ChatGPT. Proposition à valider avant production de
`out/type.json`.

## Signification juridique

La codification française distingue les dispositions législatives de plusieurs
catégories de dispositions réglementaires. Le préfixe indique le niveau normatif
ou la forme réglementaire requise, non l'importance pratique d'un article.

| Préfixe | Nature | Proposition de valeur de `local.type` |
| --- | --- | --- |
| `L` | Disposition législative | `legislatif` |
| `R` | Décret en Conseil d'État | `decret_conseil_etat` |
| `R*` | Décret en Conseil d'État et en Conseil des ministres | `decret_conseil_etat_conseil_ministres` |
| `D` | Décret simple | `decret_simple` |
| `D*` | Décret en Conseil des ministres, sans exigence d'avis du Conseil d'État | `decret_conseil_ministres` |
| `Annexe` | Annexe du code | `annexe` |

- **L** : règle relevant du niveau législatif, souvent issue d'une loi ou d'une
  ordonnance. Elle ne se réduit pas aux textes directement votés par le Parlement.
- **R** : le texte relève d'une catégorie de décrets pour laquelle l'avis du
  Conseil d'État est requis. Cet avis n'est pas une adoption du décret par le
  Conseil d'État.
- **D** : niveau réglementaire ordinaire, sans exigence de consultation du
  Conseil d'État ni de délibération en Conseil des ministres.
- **Astérisque** : ajoute l'exigence de délibération en Conseil des ministres.
  Le décret délibéré en Conseil des ministres relève de la signature du
  président de la République. L'astérisque ne signifie ni urgence ni priorité.
- **Annexe** : forme documentaire distincte ; le seul mot « Annexe » ne suffit
  pas à déterminer sa portée normative. Elle peut comporter des règles,
  tableaux ou listes indispensables à l'application du code.

Le décret de recodification de 2020 distingue explicitement R et D. Le guide de
légistique précise aussi les deux variantes étoilées, réellement présentes
dans le corpus. Par exemple, R*122-1 traite des compétences préfectorales ;
D*123-1 à D*123-4 concernent le comité interministériel de contrôle de
l'immigration, introduit dans le CESEDA par le décret du 22 janvier 2025.

## Inventaire de l'extraction

Comptage déterministe des préfixes des 2 498 numéros, à partir de
[territorialite.json](../out/territorialite.json), qui conserve les identifiants
et numéros de l'extraction. Blob Git : `bf852d31c1e3f1da708eb084ccdc965e195c641d`.

| Préfixe | Effectif |
| --- | ---: |
| L | 1 131 |
| R | 1 172 |
| R* | 65 |
| D | 113 |
| D* | 4 |
| Annexe | 13 |
| **Total** | **2 498** |

Tous les préfixes de cette extraction sont reconnus. Ce relevé ne constitue
pas encore la production de l'enrichissement. Les variantes des autres codes
(LO, anciennes conventions de numérotation, etc.) ne sont pas incluses dans
notre nomenclature CESEDA.

## Recommandation

Préférer les valeurs explicites du premier tableau, avec `a_verifier` pour
les numéros absents ou non reconnus, plutôt que les lettres seules. Les
valeurs sont univoques, lisibles par une personne non juriste et exploitables
par jq ou SQL. Le préfixe officiel subsiste dans `numero` : inutile de le
dupliquer dans un champ supplémentaire.

La classification ne nécessite aucun LLM : reconnaître les préfixes étoilés
avant les autres, contrôler le numéro et conserver `id` pour la jointure.
On pourra ensuite regrouper les quatre catégories de décrets sous
« réglementaire » pour une présentation simplifiée.

Il ne faut pas utiliser le niveau normatif comme indice automatique de
l'importance, du danger ou de la fréquence présumée. Une disposition
réglementaire sur un délai ou des pièces à fournir peut être indispensable
en permanence ; un article législatif d'organisation peut l'être beaucoup
moins.

La nomenclature actuelle du YAML reste inchangée en attendant validation
de cette proposition.

## Sources officielles

- [Guide de légistique, fiche 1.4.2 (codification), p. 11][codification].
- [Guide de légistique, fiche 1.3.3 (catégories de décrets)][decrets].
- [Décret n° 2020-1734 du 16 décembre 2020, art. 1][recodification].
- [CESEDA, article R*122-1][r122].
- [Décret n° 2025-60 du 22 janvier 2025][d2025].

[codification]: https://www.legifrance.gouv.fr/contenu/Media/files/autour-de-la-loi/guide-de-legistique/2024_09_04_fiche_1.4.2_codification_0.pdf#page=11
[decrets]: https://www.legifrance.gouv.fr/contenu/Media/files/autour-de-la-loi/guide-de-legistique/2024_02_07_fiche_1.3.3_differentes_categories_de_decrets.pdf
[recodification]: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000042756398
[r122]: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042808456
[d2025]: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000051020622
