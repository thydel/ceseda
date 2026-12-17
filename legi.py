import os
import glob
import xml.etree.ElementTree as ET
import duckdb
import pandas as pd

ceseda_dir = "legi/global/code_et_TNC_en_vigueur/code_en_vigueur/LEGI/TEXT/00/00/06/07/01/LEGITEXT000006070158"

# 1. Indexation rapide des sections (uniquement dans le dossier du CESEDA)
sections = {}
for path in glob.glob(os.path.join(ceseda_dir, "section_ta", "**", "*.xml"), recursive=True):
    root = ET.parse(path).getroot()
    sec_id = root.findtext("ID")
    titre = root.findtext("TITRE_TA") or ""
    parent_id = None
    titres_tm = root.findall(".//CONTEXTE/TEXTE//TITRE_TM")
    if len(titres_tm) >= 2:
        parent_id = titres_tm[-2].attrib.get("id")
    sections[sec_id] = {"titre": titre, "parent": parent_id}

def get_chemin(sec_id):
    chemin = []
    curr = sec_id
    while curr and curr in sections:
        chemin.append(sections[curr]["titre"])
        curr = sections[curr]["parent"]
    return " > ".join(reversed(chemin))

# 2. Extraction des articles en vigueur (uniquement dans le dossier du CESEDA)
articles = []
for path in glob.glob(os.path.join(ceseda_dir, "article", "**", "*.xml"), recursive=True):
    root = ET.parse(path).getroot()
    etat = root.findtext(".//META_ARTICLE/ETAT")
    if etat != "VIGUEUR":
        continue

    art_id = root.findtext(".//META_COMMUN/ID")
    num = root.findtext(".//META_ARTICLE/NUM")
    date_debut = root.findtext(".//META_ARTICLE/DATE_DEBUT")

    titres_tm = root.findall(".//CONTEXTE/TEXTE//TITRE_TM")
    sec_id = titres_tm[-1].attrib.get("id") if titres_tm else None

    contenu_el = root.find(".//BLOC_TEXTUEL/CONTENU")
    texte = "".join(contenu_el.itertext()).strip() if contenu_el is not None else ""

    articles.append({
        "id": art_id,
        "numero": num,
        "etat": etat,
        "date_debut": date_debut,
        "chemin": get_chemin(sec_id),
        "texte": texte
    })

# 3. Export via DuckDB
df = pd.DataFrame(articles)
con = duckdb.connect()
con.execute("COPY (SELECT * FROM df ORDER BY numero) TO 'ceseda.json' (FORMAT JSON, ARRAY true);")
con.execute("COPY df TO 'ceseda.parquet' (FORMAT PARQUET);")

print(f"Succès : {len(articles)} articles en vigueur exportés dans ceseda.json et ceseda.parquet !")
