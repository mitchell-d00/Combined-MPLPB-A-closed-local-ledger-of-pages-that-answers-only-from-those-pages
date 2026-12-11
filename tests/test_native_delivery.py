"""Exercise distribution boundaries with unrelated archives and stale wheels."""
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

from tools.build_native_delivery import PACKAGES, build, verify


class NativeDeliveryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.wheels = self.root / 'wheels'
        self.wheels.mkdir()
        self.output = self.root / 'downloads'
        for package in PACKAGES:
            (self.root / package).mkdir()
            (self.root / package / '__init__.py').write_text('# runtime\n')
        for name in ('pyproject.toml', 'README.md', 'LICENSE'):
            (self.root / name).write_text('fixture\n')
        # These must never be bundled, regardless of their size or content.
        (self.root / 'evaluation').mkdir()
        (self.root / 'evaluation' / 'retained.zip').write_bytes(b'archive' * 10000)
        (self.root / 'local-secret').write_text('not application content')
        self.wheel = self.wheels / 'example-1-py3-none-any.whl'
        self.make_wheel()

    def make_wheel(self, stale=False, extra=False):
        with zipfile.ZipFile(self.wheel, 'w') as z:
            for package in PACKAGES:
                z.writestr(package + '/__init__.py', b'# stale\n' if stale else b'# runtime\n')
            z.writestr('example-1.dist-info/METADATA', 'Name: example\n')
            z.writestr('example-1.dist-info/licenses/LICENSE', 'fixture license\n')
            if extra:
                z.writestr('evaluation/retained.zip', b'forbidden')

    def run_build(self):
        return build(self.output, self.wheels, 'a' * 40, 'b' * 40, root=self.root)

    def test_small_delivery_keeps_archives_out_and_pins_every_source_member(self):
        result = self.run_build()
        self.assertEqual(result['source_commit'], 'a' * 40)
        self.assertEqual(len(result['source_members']), 6)
        self.assertFalse(any('evaluation' in n for n in result['source_members']))
        self.assertEqual(verify(self.output), result)
        with zipfile.ZipFile(self.output / 'mplpb-native.zip') as z:
            self.assertEqual(z.namelist(), [self.wheel.name])

    def test_rejects_stale_wheel_even_when_package_names_match(self):
        self.make_wheel(stale=True)
        with self.assertRaisesRegex(ValueError, 'differs'):
            self.run_build()

    def test_rejects_research_payload_in_wheel(self):
        self.make_wheel(extra=True)
        with self.assertRaisesRegex(ValueError, 'manifest'):
            self.run_build()

    def test_rejects_tampered_download_and_changed_member_receipt(self):
        self.run_build()
        path = self.output / 'native-delivery.json'
        receipt = json.loads(path.read_text())
        receipt['source_members']['LICENSE'] = '0' * 64
        path.write_text(json.dumps(receipt))
        with self.assertRaisesRegex(ValueError, 'member hash'):
            verify(self.output)
        self.run_build()
        (self.output / self.wheel.name).write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError, 'Native ZIP differs|checksum'):
            verify(self.output)

    def test_rejects_wrong_checkout_pin_before_packaging(self):
        import subprocess
        subprocess.run(['git', 'init', '-q', str(self.root)], check=True)
        subprocess.run(['git', 'add', 'README.md'], cwd=self.root, check=True)
        subprocess.run(['git', '-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
                        'commit', '-qm', 'fixture'], cwd=self.root, check=True)
        with self.assertRaisesRegex(ValueError, 'pins differ'):
            self.run_build()

    def test_rejects_oversized_source_and_wheel(self):
        from unittest.mock import patch
        with patch('tools.build_native_delivery.MAX_BYTES', 20):
            with self.assertRaisesRegex(ValueError, 'wheel exceeds'):
                self.run_build()
        (self.root / 'README.md').write_text('large source content' * 20)
        with patch('tools.build_native_delivery.MAX_BYTES', 100):
            with self.assertRaisesRegex(ValueError, 'source exceeds'):
                self.run_build()

    def test_download_verification_rejects_unsafe_wheel_path(self):
        self.run_build()
        path = self.output / 'native-delivery.json'
        receipt = json.loads(path.read_text())
        receipt['wheel'] = '../escape.whl'
        path.write_text(json.dumps(receipt))
        with self.assertRaisesRegex(ValueError, 'wheel path'):
            verify(self.output)

    def test_rejects_missing_pin(self):
        with self.assertRaisesRegex(ValueError, 'pins'):
            build(self.output, self.wheels, 'HEAD', 'b' * 40, root=self.root)


if __name__ == '__main__':
    unittest.main()
