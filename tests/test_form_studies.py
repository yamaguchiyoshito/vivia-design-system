import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "examples/form-studies"

class FormStudiesTests(unittest.TestCase):
    def test_catalog(self):
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        match = re.search(r'<script type="application/json" id="study-catalog">(.*?)</script>', html, re.S)
        self.assertIsNotNone(match)
        self.assertEqual(json.loads(match.group(1)), catalog)
        self.assertEqual(len(catalog["studies"]), 6)
        self.assertEqual(len({s["id"] for s in catalog["studies"]}), 6)
        for s in catalog["studies"]:
            self.assertEqual(len(s["params"]), 2)
            self.assertTrue(all(0 <= p["default"] <= 100 for p in s["params"]))
            self.assertTrue(s["requires"] and s["limit"] and s["transfer"])
            svg = ET.parse(ROOT / s["file"]).getroot()
            self.assertEqual(svg.tag, "{http://www.w3.org/2000/svg}svg")
            self.assertEqual(svg.attrib["viewBox"], "0 0 760 480")

    def test_no_remote_runtime_assets(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertNotRegex(html, r'<(?:script|img|link)\b[^>]*\b(?:src|href)=["\']https?://')
