# CESEDA — Journal de travail

**Sommaire**

- [Réorganisation](#réorganisation)
- [Protocole d'enrichissement](#protocole-denrichissement)
- [Priorité de traitement et justification des classements](#priorité-de-traitement-et-justification-des-classements)
- [Reprise du 20 décembre 2026 — Codex](#reprise-du-20-décembre-2026--codex)
- [Politique de traitement par enrichissement — 20 décembre 2026](#politique-de-traitement-par-enrichissement--20-décembre-2026)
- [Calibration des tâches Codex](#calibration-des-tâches-codex)
- [Pilote resume-001 du 20 décembre 2026 — Codex](#pilote-resume-001-du-20-décembre-2026--codex)
- [Resume-002 du 20 décembre 2026 — Codex](#resume-002-du-20-décembre-2026--codex)
- [Resume-003 du 20 décembre 2026 — Codex](#resume-003-du-20-décembre-2026--codex)
- [Resume-004 du 20 décembre 2026 — Codex](#resume-004-du-20-décembre-2026--codex)
- [Resume-005 du 20 décembre 2026 — Codex](#resume-005-du-20-décembre-2026--codex)
- [Préparation du premier deck par priorité](#préparation-du-premier-deck-par-priorité)
- [Resume-006 du 21 décembre 2026 — Codex](#resume-006-du-21-décembre-2026--codex)
- [Resume-007 du 21 décembre 2026 — Codex](#resume-007-du-21-décembre-2026--codex)
- [Resume-008 du 21 décembre 2026 — Codex](#resume-008-du-21-décembre-2026--codex)
- [Resume-009 du 21 décembre 2026 — Codex](#resume-009-du-21-décembre-2026--codex)
- [Resume-010 du 21 décembre 2026 — Codex](#resume-010-du-21-décembre-2026--codex)
- [Resume-011 du 21 décembre 2026 — Codex](#resume-011-du-21-décembre-2026--codex)
- [Resume-012 du 21 décembre 2026 — Codex](#resume-012-du-21-décembre-2026--codex)
- [Merge-001 du 21 décembre 2026 — Codex](#merge-001-du-21-décembre-2026--codex)
- [Eval-importance-001 du 21 décembre 2026 — Codex](#eval-importance-001-du-21-décembre-2026--codex)

## Réorganisation

19 décembre 2026 — Notes de ChatGPT d’après les choix de Thierry.

### Première étape — rangement du dépôt

- `src/` contient `ceseda.sql`, `textualize.py`, `compare-text.py` et l’ancien
  Makefile renommé `fetch-tar.mk`. Le contenu des quatre fichiers est inchangé.
- `data/` contient le [PDF de référence](data/LEGITEXT000006070158.pdf).
- `out/` contient [son extraction texte](out/LEGITEXT000006070158.txt).
- `tmp/` est réservé aux intermédiaires. Git ignore les fichiers de travail.
- `attic/` conserve `gemini.md`, `legi.py`, `ceseda.json` et `ceseda.parquet`.
  La copie `ceseda-jq.json` a été retirée. Elle reste dans l’historique Git.

### Deux contextes indépendants

Exporter une fois par shell deux chemins absolus. Remplacer les exemples par
les chemins locaux. `CESEDA_REPO` désigne le dossier du projet contenant ce
journal. `LEGI_WORK` désigne le dossier contenant `legi.sqlite`. Les deux
peuvent se trouver sur des disques différents.

```sh
export CESEDA_REPO=/chemin/vers/4llm/2026-12-17-ceseda
export LEGI_WORK=/autre/disque/legi
```

### Produire le CESEDA depuis la base existante

Prérequis : GNU Make, Bash, GNU coreutils, sqlite3, jq et Python 3.
Le dossier de travail doit exister et contenir `legi.sqlite`. Les archives
et Legilibre ne sont pas nécessaires pour cette étape.

```sh
cd "$CESEDA_REPO" && make install
cd "$LEGI_WORK" && ./cmd/legi.mk
```

Le Makefile de tête crée `cmd/` et utilise `install -C` pour éviter les copies
inutiles. Il installe `ceseda.sql`, `textualize.py`, `fetch-tar.mk`, `controle.jq` et `legi.mk`.
Le script de comparaison reste dans le dépôt. Code et commandes de ChatGPT.

Depuis le dossier de travail, `./cmd/legi.mk` équivaut à
`make -f cmd/legi.mk texte`. Les cibles se succèdent dans cet ordre.

1. `extraction` produit `out/ceseda-sql.json` avec SQLite en lecture seule.
2. `structure` produit `out/ceseda-sql-structure.json` en décodant `chemin`
   avec jq pour obtenir un tableau.
3. `texte` produit `out/ceseda-text.json` avec `local.texte` et
   `local.nota_texte`. C’est la cible par défaut.

Le 15 décembre 2026 servait à comparer le code au PDF. Désormais, SQLite
sélectionne les versions en vigueur au jour local de l’extraction parmi celles
présentes dans la base. Make renouvelle l’extraction au changement de jour.
Cela ne télécharge aucune mise à jour. Pour vérifier le résultat et le dernier
import depuis le dossier de travail :

```sh
jq length out/ceseda-text.json
sqlite3 -readonly legi.sqlite "SELECT value FROM db_meta WHERE key='last_update'"
```

### Installation de Legilibre et premier import — reconstitution a posteriori

Étapes déjà réalisées sous Debian 12, résumées d’après le journal précédent.
Commandes adaptées aux chemins actuels, sans nouvelle exécution. Ne pas les
relancer pour produire le CESEDA depuis la base existante.

```sh
sudo apt install git python3-venv python3-dev build-essential libarchive13 hunspell hunspell-fr libhunspell-dev sqlite3
cd "$LEGI_WORK" && git clone https://github.com/Legilibre/legi.py.git
cd "$LEGI_WORK/legi.py"
git checkout 3f29cf3640a6f837fdd83f7ab6d5661aac1d470d
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m legi.tar2sqlite --help
```

Premier import depuis les archives déjà présentes dans `tar/`. Cette commande
écrit dans la base et peut la reconstruire lors d’un changement de stock.

```sh
cd "$LEGI_WORK/legi.py" && .venv/bin/python -u -m legi.tar2sqlite ../legi.sqlite ../tar
```

Le 18 décembre 2026, le premier import a produit 150 628 textes en 3 h 52 min 46 s.
Le repère relevé était `last_update = 20261217-214803`.

### Contrôler et exporter le JSON intégral

Après `make install`, avec les deux variables définies, lancer au choix :

```sh
cd "$LEGI_WORK" && ./cmd/legi.mk controle
cd "$LEGI_WORK" && ./cmd/legi.mk export
```

La cible `export` inclut le contrôle. Elle copie le fichier complet dans
`$CESEDA_REPO/out/ceseda-text.json` sans commit. Les anomalies sont signalées
sans filtrage. Vérifier que `numeros_absents` vaut zéro et `doublons` est vide
avant d’utiliser `numero` comme clé pour cette extraction. Le SQL applique
un intervalle de validité dont la date de fin est exclue.

Pour la territorialité, conserver `chemin`, `numero`, `local.texte` et
`local.nota_texte` selon `src/ceseda-prompt.yaml`. Garder `id` pour la jointure.

### Opérations indépendantes

Depuis le projet, `make txt` extrait le texte du PDF avec `pdftotext`
(paquet poppler-utils). Le [PDF Légifrance][pdf] se récupère manuellement
avec un navigateur. Le téléchargement automatisé a renvoyé une erreur 403.
Après export du JSON complet, utiliser `src/compare-text.py` dans le projet
et placer les projections dans `tmp/`.

Après installation, télécharger les archives uniquement sur demande.

```sh
cd "$LEGI_WORK" && make -f cmd/fetch-tar.mk fetch
```

Traiter la reconstruction de SQLite séparément. À terme, documenter dans
`HOWTO.md` la séquence testée depuis un clone propre.

[pdf]: https://www.legifrance.gouv.fr/download/file/pdf/LEGITEXT000006070158.pdf/LEGI

## Protocole d'enrichissement

Les enrichissements de `local` sont décrits dans
[ceseda-prompt.yaml](src/ceseda-prompt.yaml). Une entrée limitée à `id` et
`description` identifie une tâche à préparer, pas une consigne exécutable.

### Préparer une entrée

- `id` : nom du nouveau champ dans `local` ; `description` : objectif
  pédagogique et sens du champ.
- `key` : clé de jointure, `id` (identifiant LEGIARTI de la version).
- `input` : gabarit de projection du JSON d'entrée, limité aux champs
  nécessaires ; les feuilles `null` désignent les champs à conserver.
- `output` : gabarit d'une réponse par article, comprenant `id`, `numero`
  et le nouveau champ dans `local`.
- `values` : valeurs autorisées pour chaque nouveau champ, lorsqu'il a
  un domaine discret.
- `file` : chemin du JSON produit, normalement `out/<id>.json`.
- `result` : chemin du bilan, normalement `md/<id>.md`.
- `prompt` : consigne autonome, critères de décision, traitement des cas
  ambigus et forme attendue de la réponse.

Les chemins du YAML sont relatifs à la racine du projet. Les gabarits
de projection ne sont pas des JSON Schema formels.

### Exécuter et contrôler

1. Vérifier la clé et projeter uniquement les champs du schéma `input`
   (par exemple avec jq), sans transmettre inutilement l'intégralité
   du corpus au modèle.
2. Appliquer la consigne aux articles. Privilégier un calcul déterministe
   lorsque le champ peut en être déduit ; si un classement combine calcul
   et examen sémantique, distinguer les deux méthodes.
3. Produire un tableau JSON conforme à `output`, sans recopier les textes.
   Formater le JSON avec jq pour faciliter sa lecture.
4. Contrôler l'unicité des clés, la correspondance des couples
   `id` / `numero`, la couverture attendue, les valeurs autorisées et
   les cas non résolus. Conserver l'ordre du corpus dans la sortie.
5. Écrire le bilan dans `md/` : versions des entrées et de la consigne
   (blobs ou commits Git), méthode effectivement employée, effectifs,
   contrôles, cas ambigus et limites. Ajouter un lien dans le journal.
6. Conserver le corpus source intact. La fusion des enrichissements sur
   `id` dans `local` fera l'objet d'une étape distincte.

### Enrichissements réalisés

- [Territorialité](md/territorialite.md) — bilan et contrôles du
  classement des 2 498 articles.

- [Type d'article](md/type.md) — classification déterministe des 2 498 articles ;
  préfixes officiels conservés selon le choix de Thierry.

### Enrichissements sémantiques

- Importance et fréquence : deux champs indépendants dans le YAML.
  La fréquence est une hypothèse qualitative issue de l'analyse juridique
  et sémantique du texte, pas une statistique de dossiers de permanence.
  L'importance s'évalue si la situation se présente ; le danger caractérise
  les effets défavorables possibles. La priorité de sélection du deck
  sera définie séparément, après enrichissement et examen des résultats.

- [Importance pédagogique — lot partiel](md/importance.md) : 158/2498 articles, sortie
  intermédiaire `out/importance-partiel.json` ; reste à traiter.

- [Fréquence présumée — lot partiel](md/frequence.md) : 158/2498 articles, sortie
  intermédiaire `out/frequence-partiel.json` ; reste à traiter.

- [Danger — lot partiel](md/danger.md) : 158/2498 articles, sortie
  intermédiaire `out/danger-partiel.json` ; reste à traiter.

- [Résumé — lot partiel](md/resume.md) : 158/2498 articles, sortie
  intermédiaire `out/resume-partiel.json` ; reste à traiter.

## Priorité de traitement et justification des classements

20 décembre 2026 — Synthèse de la discussion entre Thierry et ChatGPT.
**Plan validé par Thierry jusqu’aux contrôles des sorties séparées.**

### Comment les 158 articles ont été choisis

Pour tester les consignes, ChatGPT a choisi des chapitres jugés a priori utiles
aux intervenants de la Cimade. Le choix portait sur les démarches de séjour
(L411 à L414), la vie privée et familiale et les protections (L423 et L425),
l'admission exceptionnelle au séjour (L435), le maintien pendant la demande
d'asile (L541 et L542) et l'éloignement (L611 à L614). Il incluait aussi des
dispositions réglementaires associées (R/D431, R435, R613 et R614).
Le [bilan du résumé](md/resume.md) détaille ce périmètre.

Ce choix thématique a implicitement donné la priorité à certains chapitres.
Les 158 articles ont ensuite été lus individuellement pour les quatre
enrichissements sémantiques. Le lot ne représente donc pas la distribution
du code. On ne peut en déduire ni que chacun de ces articles est prioritaire,
ni que les 2 340 autres le sont moins.

### Deux axes pour décrire un enrichissement

La **méthode** indique si une règle suffit à produire le résultat ou si une
interprétation est nécessaire. La **portée** indique si le résultat décrit
l'article pris isolément ou le situe sur une échelle commune aux articles.

| Enrichissement | Méthode | Portée |
| --- | --- | --- |
| Type | Déterministe | Intrinsèque |
| Résumé | Interprétative | Intrinsèque |
| Priorité de traitement | Interprétative | Comparative |
| Importance pédagogique | Interprétative | Comparative |
| Fréquence présumée | Interprétative | Comparative |
| Danger | Interprétative | Comparative |

Le résumé demande de choisir ce qu'on retient du texte sans avoir à situer
l'article par rapport aux autres. Pour les classements, une même valeur doit
avoir le même sens d'un lot à l'autre. Il faudra en vérifier la cohérence.

### Dans quel ordre traiter les articles ?

La priorité initiale sert à constituer les lots de travail. Elle répond à
une question pratique. De quels textes les intervenants de la Cimade ont-ils
besoin en premier pour comprendre une situation et orienter une démarche ?

- **2 — prioritaire**. Traiter dès le premier lot les textes qui permettent
  de repérer une démarche, un droit ou une décision à examiner en premier.
- **1 — secondaire**. Traiter ensuite les textes qui précisent les conditions
  ou les modalités d'une démarche déjà identifiée.
- **0 — différé**. Réserver pour un lot ultérieur les précisions spécialisées
  dont l'examen peut attendre. Un zéro ne signifie pas que le texte est inutile.

Cette première appréciation doit pouvoir se faire avant les autres classements.
Elle pourra être révisée après enrichissement. La sélection des articles pour
le diaporama reste une décision distincte.

### Plan d’action

1. Réordonner [les consignes](src/ceseda-prompt.yaml) selon le tableau,
   renseigner la méthode et la portée de chaque entrée et définir les trois
   niveaux de priorité avec des exemples pour les cas limites.
2. Pour chaque critère comparatif, remplacer la note seule par deux champs,
   `valeur` et `justification` sous le nom du critère. On lit par exemple
   `.local.danger.valeur` et `.local.danger.justification`. Conserver les échelles de 0 à 5 pour
   l'importance, la fréquence et le danger. Exiger une phrase courte, même
   pour zéro, reliant un élément précis de l'article au niveau retenu.
   Adapter les contrôles et préserver les sorties initiales pour comparaison.
3. Produire `out/priorite.json` avec une entrée par article du corpus,
   identifiée par `id`, avec la valeur et la justification de la priorité.
   Évaluer les 2 498 articles sans utiliser l'appartenance au lot initial
   comme critère. Comparer les prioritaires aux 158 articles et examiner
   les écarts dans les deux sens.
4. Couvrir les **2 498 articles pour chaque enrichissement**, y compris le
   résumé. Conserver les types déjà vérifiés, reprendre les notes des 158
   articles pour les justifier et signaler les révisions. La priorité peut
   déterminer l'ordre des lots. Même les articles différés seront traités.
5. Avant la fusion, vérifier que chaque fichier contient exactement une entrée
   pour chaque `id` de `out/ceseda-text.json`, sans identifiant supplémentaire.
   Contrôler les valeurs, les justifications et les résumés. Distinguer une
   valeur absente d'un zéro. **Arrêt avant la fusion.**

### Étapes ultérieures, hors de cette exécution

6. Fusionner par `id` dans un nouveau JSON intégral en conservant la source.
   Comparer les cas similaires et réexaminer les priorités.
7. Filtrer uniquement lors de la production du diaporama. Par exemple,
   extraire les articles de priorité 2 pour une première version. D'autres
   sélections resteront possibles sans relancer les enrichissements.

## Reprise du 20 décembre 2026 — Codex

Le contrôle du corpus au 20 décembre donne 2 498 identifiants et numéros
uniques, aucun article hors période, dont 32 abrogations différées dans
le corpus. Les deux sorties existantes respectent les couples, l’ordre,
les structures et les domaines attendus. Les préfixes recalculés concordent.
Les effectifs territoriaux concordent avec le bilan, y compris les neuf
cas à vérifier, sans nouvelle expertise territoriale exhaustive.

[Priorité en cours](md/priorite.md) — 49 décisions sauvegardées sur 2 498.
Reprendre à L151-1 par identifiant. Les fichiers historiques restent intacts.

### Livre I législatif — Codex, priorité partielle

Ajout de 17 articles, soit 66 sur 2 498 après contrôle des couples, de
l’ordre, des valeurs et des justifications. L157-1 mentionne L121-18,
absent du corpus, sans extrapolation de son contenu. Reprendre à L200-1.

### Livres II et III législatifs — Codex

Points contrôlés à 78, 98, 115, 130, 150, 166, 187, 205, 219, 232, 235 et
241 articles sur 2 498. Vérification des deux blobs, relecture intégrale
du fichier après chaque ajout, ordre et couples identiques au préfixe du
corpus, schéma strict et justification présente. Les textes voisins L365-2,
L366-1 et L366-2 ont été lus par comparaison avec les versions précédentes.

Les tableaux L362-1 et L363-1 indiquent une application de plein droit de
L352-4 sous réserve des adaptations. L362-2 et L363-2 en indiquent
l’abrogation locale. Vérifier la voie de recours sans en déduire une absence
de recours. L263-1 renvoie au chapitre I du titre IV alors que les mesures
citées figurent au titre V. Aucun renvoi corrigé dans la source.

### Livre IV législatif — Codex

Points contrôlés à 260, 276, 290, 306, 318, 335, 350, 372, 387, 402, 420,
439, 460, 473, 482, 489 et 499 sur 2 498. Même contrôle cumulatif et lecture
comparée des tableaux et adaptations voisins. L433-3 tient compte de la note
écartant le deuxième alinéa. L435-4 tient compte du terme du 31 décembre 2026.
Le tableau L443-1 répète L436-9. L441-6 et L441-7 citent L414-1-1 absent
du corpus. Les renvois restent inchangés. Suite à L510-1.

### Priorité, fin du livre V — Codex

Points contrôlés à 520, 539, 554, 573, 592, 609, 623, 642, 661, 680, 700,
711 et 725 sur 2 498. Au dernier point, 463 notes 2, 207 notes 1 et 55 notes 0.
Les adaptations territoriales ont été comparées mot à mot, y compris les notas.
L542-1 renvoie à un délai absent du texte fourni de L532-1, dont la nouvelle
rédaction vise les demandes introduites à compter du 12 juin 2026. Aucun délai
déduit de ce seul renvoi. L591-4 et L591-5 citent L542-7 absent du corpus.
Reprise au livre VI par L610-1. Identifiants et versions dans md/priorite.md.

### Priorité, début du livre VI — Codex

Points validés à 731, 739, 744 et 750 sur 2 498. Les 25 premières dispositions
du livre VI ont reçu 2 pour leur effet sur le diagnostic initial des mesures,
les garanties immédiates ou les possibilités de contestation et d’abrogation.
Au total 488 notes 2, 207 notes 1 et 55 notes 0. Dernier article L613-8,
reprise à L613-9 (`LEGIARTI000049044515`), 1 748 articles restants.

### Priorité, fin du livre VI — Codex

Points contrôlés à 761, 772, 780, 795 et 810 sur 2 498. Les 85 articles du
livre VI comptent 75 notes 2, 8 notes 1 et 2 notes 0. Le choix du recours
selon la contrainte relève du premier entretien (L614-2), la représentation
devant la commission après cinq ans de la préparation du dossier (L632-4).
Les tableaux L652-1 et L653-1 se lisent sous réserve des exceptions expresses
de L652-3 et L653-3. Plusieurs adaptations citent L614-11 absent du corpus.
Reprise à L700-1, identifiants et versions dans md/priorite.md.

### Priorité, fin du livre VII — Codex

Points contrôlés à 822, 837, 844, 859, 868, 877, 887, 893, 901, 909, 919,
930, 939, 946, 955, 965, 978, 994 et 1 004 sur 2 498. Vérification des
couples, de l’ordre, des valeurs et des justifications à chaque écriture.
Les délais de saisine sont distingués des délais pour statuer (L741-10,
L743-4, L764-2). La suspension a des effets différents sur la rétention
selon L752-12 et L753-11. Les bornes « L. 752- » et « L. 753- » du tableau
L763-1 sont incomplètes et n’ont pas été extrapolées. L761-8 vise à L743-16
des termes absents de sa rédaction fournie. Reprise à L810-1.

### Priorité, fin du livre VIII — Codex

Points contrôlés à 1 012, 1 021, 1 031, 1 041, 1 055, 1 066, 1 078, 1 097
et 1 110 sur 2 498. Les 106 articles du livre VIII se répartissent entre
53 notes 2, 39 notes 1 et 14 notes 0. La contestation sous 48 heures
d’une destruction est prioritaire dans chacune des collectivités visées.
Les amendes propres aux transporteurs relèvent du suivi spécialisé.
L824-1 porte « trois d'emprisonnement » sans unité. La justification retient
la peine complémentaire explicite. Reprise à L900-1.

### Priorité, partie législative complète — Codex

Points contrôlés à 1 119 et 1 131. Les 1 131 articles législatifs du corpus
ont une note (735 prioritaires, 313 secondaires, 83 différés). L911-1 et
L921-2 renvoient au décret pour la saisine. Les délais de jugement ne leur
ont pas été substitués. Les 1 367 articles réglementaires commencent par
D110-1. Comparaison historique réservée à la fin de la couverture.

### Priorité, livre I réglementaire — Codex

Points contrôlés à 1 144, 1 154, 1 170, 1 180, 1 193, 1 206, 1 212, 1 221,
1 227, 1 236, 1 246, 1 249, 1 258, 1 264, 1 271, 1 276, 1 287 et 1 302.
Les 171 articles incluent des compétences utiles dès l’accueil (R121-35),
des modalités de rectification (R142-24) et des habilitations internes
(R142-28). R152-1 et R153-1 comportent « R. 42-42 ». R154-2, R155-2 et
R156-2 évoquent une annexe 7 pour R142-44 qui renvoie à l’annexe 6.
Aucune correction du corpus. Suite à R210-1.

### Priorité, livre II réglementaire — Codex

Points contrôlés à 1 311, 1 321, 1 333, 1 344 et 1 361. Sur les 59 articles
du livre, 35 prioritaires et 24 secondaires. R233-15 comporte un délai de
dépôt déterminant, contrairement aux simples listes de pièces de R233-13.
R286-2 cite R223-4, absent du corpus. Suite à R311-1.

### Priorité, livre III réglementaire — Codex

Points contrôlés à 1 375, 1 387, 1 399, 1 408, 1 419, 1 431, 1 444, 1 460,
1 473, 1 492 et 1 509. Le dernier lot inclut les trois premiers articles
du livre IV. R342-9 et R342-22 ont le même texte et la même priorité.
Le délai d’appel de R342-10 est adapté à quatre jours par R364-4, R365-4
et R366-4. Plusieurs renvois à R351-1 et R351-3 sont sans texte correspondant
dans le corpus. Reprise à R412-3.

### Priorité, livre IV réglementaire en cours — Codex

Points contrôlés à 1 519, 1 528, 1 538, 1 548, 1 558, 1 567, 1 578,
1 591, 1 603, 1 615, 1 627, 1 639, 1 651, 1 662, 1 674, 1 686, 1 696,
1 704 et 1 717 sur 2 498. À ce stade, 956 prioritaires, 546 secondaires
et 215 différés. R421-43 donne un délai de notification, R432-2 distingue
la notification du rejet implicite. R431-6 et R431-15-1 renvoient à un 4°
de R431-5 alors que le texte fourni ne numérote que trois cas et traite
séparément la perte de nationalité. Aucun renvoi corrigé par supposition.
Suite à R432-6.

### Priorité, fin du livre IV réglementaire — Codex

Points contrôlés à 1 730, 1 743, 1 757, 1 770, 1 782, 1 791, 1 802 et 1 809.
Les avis tacites de R434-23 et R434-24 ont des effets différents. Les variantes
territoriales ont été confrontées mot à mot, notamment les délais de R445-4
et R446-4. R442-2 répète des lignes sur R431-11 à R431-15 et cite R436-43.
R445-3 cite R426-58 et R446-3 cite R426-36, sans article correspondant dans
le corpus. Reprise à R510-1.

### Priorité, livre V réglementaire — Codex

Points contrôlés à 1 819, 1 829, 1 841, 1 851, 1 860, 1 870, 1 882, 1 894,
1 906, 1 918, 1 929, 1 941, 1 954, 1 966, 1 978, 1 990, 2 001, 2 013,
2 026, 2 039, 2 051, 2 063, 2 076, 2 088, 2 107 et 2 126 sur 2 498.
R532-10 distingue un mois et dix jours selon la décision. Les notes de
juin 2026 distinguent présentation, enregistrement et introduction. Les
régimes conditionnels de R591-4, R591-7 et R591-11 sont distingués du texte
mahorais R591-12-1. D591-9 vise l’annexe 7 alors que D553-10 vise l’annexe 8.
R552-11 cite R521-23 et D553-24 cite R573-2, absents du corpus.

### Priorité, fin des articles numérotés — Codex

Le point à 2 137 termine le livre V avec R597-1 à R597-3 et commence le VI.
Contrôles suivants à 2 149, 2 161, 2 173, 2 186, 2 198, 2 205, 2 217,
2 229, 2 241, 2 253, 2 265, 2 277, 2 289, 2 301, 2 314, 2 327, 2 339,
2 351, 2 364, 2 376, 2 392, 2 404, 2 418, 2 436, 2 449, 2 461, 2 474
et 2 485. Restent les treize annexes. Les adaptations de R742-1 dans le
Pacifique visent des rédactions différentes du texte général fourni.
Les renvois à R822-2 à R822-5 ne trouvent pas de texte correspondant.
Le libellé de fin du bilan était resté à R421-21 B à cause de l’espace
dans le numéro. Correction à R931-5 et adaptation du contrôle de reprise.
Les couples et le prochain identifiant étaient à jour dans les contrôles.

### Priorité achevée le 20 décembre 2026 — Codex

Points contrôlés à 2 487, 2 495 puis 2 498 articles. Le fichier
`out/priorite.json` et le dernier point de reprise sont identiques.
Le [bilan](md/priorite.md) détaille les sources, les limites de lecture
de l’annexe 10 et les précisions apportées à R523-8 et R922-17.
Contrôles des couples ordonnés, de l’unicité, de la structure, des valeurs
et des justifications après relecture du JSON formaté avec jq.

Sur 1 287 prioritaires, 134 appartiennent au premier lot et 1 153
s’y ajoutent. Les 24 autres articles historiques comptent 23 secondaires
et un différé. Les fichiers partiels sont conservés. Restent importance,
fréquence, danger et résumé. Aucun commit à la demande de Thierry.

## Politique de traitement par enrichissement — 20 décembre 2026

Retour d'expérience : [transcription Codex](spl/codex-2026-12-20-16:28.txt),
commits 68e169f et 66a6674. La priorité est complète (2 498 articles).
Les deux dernières exécutions ont duré 13 min 33 s et 34 min 30 s, avec
trois compactages de contexte et une reprise effective. Thierry signale
que le dernier round a atteint la limite d'utilisation sur cinq heures
et consommé environ 200 crédits. Ce coût observé ne constitue pas un tarif
ni une estimation fiable pour les autres critères.

Nouvelle unité de travail : un enrichissement complet, puis arrêt pour
inspection. Les lots restent internes, avec checkpoints validés et reprise
par id. Limiter les relectures et les contrôles redondants ; conserver les
contrôles globaux à la fin. Pas de git add, commit ou push sans autorisation.
Les instructions révisées figurent dans AGENTS.md. Aucun changement du YAML.

### Prompt Codex — importance

```text
Read the applicable AGENTS.md files. Execute only the importance enrichment
on all 2,498 articles, using the importance entry in src/ceseda-prompt.yaml.
Follow the batch and checkpoint policy, continuing across batches and context
compactions. Preserve previous results and stop after the complete validated
importance output and report, or at a documented actual blocker. Do not run
git add, commit or push, and do not start another enrichment.
```

## Calibration des tâches Codex

La politique précédente est remplacée par des tâches bornées de 100
articles pour commencer, avec arrêt et mesure du quota après chaque tâche.
Voir [tasks.md](tasks.md) et [resume-001](tasks/resume-001.md).
Le résumé intrinsèque précède désormais les critères comparatifs restants.
Les artefacts de travail sont conservés dans codex/YYYY-MM-DD-<task_id>/.
Le prompt précédent sur l'importance complète est historique, non actif.

## Pilote resume-001 du 20 décembre 2026 — Codex

[Lot validé](codex/2026-12-20-resume-001/resume.json) de L110-1 à L251-5.
Sept checkpoints, 100 synthèses sur 100, 79 011 caractères en entrée,
3 min 34 s du relevé initial au contrôle de l’assemblage. Quota et crédits
non observés. Le [bilan](md/resume.md) précise les contrôles et renvois
à vérifier. Aucun recoupement avec les 158 identifiants historiques.
Arrêt avant L251-6, sans production du fichier global.

## Resume-002 du 20 décembre 2026 — Codex

[Résultat](codex/2026-12-20-resume-002/resume.json) validé de L251-6 à L343-4.
Six checkpoints, 100 synthèses, 67 743 caractères en entrée et 3 min 20 s
du premier relevé au contrôle de l’assemblage. Outil du pilote généralisé
dans [le dossier commun](codex/2026-12-20-resume/). Le [bilan](md/resume.md)
détaille les contrôles et les limites. Aucun recoupement historique.
Arrêt à 200 sur 2 498 avant L343-5. Quota final et crédits non observés.

## Resume-003 du 20 décembre 2026 — Codex

[Résultat](codex/2026-12-20-resume-003/resume.json) de L343-5 à L421-23.
Neuf checkpoints, 100 résumés validés, 122 979 caractères en entrée.
Du premier relevé au contrôle final, 4 min 06 s. Quota final et crédits
non observés. Le [bilan](md/resume.md) précise les limites territoriales
et la comparaison avec 37 résumés historiques. Arrêt à 300 sur 2 498.

## Resume-004 du 20 décembre 2026 — Codex

[Résultat](codex/2026-12-20-resume-004/resume.json) de L421-24 à L426-18.
Sept checkpoints, 100 synthèses validées, 76 753 caractères en entrée.
Du premier relevé au contrôle de couverture, 3 min 36 s. Quota final et
crédits non observés. Le [bilan](md/resume.md) documente la comparaison
avec 35 résumés historiques et les limites. Arrêt à 400 sur 2 498.

## Resume-005 du 20 décembre 2026 — Codex

[Résultat](codex/2026-12-20-resume-005/resume.json) de L426-19 à L510-1.
Onze checkpoints et 100 résumés validés en 5 min 16 s jusqu’au contrôle
du script commun, pour 169 431 caractères en entrée. Quota final et crédits
non observés. Le [bilan](md/resume.md) détaille les contrôles par jq et cmp,
les quatre comparaisons historiques et les limites des tableaux territoriaux.
Arrêt à 500 sur 2 498 avant L511-1.

## Préparation du premier deck par priorité

20 décembre 2026 — ChatGPT, d'après les choix de Thierry. On termine les
résumés sur l'ensemble du corpus, puis on traite importance, fréquence
et danger en premier lieu sur les 1 287 articles de priorité 2.
La territorialité reste un filtre de sélection du deck, pas un score.

Les cinq premiers lots ont coûté 45 points de quota cinq heures pour
515 917 caractères, sur 19 min 52 s de travail. Estimation recalibrée de
resume-006 : 36 points (contre 26 précédemment), fourchette indicative
30–50. Les fiches resume-007 à resume-012 poursuivent jusqu'au dernier
article, avec une tâche distincte pour l'annexe 10 (252 132 caractères).
Recalibrer à chaque mesure, sans lancer plusieurs tâches automatiquement.

La fiche [merge-001](tasks/merge-001.md) prépare l'assemblage et la fusion.
Le code ChatGPT [merge-local.py](src/merge-local.py) et
[enrich.mk](src/enrich.mk) valide les couples id/numero et les schémas,
interdit les collisions, garde l'ordre et produit des JSON par jq ;
aucun accès à LEGI_WORK. Le manifeste ne sera renseigné qu'après validation
de tous les résumés. Contrôles effectués : les trois sorties complètes
et les 500 résumés disponibles sont alignés avec le corpus ; quatre tests
unitaires et un essai Make sur douze articles réels (réexécution sans
travail, rejet d'un lot incomplet sans écrasement, identité des sorties
après restauration). Pas de fabrication du corpus global à ce stade.

Le [plan P2](tasks/deck-p2.md) prévoit un pilote comparatif par critère sur
100 articles, avec texte intégral et résumé, puis des fiches de production
adaptées au quota réellement mesuré. Les résultats des pilotes ne sont
pas une validation juridique. Le YAML canonique est inchangé ; les P1
et P0 restent en attente. Aucun enrichissement ni deck lancé.

## Resume-006 du 21 décembre 2026 — Codex

[Lot validé](codex/2026-12-21-resume-006/resume.json) de L511-1 à L765-3.
Les 28 checkpoints couvrent 500 articles et 411 727 caractères en entrée.
Du premier relevé au contrôle de couverture, 11 min 28 s. Quota et crédits
non observables. Le [bilan](md/resume.md) précise les contrôles, les
42 comparaisons historiques et les lacunes du tableau de Saint-Martin.
Arrêt à 1 000 sur 2 498 sans assemblage global.

## Resume-007 du 21 décembre 2026 — Codex

[Lot validé](codex/2026-12-21-resume-007/resume.json) de L766-1 à R313-17.
Les 23 checkpoints couvrent 400 articles (357 181 caractères en entrée).
Du premier relevé au contrôle final, 9 min 15 s. Quota et crédits
non observables. Le [bilan](md/resume.md) documente les contrôles,
les anomalies de référence et l'absence de recoupement historique.
Arrêt à 1 400 sur 2 498.

## Resume-008 du 21 décembre 2026 — Codex

[Lot validé](codex/2026-12-21-resume-008/resume.json) de R313-18 à R445-4.
Les 30 checkpoints couvrent 400 articles et 343 824 caractères en entrée.
Du premier relevé au contrôle final, 9 min 26 s. Quota final et crédits
non observables. Le [bilan](md/resume.md) documente les contrôles,
les 30 comparaisons historiques et les références atypiques.
Arrêt à 1 800 sur 2 498.


## Resume-009 du 21 décembre 2026 — Codex

[Lot validé](codex/2026-12-21-resume-009/resume.json) de D445-5 à R655-2.
Les 19 checkpoints couvrent 400 articles et 281 782 caractères en entrée.
Du premier relevé au contrôle final, 8 min 25 s. Quota final et crédits
non observables. Le [bilan](md/resume.md) documente les contrôles,
les dix comparaisons historiques et les références atypiques.
Arrêt à 2 200 sur 2 498.


## Resume-010 du 21 décembre 2026 — Codex

[Lot validé](codex/2026-12-21-resume-010/resume.json) de R655-3 à Annexe 9.
Les 22 checkpoints couvrent 295 articles et 259 779 caractères en entrée.
Du premier relevé au contrôle final, 6 min 40 s. Quota final et crédits
non observables. Le [bilan](md/resume.md) documente les contrôles,
les références atypiques et les limites des dix annexes.
Arrêt à 2 495 sur 2 498.


## Resume-011 du 21 décembre 2026 — Codex

[Lot validé](codex/2026-12-21-resume-011/resume.json) pour l'Annexe 10.
Lecture intégrale de 252 132 caractères de texte et note par sept
portions ; 69 rubriques examinées, un résumé de 116 mots validé.
Du premier relevé au contrôle final, 1 min. Quota final et crédits
non observables. Le [bilan](md/resume.md) documente la méthode de lecture,
les contrôles et les limites de la synthèse documentaire.
Arrêt à 2 496 sur 2 498.


## Resume-012 du 21 décembre 2026 — Codex

[Lot validé](codex/2026-12-21-resume-012/resume.json) des annexes 11 et 12.
Deux checkpoints, deux résumés validés, 15 017 caractères en entrée.
Du premier relevé au contrôle final, 19 s. Quota final et crédits
non observables. Le [bilan](md/resume.md) documente les contrôles.
Arrêt à 2 498 sur 2 498, fin des tâches de production des résumés.


## Merge-001 du 21 décembre 2026 — Codex

Les douze lots et 165 checkpoints sont validés et assemblés dans
[resume.json](out/resume.json). Le [corpus fusionné](out/ceseda-text+local.json)
contient les 2 498 articles, avec les quatre champs ajoutés et les données
source préservées. La projection P2 contient les 1 287 articles attendus.
Les tests et contrôles indépendants passent, la réexécution de Make
ne rejoue aucune recette. Les quatre fichiers historiques sont intacts.
[Provenance](codex/2026-12-21-merge-001/provenance.md) et
[bilan complet](md/resume.md). Du relevé initial au contrôle des sorties
et de la réexécution, 1 min 40 s. Quota et crédits non observés.


## Eval-importance-001 du 21 décembre 2026 — Codex

Le [manifeste P2 partagé](codex/2026-12-21-eval-p2/manifest.json) fixe les
100 articles prévus par le plan. Deux agents isolés et de configuration
identique ont évalué l'importance sur [texte](codex/2026-12-21-eval-importance-001/texte.json)
et [résumé](codex/2026-12-21-eval-importance-001/resume.json), 200 résultats
validés. Un passage texte exploratoire préalable de 100 articles est
conservé séparément, exclu de la comparaison. Accord exact : 73/99 ; à un
point près : 99/99 ; un null. Le [rapport](codex/2026-12-21-eval-importance-001/rapport.md)
documente les écarts, omissions, stress et révisions historiques, ainsi que
les durées (texte isolé 2 min 19 s, résumé 1 min 37 s entre premier
checkpoint et validation finale). Du relevé initial au contrôle final
des données, 10 min 46 s. Quota final et crédits non observés.
Arrêt après le pilote, sans production, en attente de la décision de Thierry.
