# ChatGPT — une carte par article, dans l'ordre de l'extraction.
map({
  recto: {numero, chemin},
  verso: (.local | {
    resume,
    importance: .importance.valeur,
    danger: .danger.valeur,
    frequence: .frequence.valeur,
    legifrance_url
  })
})
