"""Integration tests for complete wording and the existing one-turn anchor."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from mplpb_answers import conversation_rewrite as rewrite
from mplpb_combined import ledger
from tools.ledger_ui import App


class WordingCoverageTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.corpus = root / 'pages'
        ledger.write(self.corpus, title='Alder Hall', scope='Alder Hall', origin='human',
                     body='Name: Alder Hall\n\nOpening time: 08:00.\n\nClosing time: 18:00.\n\n'
                          'Sunday opening time: 11:00.\n\nArchitect: Ren Ives.\n\n'
                          'Adult ticket price: £11.\n\nChild ticket price: £6.')
        self.app = App(custom=self.corpus, topic_base=root / 'topics')

    def chat(self, message, **options):
        return self.app.chat({'corpus': 'custom', 'message': message, **options})

    def test_proved_single_field_uses_the_same_sunday_anchor(self):
        initial = self.chat('At what hour does Alder Hall open?')
        first = initial['response']['reader']['answer_contract']
        self.assertEqual(first['text'], 'Opening time: 08:00.')
        followup = self.chat('And on Sundays?', session=initial['session'])['response']
        self.assertEqual(followup['reader']['answer_contract']['text'], 'Sunday opening time: 11:00.')
        self.assertEqual(followup['response_validation']['status'], 'checked')
        self.assertFalse(followup['factual_followup']['context_is_evidence'])

    def test_compound_hours_roles_and_prices_do_not_seed_sunday(self):
        for question in ('When can I visit Alder Hall?', 'Who was the architect of Alder Hall?',
                         'How much for kids at Alder Hall?'):
            with self.subTest(question=question):
                initial = self.chat(question)
                self.assertTrue(initial['response']['reader']['answer_contract']['answer_supported'])
                followup = self.chat('On Sundays?', session=initial['session'])['response']
                self.assertEqual(followup['factual_followup']['status'], 'anchor_required')
                self.assertEqual(followup['sources'], [])

    def test_changed_source_recheck_discards_rewritten_proof(self):
        with patch.object(rewrite, 'unchanged', return_value=False):
            inquiry = 'Who was the architect of Alder Hall?'
            contract = self.app.query({'corpus': 'custom', 'question': inquiry})['reader']['answer_contract']
        self.assertEqual(contract['question'], inquiry)
        self.assertEqual(contract['diagnostic']['code'], 'source_changed')
        self.assertFalse(contract['answer_supported'])
        self.assertEqual(contract['claims'], [])
        self.assertEqual(contract['sources'], [])

    def test_unconsumed_qualification_is_not_discarded(self):
        for inquiry in ("How much for kids at Alder Hall? after 5", "Who designed Alder Hall, before renovation?",
                        "At what hour does Alder Hall not open?", "At what hour does Alder Hall close on Sunday?",
                        "At what hour does Alder Hall on June 8 open?"):
            with self.subTest(inquiry=inquiry):
                self.assertFalse(rewrite.wording_shapes(inquiry))


if __name__ == '__main__':
    unittest.main()
