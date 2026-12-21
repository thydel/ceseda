# ChatGPT — projection des articles évalués, sans texte/HTML brut.
def has_score: has("importance") or has("frequence") or has("danger");
def all_scores: has("importance") and has("frequence") and has("danger");

if length != 2498 then error("corpus incomplet") else . end
| [ .[]
    | select(.local | has_score)
    | if (.local | all_scores) and (.id | test("^LEGIARTI[0-9]{12}$"))
      then del(.html, .nota, .local.texte, .local.nota_texte)
      | .local.legifrance_url = ("https://www.legifrance.gouv.fr/codes/article_lc/" + .id)
      else error("triplet ou identifiant invalide : " + .id)
      end
  ]
| if length == 1136 and map({id, numero}) == $manifest[0]
  then .
  else error("projection P2 non conforme au manifeste")
  end
