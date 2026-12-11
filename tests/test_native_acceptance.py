"""Frozen native contrasts, distinct from human/device research protocols."""
import hashlib
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from mplpb_work import local_artifacts
from mplpb_work.errors import WorkError


class NativeAcceptanceTests(unittest.TestCase):
    def artifact(self):
        tmp = TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        root = Path(tmp.name); (root/'artifacts').mkdir()
        path = root/'artifacts'/'sample.bin'; path.write_bytes(b'original bytes')
        return root, path, hashlib.sha256(path.read_bytes()).hexdigest()

    def test_mutation_with_coarse_stat_is_rejected(self):
        root, path, pin = self.artifact()
        stable_stat = path.stat(); read = os.read; changed = []
        def mutate(fd, count):
            data = read(fd, count)
            if data and not changed:
                changed.append(True); path.write_bytes(b'X'*stable_stat.st_size)
            return data
        with patch.object(local_artifacts.os, 'fstat', return_value=stable_stat), patch.object(local_artifacts.os, 'read', mutate):
            with self.assertRaises(WorkError):local_artifacts.inspect(root, path.name, pin)

    def test_rewrite_with_all_observed_timestamps_unchanged(self):
        root, path, pin = self.artifact()
        stable_stat = path.stat(); read = os.read; changed = []
        def mutate(fd, count):
            data = read(fd, count)
            if data and not changed:
                changed.append(True); path.write_bytes(b'Y'*stable_stat.st_size)
            return data
        # Both metadata observations can agree on coarse-resolution storage.
        with patch.object(local_artifacts.os, 'fstat', return_value=stable_stat), patch.object(local_artifacts.os, 'stat', return_value=stable_stat), patch.object(local_artifacts.os, 'read', mutate):
            with self.assertRaises(WorkError):local_artifacts.inspect(root, path.name, pin)

    def test_replaced_path_is_rejected(self):
        root, path, pin = self.artifact()
        stable_stat = path.stat(); read = os.read; changed = []
        def replace(fd, count):
            data = read(fd, count)
            if data and not changed:
                changed.append(True)
                replacement = path.with_suffix('.new'); replacement.write_bytes(path.read_bytes())
                replacement.replace(path)
            return data
        with patch.object(local_artifacts.os, 'fstat', return_value=stable_stat), patch.object(local_artifacts.os, 'read', replace):
            with self.assertRaises(WorkError):local_artifacts.inspect(root, path.name, pin)

    def test_streaming_hash_without_new_python_api(self):
        from tools.cryptid_zip_delta import CHUNK, sha
        tmp = TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        path = Path(tmp.name)/'bytes'
        with patch.object(hashlib, 'file_digest', None, create=True):
            for data in (b'', bytes(range(256)), b'\x00\xff'*(CHUNK+7)):
                path.write_bytes(data)
                self.assertEqual(sha(path), hashlib.sha256(data).digest())

    def test_integer_descriptions(self):
        from mplpb_work.byte_audit import integer_description, AuditError
        result = integer_description('10**80', '1'+'0'*80)
        self.assertTrue(result['equal']); self.assertFalse(result['universal_minimality_established'])
        self.assertGreater(result['description_bytes_including_decoder'], len(b'10**80'))
        self.assertFalse(integer_description('2+2', '5')['equal'])
        self.assertLess(integer_description('1', '1')['literal_bytes'], result['decoder_bytes'])
        for expression in ('__import__("os")', '1/0', '2**99999999', 'True', '2**-1', '9'*300):
            with self.subTest(expression=expression):
                with self.assertRaises(AuditError):integer_description(expression, '1')

    def test_reference_whole_cost(self):
        from mplpb_work.byte_audit import reference_cost, AuditError
        values = ['Archive witness '+('x'*1000)]*100
        result = reference_cost(values, initialization=b'init', lookup=b'lookup', maintenance=b'recheck')
        self.assertEqual(result['roundtrip'], values)
        self.assertTrue(result['saves_bytes']); self.assertEqual(result['other_declared_bytes'], 17)
        self.assertFalse(reference_cost(['a'])['saves_bytes'])
        self.assertFalse(reference_cost(values, maintenance=b'x'*200000)['saves_bytes'])
        self.assertIsNone(result['model_tokens']); self.assertFalse(result['global_optimality_established'])
        with self.assertRaises(AuditError):reference_cost([1, 'a'])

    def test_cost_receipt(self):
        from mplpb_work.byte_audit import measured_call
        result = measured_call(lambda: sum(range(100)))
        self.assertEqual(result['value'],4950)
        self.assertGreaterEqual(result['wall_seconds'],0); self.assertGreaterEqual(result['cpu_seconds'],0)
        for name in ('human_seconds','money','model_tokens'):self.assertIsNone(result[name])
        self.assertEqual(result['peak_rss_scope'],'process_lifetime_high_water_not_incremental')
        with self.assertRaises(ValueError):measured_call(lambda: int('not a number'))

    def test_complete_declared_byte_comparison(self):
        from mplpb_work.byte_audit import compare_bytes, AuditError
        before = b'Edition A\r\nCaf\xc3\xa9\nSame statement.\n'
        after = b'Edition B\nCaf\xc3\xa9\nSame statement.\n'
        diff = compare_bytes(before, after, needle=b'Edition A')
        self.assertFalse(diff['identical']); self.assertTrue(diff['needle_in_left']); self.assertFalse(diff['needle_in_right'])
        self.assertEqual(diff['left_sha256'], hashlib.sha256(before).hexdigest())
        self.assertEqual(diff['right_bytes'],len(after)); self.assertFalse(diff['global_omission_established'])
        self.assertEqual(diff['scope'],'complete_supplied_bytes_only')
        self.assertTrue(compare_bytes(before,before)['identical'])
        with self.assertRaises(AuditError):compare_bytes(before, after, max_bytes=5)
        with self.assertRaises(AuditError):compare_bytes('text', after)
