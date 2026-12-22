# ChatGPT — deux champs texte, CSV UTF-8 à virgules pour Anki Basic.
def score: if . == null then "indéterminée" else tostring end;

# Refuser le deck obsolète qui incluait le titre III.
if length == 0 or any(.[]; (.recto.chemin[1] | startswith("Livre IV :") | not)
                        or (.recto.chemin[2] | startswith("Titre II :") | not))
then error("deck absent ou périmètre incorrect : régénérer le JSON")
else .[] end
| [
    ([.recto.numero] + .recto.chemin[3:] | join("\n")),
    (.verso | [
      .resume,
      "Importance : \(.importance | score) | Danger : \(.danger | score) | Fréquence : \(.frequence | score)",
      .legifrance_url
    ] | join("\n"))
  ]
| @csv
