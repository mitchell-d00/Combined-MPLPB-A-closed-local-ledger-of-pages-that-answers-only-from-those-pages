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
