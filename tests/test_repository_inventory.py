import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from tools.repository_inventory import inventory


class RepositoryInventoryTests(unittest.TestCase):
    def test_pinned_tree_counts_binary_paths_and_ignores_local_changes(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(['git', 'init', '-q', directory], check=True)
            contents = {'README.md': b'hello', 'mplpb_answers/a.py': b'answer',
                        'evaluation/a file\twith tab.zip': b'\x00\x01\xff'}
            for name, data in contents.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            subprocess.run(['git', '-C', directory, 'add', '.'], check=True)
            subprocess.run(['git', '-C', directory, '-c', 'user.name=Fixture',
                            '-c', 'user.email=fixture@example.invalid', 'commit', '-qm', 'fixture'], check=True)
            first = inventory(root)
            self.assertEqual((first['total_files'], first['total_bytes']), (3, 14))
            self.assertEqual(first['tracked_zip_archives'], {'files': 1, 'bytes': 3})
            self.assertEqual(first['core_packages'], {'files': 1, 'bytes': 6})
            self.assertEqual(first['top_level']['evaluation'], {'files': 1, 'bytes': 3})
            (root / 'README.md').write_bytes(b'changed working copy')
            (root / 'untracked.txt').write_bytes(b'not in the snapshot')
            self.assertEqual(first, inventory(root, first['source_commit']))

    def test_route_overlap_is_explicit_and_not_added_to_total(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(['git', 'init', '-q', directory], check=True)
            (root / 'README.md').write_text('one shared entry')
            subprocess.run(['git', '-C', directory, 'add', '.'], check=True)
            subprocess.run(['git', '-C', directory, '-c', 'user.name=Fixture',
                            '-c', 'user.email=fixture@example.invalid', 'commit', '-qm', 'fixture'], check=True)
            result = inventory(root)
            self.assertEqual([r['id'] for r in result['routes']], ['nabu', 'shamash', 'enki', 'nisaba'])
            self.assertEqual([r['file_count'] for r in result['routes']], [1, 1, 1, 1])
            self.assertEqual(result['route_union_files'], 1)
            self.assertEqual(result['total_files'], 1)
            json.dumps(result)
