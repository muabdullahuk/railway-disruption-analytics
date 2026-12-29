"""Check the public aggregate files without opening source records."""
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree


class Report(unittest.TestCase):
    def test_aggregate_consistency(self):
        root = Path(__file__).parent
        report = json.loads((root / "results.json").read_text())
        self.assertTrue(ElementTree.parse(root / "figure.svg").getroot().tag.endswith("}svg"))
        details = json.loads((root / "diagnostics.json").read_text())
        self.assertEqual(details[max(details)], report)
        for month, row in details.items():
            self.assertEqual(row["test_months"][-1], month)
            self.assertEqual(len(row["test_months"]), 3)
            self.assertGreater(row["train"], 0)
            self.assertGreater(row["test"], 0)
