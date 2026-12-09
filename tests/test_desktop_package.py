"""Selected desktop delivery must exclude local state and reject altered archives."""
from pathlib import Path
import tempfile
import unittest
import zipfile

from tools.build_desktop_package import ROOT, build
from tools.check_desktop_package import check


class DesktopPackageTests(unittest.TestCase):
    def test_committed_selection_excludes_untracked_local_and_research_files(self):
        with tempfile.TemporaryDirectory(dir=ROOT / 'examples', prefix='private-desktop-test-') as private, tempfile.TemporaryDirectory() as out:
            sentinel = Path(private) / 'private.txt'
            sentinel.write_text('This untracked local file must never be packaged.')
            archive = Path(out) / 'desktop.zip'
            build(archive)
            with zipfile.ZipFile(archive) as z:
                names = z.namelist()
                self.assertIn('mplpb-desktop/launch.py', names)
                self.assertFalse(any(n.startswith(('mplpb-desktop/evaluation/', 'mplpb-desktop/handoff/')) for n in names))
                self.assertNotIn('mplpb-desktop/' + sentinel.relative_to(ROOT).as_posix(), names)
            with self.assertRaisesRegex(ValueError, 'preserve earlier'):
                build(archive)

    def test_crc_valid_tampering_fails_member_verification_before_execution(self):
        with tempfile.TemporaryDirectory() as out:
            original, changed = Path(out) / 'original.zip', Path(out) / 'changed.zip'
            build(original)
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
        with tempfile.TemporaryDirectory() as out:
            archive = Path(out) / 'escape.zip'
            with zipfile.ZipFile(archive, 'w') as z:
                z.writestr('../escape.txt', 'invalid')
            with self.assertRaisesRegex(ValueError, 'Invalid desktop inventory'):
                check(archive)


if __name__ == '__main__':
    unittest.main()
