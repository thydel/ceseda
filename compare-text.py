#!/usr/bin/env python3
# Code ChatGPT

import argparse
import json
import re
import unicodedata
from pathlib import Path


def normalize(text):
    return " ".join(unicodedata.normalize("NFC", text).split())


def from_json(articles):
    for article in articles:
        yield article["numero"], normalize(article["texte"])


def from_pdf(articles, text):
    numbers = {normalize(a["numero"]) for a in articles}
    headings = sorted({
        normalize(h) for a in articles for h in a["chemin"] if h
    }, key=len, reverse=True)

    text = re.sub(
        r"(?m)^[ \t]*Code de l'entrée et du séjour des étrangers et du droit d'asile\."
        r" - Dernière modification le [^\n]* - Document généré le [^\n]*$",
        "", text)
    text = text.replace("\f", "\n")
    # Only recognize article headings with a known number.
    matches = [
        m for m in re.finditer(r"(?m)^[ \t]*Article[ \t]+([^\n\f]+)$", text)
        if normalize(m[1]) in numbers
    ]
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = normalize(text[match.end():end])
        # Section headings between articles belong to the following article.
        while True:
            for heading in headings:
                pattern = r"\s+" + r"\s*".join(map(re.escape, "".join(heading.split()))) + r"$"
                suffix = re.search(pattern, body)
                if suffix:
                    body = body[:suffix.start()].rstrip()
                    break
            else:
                break
        # FOP repeats this table header on subsequent pages.
        header = "Articles applicables Dans leur rédaction résultant de"
        if header in body:
            before, after = body.split(header, 1)
            body = normalize(before + header + after.replace(header, " "))
        yield normalize(match[1]), body


parser = argparse.ArgumentParser()
parser.add_argument("json")
parser.add_argument("pdf_text", nargs="?")
args = parser.parse_args()
articles = json.loads(Path(args.json).read_text(encoding="utf-8"))
rows = (from_pdf(articles, Path(args.pdf_text).read_text(encoding="utf-8"))
        if args.pdf_text else from_json(articles))
for number, body in rows:
    print(f"Article {number}\t{body}")
