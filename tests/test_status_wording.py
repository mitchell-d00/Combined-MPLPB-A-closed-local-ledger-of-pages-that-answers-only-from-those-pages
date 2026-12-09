"""Replay the prospectively frozen T3 contrast set through native proof."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from tests import status_wording_controls

class StatusWordingTests(unittest.TestCase):
    def test_frozen_twenty_contrasts(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / 'contracts.json'
            with patch.object(sys, 'argv', ['probe.py', str(output)]), contextlib.redirect_stdout(io.StringIO()):
                status_wording_controls.run()
            result = json.loads(output.read_text())
            self.assertEqual((result['passed'], result['total']), (20, 20))
            for row in result['cases']:
                with self.subTest(case=row['case']):
                    self.assertTrue(row['passed'], row['contract']['diagnostic'])

if __name__ == '__main__':
    unittest.main()
