"""Older interpreters must preserve strict witness counts, including negatives."""
import sys
import unittest
from mplpb_combined.compat import strict_zip


class CompatibilityTests(unittest.TestCase):
    def test_strict_pairing_keeps_all_values_and_empty_cases(self):
        self.assertEqual(list(strict_zip([1,2],['a','b'])),[(1,'a'),(2,'b')])
        self.assertEqual(list(strict_zip()),[])
        self.assertEqual(list(strict_zip([],[])),[])
        marker=object();self.assertIs(list(strict_zip([marker]))[0][0],marker)

    def test_unequal_lengths_never_silently_drop_a_witness(self):
        for left,right in [([1],[]),([],[1]),([1,2],[3]),([1],[2,3])]:
            with self.subTest(left=left,right=right):
                with self.assertRaises(ValueError):list(strict_zip(iter(left),iter(right)))
        def broken():
            yield 1
            raise RuntimeError('input failed')
        with self.assertRaises(RuntimeError):list(strict_zip(broken(),[1,2]))

    def test_available_standard_library_strict_zip_agrees(self):
        if sys.version_info < (3,10):
            # Assert expected semantics on the minimum interpreter as well.
            self.assertEqual(list(strict_zip([3],[4],[5])),[(3,4,5)])
            return
        for values in [(),([],),([1,2],['a','b']),([1],[]),([],[1]),([1],[2],[3,4])]:
            try:expected=list(zip(*values,strict=True))
            except ValueError:
                with self.assertRaises(ValueError):list(strict_zip(*values))
            else:self.assertEqual(list(strict_zip(*values)),expected)

    def test_path_predicate_preserves_boundaries_and_type_errors(self):
        from pathlib import Path
        from mplpb_combined.compat import path_is_relative_to
        cases=[('/root/a','/root',True),('/root','/root',True),('/rooted/a','/root',False),
               ('relative/a','relative',True),('relative','/relative',False),('/other','/root',False)]
        for value,parent,expected in cases:
            with self.subTest(value=value,parent=parent):
                path=Path(value)
                self.assertEqual(path_is_relative_to(path,parent),expected)
                self.assertEqual(path.is_relative_to(parent),expected)
        with self.assertRaises(TypeError):path_is_relative_to(Path('/root'),None)

    def test_existing_path_method_is_never_replaced(self):
        from pathlib import Path
        from mplpb_combined.compat import install_path_compatibility
        original=Path.is_relative_to
        install_path_compatibility()
        self.assertIs(Path.is_relative_to,original)
