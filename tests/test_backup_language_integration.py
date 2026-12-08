"""Exercise actual collection transfer and the factual-chat path together."""
from pathlib import Path
import tempfile
import unittest
from tools.ledger_ui import App


class BackupLanguageIntegrationTests(unittest.TestCase):
    def test_restored_collection_keeps_factual_answers_and_source_restrictions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = App(topic_base=root / 'source/topics')
            dest = App(topic_base=root / 'destination/topics')
            corpus = source.create_collection({'name': 'Portable museum'})['corpus']
            source.import_source({'corpus': corpus, 'title': 'Canal Museum',
                                  'url': 'https://example.org/synthetic-museum',
                                  'text': 'Name: Canal Museum.\n\nOpening time: 09:15.\n\nClosing time: 17:45.\n\nDirector: Ada Reed.'})
            backup = source.export_collection({'corpus': corpus})
            dest.restore_collection({'backup': backup})
            question = 'Hey, who is the museum director?'
            first = source.chat({'corpus': corpus, 'message': question})['response']
            restored = dest.chat({'corpus': corpus, 'message': question})['response']
            self.assertEqual(restored['kind'], 'return')
            self.assertEqual(restored['message'], 'Director: Ada Reed.')
            self.assertEqual(restored['response_validation']['status'], 'checked')
            self.assertEqual(first['reader']['answer_contract']['claims'],
                             restored['reader']['answer_contract']['claims'])
            withheld = dest.query({'corpus': corpus, 'question': question, 'profile': 'external'})
            self.assertFalse(withheld['reader']['answer_supported'])
            self.assertEqual(withheld['reader']['answer_contract']['claims'], [])
            self.assertEqual(dest.export_collection({'corpus': corpus}), backup)
