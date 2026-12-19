# PDF de référence du CESEDA

Le [PDF conservé ici](LEGITEXT000006070158.pdf) date du 15 décembre 2026.
L’URL de Légifrance ne précise pas la date de version. Vérifier la date du
document avant de remplacer la référence.

Pour récupérer le PDF, ouvrir [le lien Légifrance][pdf] dans un navigateur.
Lors de nos essais, Chrome a pu télécharger le fichier. Avec `curl` et
`wget`, le serveur a renvoyé une erreur HTTP 403 (contrôle anti-robots).

Enregistrer le fichier sous `data/LEGITEXT000006070158.pdf`, puis lancer
`make txt` depuis la racine du projet CESEDA. La commande utilise `pdftotext`
(paquet Debian `poppler-utils`) pour produire `out/LEGITEXT000006070158.txt`.

[pdf]: https://www.legifrance.gouv.fr/download/file/pdf/LEGITEXT000006070158.pdf/LEGI
