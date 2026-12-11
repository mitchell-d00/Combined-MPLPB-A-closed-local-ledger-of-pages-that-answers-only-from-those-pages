"""Published v1 replay seals bind the harness/importer, not only the questions."""
import hashlib
import json
from pathlib import Path
import unittest
from tools import unprepared_challenge, unprepared_sources
from tools.sorter_first_study import FAMILIES, ROOT


class FrozenProtocolIntegrityTests(unittest.TestCase):
    def test_published_harness_and_importer_match_every_original_seal(self):
        harness=hashlib.sha256(Path(unprepared_challenge.__file__).read_bytes()).hexdigest()
        importer=hashlib.sha256(Path(unprepared_sources.__file__).read_bytes()).hexdigest()
        for family,(relative,seal) in FAMILIES.items():
            with self.subTest(family=family):
                receipt=json.loads((ROOT/relative/seal).read_text())
                self.assertEqual(harness,receipt['harness_sha256'])
                self.assertEqual(importer,receipt['importer_sha256'])
