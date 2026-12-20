#!/usr/bin/env python3
"""ChatGPT — tests autonomes du script merge-local.py (données fictives)."""

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

MERGER = Path(__file__).with_name("merge-local.py").resolve()


class MergeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.base = [
            {"id": "a", "numero": "L1", "html": "<p>Exemple</p>",
             "local": {"texte": "Exemple", "nota_texte": None,
                       "priorite": {"valeur": 2, "justification": "Exemple"}}},
            {"id": "b", "numero": "R1",
             "local": {"texte": "Autre", "nota_texte": None,
                       "priorite": {"valeur": 0, "justification": "Exemple"}}},
        ]
        self.rows = [
            {"id": "a", "numero": "L1", "local": {"resume": "Exemple."}},
            {"id": "b", "numero": "R1", "local": {"resume": None}},
        ]

    def write(self, name, rows):
        (self.root / name).write_text(json.dumps(rows), encoding="utf-8")

    def invoke(self, *args, ok=True):
        result = subprocess.run([sys.executable, MERGER, *args],
                                cwd=self.root, capture_output=True, text=True)
        if ok:
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")

    def test_assemble(self):
        self.write("base", self.base)
        self.write("first", self.rows[:1])
        self.write("second", self.rows[1:])
        self.assertEqual(self.invoke("assemble", "base", "resume", "first",
                                     "second"), self.rows)
        for paths in [("first",), ("first", "first"), ("second", "first")]:
            self.invoke("assemble", "base", "resume", *paths, ok=False)

    def test_merge_and_scope(self):
        self.write("base", self.base)
        self.write("all", self.rows)
        self.write("one", self.rows[:1])
        merged = self.invoke("merge", "base", "resume=all")
        for x, row in zip(merged, self.rows):
            self.assertEqual(x["local"].pop("resume"), row["local"]["resume"])
        self.assertEqual(merged, self.base)
        selected = self.invoke("--priority", "2", "merge", "base", "resume=one")
        self.assertEqual(selected[0]["local"].pop("resume"), "Exemple.")
        self.assertNotIn("resume", selected[1]["local"])
        self.assertEqual(selected, self.base)
        self.invoke("--priority", "2", "merge", "base", "resume=all", ok=False)
        self.invoke("merge", "base", "resume=one", ok=False)
        self.invoke("merge", "base", "resume=all", "resume=all", ok=False)
        self.assertEqual(json.loads((self.root / "base").read_text()), self.base)

    def test_bad_rows(self):
        self.write("base", self.base)
        for changes in [{"numero": "R2"}, {"id": "x"},
                        {"local": {"resume": ""}},
                        {"local": {"resume": "OK", "type": "L"}},
                        {"other": True}]:
            rows = copy.deepcopy(self.rows)
            rows[0].update(changes)
            self.write("bad", rows)
            self.invoke("merge", "base", "resume=bad", ok=False)
        rows = copy.deepcopy(self.rows)
        rows[0]["local"] = {"priorite": {"valeur": 2, "justification": "X"}}
        self.write("bad", rows)
        self.invoke("merge", "base", "priorite=bad", ok=False)

    def test_null_score_and_invalid_score(self):
        self.write("base", self.base)
        rows = [{"id": "a", "numero": "L1",
                 "local": {"danger": {"valeur": None, "justification": "Manque"}}}]
        self.write("one", rows)
        self.invoke("--priority", "2", "merge", "base", "danger=one")
        for invalid in [True, -1, 6, 2.5]:
            rows[0]["local"]["danger"]["valeur"] = invalid
            self.write("one", rows)
            self.invoke("--priority", "2", "merge", "base", "danger=one", ok=False)


if __name__ == "__main__":
    unittest.main()
