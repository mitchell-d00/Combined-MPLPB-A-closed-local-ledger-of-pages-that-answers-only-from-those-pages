import json
from pathlib import Path
import tempfile
import unittest
from test_tools import status_freshness as S


class StatusFreshnessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for name, text in [('docs/CURRENT_STATUS.md', 'Last reviewed: 2026-12-08.\nCurrent bounded state.\n'),
                           ('mplpb_answers/reader.py', 'original'),
                           ('evaluation/retained.txt', 'original evidence')]:
            p = self.root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
        (self.root / 'handoff').mkdir()
        self.inventory(['docs/CURRENT_STATUS.md', 'mplpb_answers/reader.py', 'evaluation/retained.txt'])
        self.record()

    def inventory(self, files):
        (self.root / 'handoff/manifest.json').write_text(json.dumps({'files': files}))

    def record(self):
        (self.root / S.RECORD).write_text(json.dumps(S.reviewed(self.root, '2026-12-08')))

    def test_extracted_snapshot_passes(self):
        self.assertEqual(S.check(self.root)['files'], 1)

    def test_changed_product_requires_review(self):
        (self.root / 'mplpb_answers/reader.py').write_text('new behavior')
        with self.assertRaisesRegex(ValueError, 'out of sync'):
            S.check(self.root)

    def test_new_product_member_requires_review(self):
        (self.root / 'mplpb_answers/new.py').write_text('new')
        self.inventory(['docs/CURRENT_STATUS.md', 'mplpb_answers/reader.py', 'mplpb_answers/new.py'])
        with self.assertRaisesRegex(ValueError, 'out of sync'):
            S.check(self.root)

    def test_changed_summary_requires_record(self):
        with (self.root / S.SUMMARY).open('a') as f:
            f.write('New disposition.\n')
        with self.assertRaisesRegex(ValueError, 'out of sync'):
            S.check(self.root)
        self.record()
        S.check(self.root)

    def test_history_does_not_expire_review_or_get_rewritten(self):
        (self.root / 'evaluation/retained.txt').write_text('separate later diagnostic')
        S.check(self.root)

    def test_date_change_cannot_fake_product_freshness(self):
        (self.root / S.SUMMARY).write_text('Last reviewed: 2026-12-09.\n')
        with self.assertRaisesRegex(ValueError, 'matching explicit review date'):
            S.check(self.root)

    def test_deleted_product_member_requires_review(self):
        (self.root / 'mplpb_answers/reader.py').unlink()
        with self.assertRaises(OSError):
            S.check(self.root)

    def test_helper_only_changes_require_review(self):
        for helper in ('chat_logic.py', 'factual_chat.py', 'response_validation.py'):
            with self.subTest(helper=helper):
                path = self.root / 'tools' / helper
                path.parent.mkdir(exist_ok=True)
                path.write_text('old helper')
                self.inventory(['docs/CURRENT_STATUS.md', 'mplpb_answers/reader.py', 'tools/' + helper])
                self.record()
                path.write_text('changed helper alone')
                with self.assertRaisesRegex(ValueError, 'out of sync'):
                    S.check(self.root)
