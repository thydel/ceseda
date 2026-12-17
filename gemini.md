# CESEDA — Extraction des articles en vigueur depuis les archives LEGI

> Synthèse de Gemini. Mise en forme Markdown par ChatGPT.

## 1. Sources de données et points d'accès officiels

Le Code de l'entrée et du séjour des étrangers et du droit d'asile (CESEDA) porte un
identifiant unique invariable dans tous les systèmes de la Direction de l'information
légale et administrative (DILA) : `LEGITEXT000006070158`. L'ensemble de ces données est
placé sous Licence Ouverte 2.0.

### Consultation web et export PDF consolidé

La page officielle sur Légifrance permet la navigation dans les parties législative
(L.) et réglementaire (R. / D.), la recherche interne par mot-clé ou numéro d'article,
la consultation des versions dans le temps et le téléchargement complet au format PDF.

### API officielle Légifrance (JSON) via PISTE

Accessible gratuitement après création d'un compte sur le portail PISTE. Le flux
technique repose sur deux appels :

1. Authentification OAuth2 (`grant_type=client_credentials`) sur
   `https://piste.gouv.fr` (ou `sandbox-oauth.piste.gouv.fr` en test) pour obtenir un
   `access_token`.
2. Requête `POST` sur `https://piste.gouv.fr` avec le payload
   `{"textId": "LEGITEXT000006070158", "date": "AAAA-MM-JJ"}` pour récupérer
   l'intégralité de l'arborescence et des articles en vigueur en JSON.

### Archives Open Data brutes (XML)

La base nationale LEGI est diffusée en accès libre (sans compte ni clé API) sur
`data.gouv.fr` et directement sur le serveur de fichiers de la DILA
(`echanges.dila.gouv.fr/OPENDATA/LEGI/`).

### Jeu de données vectorisé (Parquet)

Un jeu de données dérivé existe sur `data.gouv.fr`, mais le fichier hébergé directement
dans les ressources (~207 Ko) n'est qu'un échantillon de démonstration découpé en
chunks pour l'IA (embeddings) et non l'intégralité de la base juridique.

### Outils open source de l'écosystème

- PyLegifrance : client Python encapsulant l'authentification et les requêtes vers
  l'API PISTE.
- `legi.py` : outil de référence convertissant les archives XML brutes LEGI (stocks
  globaux + mises à jour différentielles quotidiennes) vers une base relationnelle
  SQLite standardisée (`textes_structs`, `sections`, `articles`, `liens`).

## 2. Anatomie et nomenclature de l'archive DILA

### Décryptage du nom de l'archive

Le fichier téléchargé — `Freemium_legi_global_20261108-140000.tar.gz` — renseigne
quatre caractéristiques précises :

- `Freemium` : Périmètre de diffusion ouverte gratuite (Licence Ouverte 2.0), par
  opposition aux flux historiques payants ou réservés aux partenaires institutionnels.
- `legi` : Fonds documentaire LEGI, qui rassemble tous les codes, lois et règlements
  consolidés (par opposition aux fonds JORF pour le Journal officiel brut, JADE pour la
  jurisprudence administrative, CASS pour la Cour de cassation, etc.).
- `global` : Stock complet (instantané intégral de toute la base à une date donnée),
  par opposition aux archives incrémentales quotidiennes (inc ou maj) qui ne
  contiennent que les modifications du jour.
- `20261108-140000` : Horodatage exact de génération de l'instantané au format
  `AAAAMMJJ-HHMMSS`, soit le 8 novembre 2026 à 14h00m00s.

### Structure interne et sharding sur disque

L'extraction complète représente 27 Go répartis sur 5 881 106 fichiers. Pour éviter
d'avoir des centaines de milliers de fichiers dans un même répertoire (ce qui dégrade
fortement les performances des systèmes de fichiers), la DILA applique un découpage par
paires de chiffres (sharding) sur les 10 chiffres des identifiants techniques :

- `LEGITEXT000006070158` → sous-dossiers `00/00/06/07/01/` → dossier final
  `LEGITEXT000006070158/`.

Chemin exact du CESEDA en vigueur (avec continuation de ligne shell)

```sh
legi/global/code_et_TNC_en_vigueur/code_en_vigueur/\
LEGI/TEXT/00/00/06/07/01/LEGITEXT000006070158/
```

### Rôle des trois niveaux XML internes

- `texte/struct/LEGITEXT000006070158.xml` (`<TEXTELR>`) : Fiche racine du code
  contenant ses métadonnées globales, son historique de modifications
  (`DERNIERE_MODIFICATION`) et la liste des versions à venir (`VERSIONS_A_VENIR`).
- `section_ta/` (`LEGISCTA...`, balise `<SECTION_TA>`) : Nœuds du sommaire (Livres,
  Titres, Chapitres, Sections). Chaque fichier porte son titre (`<TITRE_TA>`), son
  contexte hiérarchique (`<CONTEXTE><TEXTE>...<TITRE_TM>`) et la liste de ses enfants
  (`<LIEN_SECTION_TA>` et `<LIEN_ART>`).
- `article/` (`LEGIARTI...`, balise `<ARTICLE>`) : Contenu unitaire d'un article avec
  son numéro (`<NUM>`), son état juridique (`<ETAT>` : `VIGUEUR`, `ABROGE`, `MODIFIE`,
  `PERIME`, etc.), ses dates d'effet (`<DATE_DEBUT>`, `<DATE_FIN>`) et son texte balisé
  en HTML (`<BLOC_TEXTUEL><CONTENU>`).

## 3. Problèmes rencontrés sur PISTE (piste.gouv.fr)

La voie privilégiée initialement (extraction directe en JSON via l'API Légifrance sur
PISTE) a dû être abandonnée en raison de deux blocages successifs sur le portail :

### 1. Bouton « Subscribe » désactivé et absence de demande d'accès

Dans l'interface d'administration de l'application sur PISTE, la case/bouton Subscribe
face à l'API Légifrance était grisée, et la colonne Subject to validation ne proposait
aucun lien Request access. Ce blocage s'explique par une contrainte de workflow de
PISTE : l'utilisateur doit d'abord valider les Conditions Générales d'Utilisation
propres à chaque API dans son profil (Consentement CGU API) et, en environnement
Production, être rattaché à une organisation validée.

### 2. Défaillance du service d'authentification (SSO / OAuth)

Lors des tentatives de validation du profil et d'accès aux clés OAuth, le portail a
subi une instabilité serveur sévère : première connexion acceptée, suivie d'une
déconnexion immédiate (`unlogged`), puis d'un délai d'expiration (`login timeout`), et
enfin d'un rejet systématique des identifiants (`incorrect login` — typique d'une
saturation du fournisseur d'identité ou d'un verrouillage temporaire post-timeout).

## 4. Historique chronologique des actions et choix techniques

### 1. Décompression complète de l'archive (`tar -xzvf`)

L'archive `Freemium_legi_global_20261108-140000.tar.gz` a été extraite intégralement
dans `/data/spl`. Le diagnostic système (`du -sh legi` en 16m49s et
`find legi/ | wc -l` en 24m14s) a révélé l'ampleur réelle du dépôt : 27 Go et 5 881 106
fichiers.

### 2. Contournement de la protection PEP 668 sous Debian 12

L'installation directe via `pip` au niveau système a déclenché l'erreur
`externally-managed-environment` propre à Debian Bookworm. Résolution propre par
création d'un environnement virtuel isolé (`python3 -m venv venv`) et installation
locale de `duckdb` (2.0.1) et `pandas` (3.1.2).

### 3. Arbitrage sur les outils de parsing (`legi.py` vs script ciblé)

- `legi.py` a été écarté pour ce besoin ponctuel car il ingère l'intégralité des 73
  codes et textes non codifiés dans SQLite (traitement de 30 minutes à plus d'une
  heure).
- Une première version du script Python utilisant `glob.glob(..., recursive=True)`
  depuis la racine `legi/` a été stoppée car elle parcourait inutilement les 5,88
  millions de fichiers.

### 4. Résolution de l'arborescence exacte de l'archive

Deux hypothèses de structure ont été testées et corrigées par inspection directe du
système de fichiers (`ls -d`) et de l'en-tête XML (`head -n 35`) :

- Le chemin des codes en vigueur suit l’arborescence indiquée en section 2, au lieu de
  `code_et_TNC/code/...`
- Contrairement à certaines variantes de distribution où les sections et articles sont
  stockés dans des dossiers frères (`SCTA/` et `ARTI/`), cette archive embarque
  directement `section_ta/` et `article/` à l'intérieur du dossier
  `LEGITEXT000006070158/`.

### 5. Logique du pipeline final Python + DuckDB

Le script final opère en mémoire en moins de 2 secondes en ciblant uniquement le
répertoire du CESEDA :

- **Passe 1 (Sections)** : Lecture de tous les XML de `section_ta/` pour construire un
  dictionnaire associant chaque `LEGISCTA...` à son titre (`TITRE_TA`) et à son parent
  direct (`TITRE_TM[-2]`), permettant de reconstituer le fil d'Ariane complet
  (`Livre > Titre > Chapitre > Section`).
- **Passe 2 (Articles)** : Parcours de `article/`, filtrage strict sur
  `<ETAT> == "VIGUEUR"`, extraction des métadonnées (`id`, `numero`, `date_debut`),
  rattachement au fil d'Ariane de la section parente (`TITRE_TM[-1]`), et nettoyage des
  balises HTML internes du `<CONTENU>` via `itertext()`.
- **Passe 3 (Export SQL DuckDB)** : Chargement de la liste d'articles dans un
  DataFrame Pandas et exécution via DuckDB de deux exports natifs : `ceseda.json`
  (tableau JSON propre trié par numéro d'article) et `ceseda.parquet` (format
  colonnaire compressé directement réutilisable pour des requêtes analytiques
  instantanées).

### Pistes proposées par Gemini

- Trier les articles dans l’ordre exact du sommaire plutôt qu’alphabétiquement.
- Conserver les versions à venir présentes dans l’archive.
