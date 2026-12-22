# ChatGPT — premier deck : livre IV, titre II (les deux parties).
# Délimiter les chiffres romains : Titre II ne doit pas inclure Titre III.
map(select((.chemin[1] // "" | test("^Livre IV\\s*:"))
       and (.chemin[2] // "" | test("^Titre II\\s*:"))))
