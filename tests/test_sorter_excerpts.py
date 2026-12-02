import base64
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from mplpb_work import sorter, sorter_excerpts
from tools.ledger_ui import App


class SorterExcerptTests(unittest.TestCase):
    def test_preview_preserves_graph_and_exact_utf8_ranges(self):
        short = 'Accession Date: 1895-04-18.'
        long = 'Entry stays on hold. ' + 'é𐐀' * 4001 + ' Until reviewed.'
        prefix = short + '\r\n\r\n'
        raw = (prefix + long).encode('utf-8')
        with TemporaryDirectory() as directory:
            app = App(topic_base=directory)
            data = {'files': [{'name': 'record.txt', 'base64': base64.b64encode(raw).decode()}]}
            for mode in ('not-compared', 'compare'):
                with self.subTest(mode=mode):
                    legacy = app.sort_sources({**data, 'mode': mode})
                    report = app.sort_sources({**data, 'mode': mode, 'include_long_excerpts': True})
                    self.assertEqual(report['graph'], legacy)
                    review = report['long_paragraph_review']
                    self.assertEqual(review['graph_sha256'], legacy['graph_sha256'])
                    self.assertEqual(review['review_sha256'], sorter.digest({
                        key: value for key, value in review.items() if key != 'review_sha256'
                    }))
                    self.assertEqual(review['limits_or_exclusions'], [])
                    self.assertFalse(legacy['complete'])
                    self.assertEqual([node['span']['text'] for node in legacy['nodes']
                                      if node['kind'] == 'statement'], [short])
                    cursor = len(prefix.encode('utf-8'))
                    for excerpt in review['excerpts']:
                        span = excerpt['span']
                        self.assertEqual(excerpt['kind'], 'long_paragraph_excerpt')
                        self.assertEqual(excerpt['paragraph_char_range'], [len(prefix), len(prefix + long)])
                        self.assertFalse(excerpt['assessment']['answer_supported'])
                        self.assertFalse(excerpt['assessment']['source_support_established'])
                        self.assertEqual(span['source_sha256'], sorter.sha(raw))
                        self.assertEqual(span['byte_start'], cursor)
                        self.assertEqual(raw[cursor:span['byte_end']].decode('utf-8'), span['text'])
                        self.assertLessEqual(len(span['text']), sorter_excerpts.EXCERPT_CHARACTERS)
                        cursor = span['byte_end']
                    self.assertEqual(cursor, len(raw))

    def test_exact_limit_keeps_original_download_format(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'record.txt').write_bytes(b'x' * 8000)
            graph = sorter.sort_directory(root)
            self.assertEqual(sorter_excerpts.add_excerpt_review(root, graph), graph)

    def test_excerpt_budget_and_source_change(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / 'record.txt'
            path.write_bytes(b'x' * 8001)
            graph = sorter.sort_directory(root)
            with patch.object(sorter_excerpts, 'MAX_EXCERPTS', 1):
                review = sorter_excerpts.add_excerpt_review(root, graph)['long_paragraph_review']
            self.assertEqual(review['limits_or_exclusions'], ['excerpt_count_budget'])
            self.assertEqual(len(review['excerpts']), 1)
            path.write_bytes(b'y' + b'x' * 8000)
            with self.assertRaisesRegex(sorter.SortError, 'Source changed during long paragraph review'):
                sorter_excerpts.add_excerpt_review(root, graph)
