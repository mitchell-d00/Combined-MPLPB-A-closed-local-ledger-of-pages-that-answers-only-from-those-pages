"""The functional-check scorer must reject missing, false or fake observations."""
import unittest
from tools.open_cast_gates import judge


class OpenCastGateHarnessTests(unittest.TestCase):
    def test_only_exact_boolean_observations_satisfy_the_contract(self):
        expected = {'denied': True, 'no_output': True}
        self.assertTrue(judge(expected, dict(expected)))
        self.assertFalse(judge(expected, {'denied': True, 'no_output': False}))
        self.assertFalse(judge(expected, {'denied': True, 'no_output': 'true'}))
        self.assertFalse(judge(expected, {'denied': 1, 'no_output': True}))

    def test_missing_or_extra_observations_fail(self):
        expected = {'allowed': True, 'file_exists': True}
        self.assertFalse(judge(expected, {'allowed': True}))
        self.assertFalse(judge(expected, {**expected, 'claimed_success': True}))
        self.assertFalse(judge(expected, None))

    def test_a_success_label_cannot_replace_the_observed_effect(self):
        expected = {'one_report_file': True, 'receipt_matches_file': True}
        self.assertFalse(judge(expected, {'status':'verified'}))
        self.assertFalse(judge(expected, {'one_report_file': True, 'receipt_matches_file': False}))


if __name__ == '__main__':
    unittest.main()
