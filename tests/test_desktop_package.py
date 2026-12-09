"""Desktop delivery excludes local state and rejects altered/unsafe archives."""
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import zipfile

from tools import build_desktop_package as builder
from tools.check_desktop_package import check


class DesktopPackageTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / 'source'
        self.root.mkdir()
        self.out = Path(folder.name)
        for name in builder.FILES:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('Fixture source: ' + name + '\n')
        for name in builder.ROOTS:
            directory = self.root / name
            directory.mkdir(parents=True, exist_ok=True)
            (directory / 'fixture.txt').write_text('Tracked fixture input')
        (self.root / 'examples/public.txt').write_text('Public tracked example')
        (self.root / 'evaluation').mkdir()
        (self.root / 'evaluation/retained.txt').write_text('Retained research belongs in full source')
        subprocess.run(['git', 'init', '-q', str(self.root)], check=True)
        subprocess.run(['git', 'add', '.'], cwd=self.root, check=True)
        subprocess.run(['git', '-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
                        'commit', '-qm', 'Frozen packaging fixture'], cwd=self.root, check=True)
        self.patch = patch.object(builder, 'ROOT', self.root)
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def test_committed_selection_excludes_untracked_local_and_research_files(self):
        sentinel = self.root / 'examples/private.txt'
        sentinel.write_text('Untracked local file must never be packaged.')
        archive = self.out / 'desktop.zip'
        builder.build(archive)
        with zipfile.ZipFile(archive) as z:
            names = z.namelist()
            self.assertIn('mplpb-desktop/launch.py', names)
            self.assertFalse(any(n.startswith(('mplpb-desktop/evaluation/', 'mplpb-desktop/handoff/')) for n in names))
            self.assertNotIn('mplpb-desktop/examples/private.txt', names)
        with self.assertRaisesRegex(ValueError, 'preserve earlier'):
            builder.build(archive)

    def test_crc_valid_tampering_fails_member_verification_before_execution(self):
        original, changed = self.out / 'original.zip', self.out / 'changed.zip'
        builder.build(original)
        with zipfile.ZipFile(original) as incoming, zipfile.ZipFile(changed, 'w') as outgoing:
            for name in incoming.namelist():
                data = incoming.read(name)
                if name == 'mplpb-desktop/launch.py':
                    data += b'\n# changed after packaging\n'
                outgoing.writestr(name, data)
        with zipfile.ZipFile(changed) as z:
            self.assertIsNone(z.testzip())
        with self.assertRaisesRegex(ValueError, 'checksum mismatch'):
            check(changed)

    def test_path_escape_is_rejected_before_extraction(self):
        archive = self.out / 'escape.zip'
        with zipfile.ZipFile(archive, 'w') as z:
            z.writestr('../escape.txt', 'invalid')
        with self.assertRaisesRegex(ValueError, 'Invalid desktop inventory'):
            check(archive)


if __name__ == '__main__':
    unittest.main()
