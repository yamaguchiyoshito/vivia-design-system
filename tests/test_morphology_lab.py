"""Morphology research fixtures: data correspondence, not browser conformance."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / "examples/morphology-lab"

class MorphologyLabTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads((LAB / "catalog.json").read_text(encoding="utf-8"))
        self.html = (LAB / "index.html").read_text(encoding="utf-8")

    def test_embedded_catalog_matches_source(self):
        data = re.search(r'<script type="application/json" id="catalog-data">(.*?)</script>', self.html, re.S)
        self.assertIsNotNone(data)
        self.assertEqual(json.loads(data.group(1)), self.catalog)

    def test_fixture_references_and_explicit_empty_cells(self):
        d = self.catalog
        ids = {n["id"] for n in d["notes"]}
        self.assertEqual(len(ids), len(d["notes"]))
        self.assertEqual(len(ids), 12)
        self.assertEqual(len(d["transfers"]), 5)
        self.assertEqual(len({t["id"] for t in d["transfers"]}), 5)
        for n in d["notes"]:
            self.assertIn(n["domain"], d["domains"])
            self.assertTrue(set(n["tags"]).issubset(d["tags"]))
            self.assertIn(n["month"], range(1, 7))
        for t in d["transfers"]:
            self.assertIn(t["from"], ids)
            self.assertIn(t["to"], ids)
        for domain, tag in [("自然", "転用"), ("芸術", "観測")]:
            self.assertFalse(any(n["domain"] == domain and tag in n["tags"] for n in d["notes"]))

    def test_catalog_has_semantic_contract(self):
        d = self.catalog
        self.assertEqual(len(d["patterns"]), 8)
        self.assertEqual(len(d["backlog"]), 24)
        self.assertEqual(len({p["id"] for p in d["patterns"] + d["backlog"]}), 32)
        for p in d["patterns"]:
            self.assertEqual(p["status"], "prototype")
            for k in ("metaphor", "question", "encoding", "limits", "interaction", "fields"):
                self.assertTrue(p[k])
        self.assertTrue(all(p["status"] == "candidate" for p in d["backlog"]))
