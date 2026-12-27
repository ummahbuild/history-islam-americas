import unittest
from scripts.validate_andalus import validate
class AndalusIndexTests(unittest.TestCase):
    def test_indices(self):
        counts = validate()
        self.assertEqual(counts["andalus_country_dossiers.jsonl"], 20)
        self.assertEqual(counts["andalus_scripts.jsonl"], 30)
