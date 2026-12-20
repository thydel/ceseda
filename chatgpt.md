# CESEDA — Journal de travail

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
