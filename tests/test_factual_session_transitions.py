"""Host transitions preserve history and reject unexpected saved-frame changes."""
import copy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from mplpb_combined import ledger
from tools.ledger_ui import App
from tools import response_validation


class FactualSessionTransitionTests(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        root = Path(scratch.name)
        for collection, time in (('one', '09:30'), ('two', '16:00')):
            ledger.write(root / collection, title='Juniper Hall', scope='Juniper Hall',
                         body=f'Name: Juniper Hall\n\nOpening time: 08:05.\n\nSunday opening time: {time}.',
                         origin='human', when='2026-01-02T12:00:00Z')
        self.app = App(custom=root / 'one', topic_base=root / 'topics')
        self.app.corpora['other'] = ('Second collection', root / 'two')
        self.sid = self.chat('When does Juniper Hall open?')['session']
        self.assertIn(self.sid, self.app.factual_anchors)

    def chat(self, message, **options):
        return self.app.chat({'corpus': 'custom', 'message': message, **options})

    def build_result(self):
        return 'other', {'kind': 'built', 'message': 'Built the fixture collection.',
                         'context': None, 'sources': [], 'reasoning': []}

    def test_authorized_rotation_preserves_old_transcript_and_expires_source_binding(self):
        previous = copy.deepcopy(self.app.export_chat({'session': self.sid}))
        with patch.object(self.app, 'build_search', return_value=self.build_result()):
            result = self.chat('search Juniper Hall', session=self.sid)
        self.assertNotEqual(result['session'], self.sid)
        self.assertEqual(result['corpus'], 'other')
        self.assertEqual(self.app.export_chat({'session': self.sid}), previous)
        for sid, corpus in ((self.sid, 'custom'), (result['session'], 'other')):
            followup = self.chat('And on Sundays?', session=sid, corpus=corpus)['response']
            self.assertEqual(followup['factual_followup']['status'], 'anchor_required')
            self.assertFalse(followup['sources'])

    def test_scope_transition_consumes_old_binding_with_same_session(self):
        shifted = self.chat('And on Sundays?', session=self.sid, corpus='other')['response']
        self.assertEqual(shifted['factual_followup']['status'], 'anchor_required')
        returned = self.chat('And on Sundays?', session=self.sid)['response']
        self.assertEqual(returned['factual_followup']['status'], 'anchor_required')
        self.assertEqual(len(self.app.export_chat({'session': self.sid})['turns']), 3)

    def test_rotation_rejects_unexpected_mutation_of_original_session(self):
        def build_and_mutate(*args):
            self.app.sessions[self.sid]['profile'] = 'external'
            return self.build_result()

        with patch.object(self.app, 'build_search', side_effect=build_and_mutate):
            with self.assertRaisesRegex(ValueError, 'session changed before delivery'):
                self.chat('search Juniper Hall', session=self.sid)
        self.assertEqual(set(self.app.sessions), {self.sid})
        self.assertEqual(self.app.sessions[self.sid]['profile'], 'external')
        self.assertNotIn(self.sid, self.app.factual_anchors)

    def test_ordinary_turn_does_not_overwrite_unexpected_saved_frame(self):
        native = response_validation.validate_response

        def validate_and_mutate(*args, **kwargs):
            result = native(*args, **kwargs)
            self.app.sessions[self.sid]['environment'] = {'mode': 'chat', 'corpora': [], 'focus_corpus': None}
            return result

        with patch.object(response_validation, 'validate_response', side_effect=validate_and_mutate):
            with self.assertRaisesRegex(ValueError, 'session changed before delivery'):
                self.chat('hello', session=self.sid)
        self.assertEqual(len(self.app.sessions[self.sid]['log']), 1)
        self.assertEqual(self.app.sessions[self.sid]['environment']['mode'], 'chat')
        self.assertNotIn(self.sid, self.app.factual_anchors)


if __name__ == '__main__':
    unittest.main()
