#!/usr/bin/env python3
# Code ChatGPT

import json
import sys
from html.parser import HTMLParser


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)

    def handle_starttag(self, tag, attrs):
        if tag == "br":
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("p", "div", "tr", "table"):
            self.parts.append("\n")
        elif tag in ("td", "th"):
            self.parts.append("\t")


def textualize(html):
    parser = Text()
    parser.feed(html or "")
    parser.close()
    return "".join(parser.parts).strip()


articles = json.load(sys.stdin)

for article in articles:
    local = article.setdefault("local", {})
    local["texte"] = textualize(article["html"])
    local["nota_texte"] = textualize(article["nota"])

json.dump(articles, sys.stdout, ensure_ascii=False)
print()
