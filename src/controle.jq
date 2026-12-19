# ChatGPT — contrôler sans modifier les articles.
def effectifs: group_by(.) | map({valeur: .[0], nombre: length});
if type != "array" or length == 0 then error("Corpus absent ou vide") else . end
| {
    articles: length,
    numeros_absents: map(select((.numero // "") | tostring | test("^\\s*$"))) | length,
    doublons: (group_by(.numero) | map(select(length > 1) | {numero: .[0].numero, ids: map(.id)})),
    etats: (map(.etat) | effectifs),
    fins: (map(.date_fin) | effectifs),
    hors_periode: map(select((.date_debut // "") > $jour or
      ((.date_fin // "") != "" and .date_fin <= $jour)) | .numero)
  }
