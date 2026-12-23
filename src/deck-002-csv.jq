# ChatGPT — projection P2 complète, HTML et tags Anki.
def html: @html | gsub("\r\n|\r|\n"; "<br>");
def level_tag:
  split(":")[0] | sub("\\s+$"; "") | sub(" Ier$"; " I") | gsub(" +"; "-");
def tags:
  ([.chemin[1:3][] | level_tag] | join("::")) + " " +
  (.chemin[0] | sub("^Partie "; "") | sub("\\s+$"; ""));

if length == 0 then error("projection P2 vide") else . end
| "#separator:comma", "#html:true", "#deck:ceseda", "#tags column:3",
  (.[] |
    [
      ([.numero] + .chemin[1:] | map(html) | join("<br>")),
      (.local | [
        (.resume | html),
        ("<a href=\"" + (.legifrance_url | @html) + "\">Légifrance</a>")
      ] | join("<br>")),
      tags
    ] | @csv)
