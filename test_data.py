import csv
import unittest
from pathlib import Path
class DemoTests(unittest.TestCase):
    def test_dataset(self):
        with open(Path(__file__).parent / "data/demo.csv") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 36)
        self.assertEqual(len({r["player_id"] for r in rows}), 9)
        self.assertEqual(len({(r["player_id"], r["month"]) for r in rows}), 36)
        for r in rows:
            for d in ("technical", "tactical", "physical", "mental"):
                self.assertTrue(0 <= int(r[d]) <= 100)
