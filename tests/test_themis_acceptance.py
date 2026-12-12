import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from tools.themis_acceptance import accept, evaluate_all


ROOT = Path(__file__).resolve().parents[1]
FROZEN = ROOT / 'docs/clio/audits/themis-acceptance-01'


class ThemisAcceptanceTests(unittest.TestCase):
    def test_complete_frozen_inventory_and_contracts(self):
        result = accept(FROZEN)
        self.assertEqual(result['total'], 33)
        self.assertEqual(result['passed'], result['total'])

    def test_snapshot_cli_distinguishes_absence_drift_and_stability(self):
        items = json.loads((FROZEN / 'fixtures.json').read_text())
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for item in (i for i in items if i['kind'] == 'snapshot'):
                facts = item['facts']
                expected = 0 if facts['before'] == facts['after'] else 1
                source, output = root / item['id'], root / (item['id'] + '-out')
                source.write_text(json.dumps([item]))
                run = subprocess.run([sys.executable, '-B', '-m', 'tools.themis_acceptance',
                                      'evaluate', str(source), str(output)], cwd=ROOT)
                self.assertEqual(run.returncode, expected, item['scope'])
                self.assertTrue(output.is_file())

    def test_duplicate_inventory_does_not_issue_a_verdict(self):
        row = json.loads((FROZEN / 'fixtures.json').read_text())[0]
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            evaluate_all([row, row])

    def test_partial_boundary_holds_current_verdict(self):
        row = next(x for x in json.loads((FROZEN / 'fixtures.json').read_text())
                   if x['kind'] == 'snapshot')
        row['facts']['after']['boundary'] += 1
        self.assertEqual(evaluate_all([row])[0]['disposition'], 'unknown')
