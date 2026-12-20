#!/usr/bin/env python3
"""ChatGPT — contrôle hors ligne des liens locaux Markdown avec Pandoc."""

import json
import os
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class HTMLLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.anchors = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if not value:
                continue
            if key == "id" or (tag == "a" and key == "name"):
                self.anchors.add(value)
            if (tag == "a" and key == "href") or (tag == "img" and key == "src"):
                self.links.append(value)


def walk(node):
    if isinstance(node, dict):
        yield node
        yield from walk(node.get("c"))
    elif isinstance(node, list):
        for child in node:
            yield from walk(child)


def parse(path):
    ast = json.loads(subprocess.check_output(
        ["pandoc", "-f", "gfm", "-t", "json", str(path)]))
    anchors, links = set(), []
    html = HTMLLinks()
    for node in walk(ast["blocks"]):
        kind, data = node.get("t"), node.get("c")
        if kind == "Header":
            anchors.add(data[1][0])
        elif kind in ("Link", "Image"):
            links.append(data[-1][0])
        elif kind in ("RawBlock", "RawInline") and data[0] == "html":
            html.feed(data[1])
    return anchors | html.anchors, links + html.links


def main():
    root = Path.cwd()
    names = subprocess.check_output(
        ["git", "ls-files", "-z", "-co", "--exclude-standard", "--", "*.md"])
    docs = sorted({root / os.fsdecode(n) for n in names.split(b"\0") if n})
    parsed = {p.resolve(): parse(p) for p in docs if p.is_file()}
    errors = 0
    local = external = unchecked = 0
    for source, (_, links) in sorted(parsed.items()):
        for link in links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                external += 1
                continue
            local += 1
            path, anchor = unquote(url.path), unquote(url.fragment)
            target = (source.parent / path).resolve() if path else source
            reason = None
            if path.startswith("/") or not target.is_relative_to(root):
                reason = "chemin non portable (hors du projet)"
            elif not target.exists():
                reason = "cible absente"
            elif anchor and target.suffix.lower() == ".md":
                if target not in parsed:
                    parsed_anchors, _ = parse(target)
                else:
                    parsed_anchors, _ = parsed[target]
                if anchor not in parsed_anchors:
                    reason = "ancre absente"
            elif anchor:
                unchecked += 1
            if reason:
                print(f"{source.relative_to(root)}: {link}: {reason}")
                errors += 1
    print(f"{len(parsed)} Markdown, {local} liens locaux, {errors} erreurs ; "
          f"{external} liens externes ignorés, {unchecked} ancres non Markdown "
          "non vérifiées.")
    return bool(errors)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(f"check-links: {exc}")
