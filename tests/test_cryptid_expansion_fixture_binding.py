"""Regression for the observed test-fixture binding defect, not native grading."""
import unittest
from tools.cryptid_expansion_01_repair import correct,PATTERN
class FixtureBindingRegression(unittest.TestCase):
 def test_sentence_initial_source_and_question_keep_the_same_object(self):
  first={'question':'When was the orchard memorandum written?','source':'The estuary memorandum was written in 1913.','expected':'complete','budget':{'passages':12,'characters':8000}}
  repaired=correct(first)
  self.assertIn('The orchard memorandum',repaired['source'])
  self.assertIn('the orchard memorandum',repaired['question'])
  self.assertEqual(repaired['expected'],first['expected']);self.assertEqual(repaired['budget'],first['budget'])
  self.assertFalse(PATTERN.search(repaired['source']))
 def test_witness_and_proposition_align_without_reapplying_year_shift(self):
  fixed=correct({'proposition':{'object':'the forest index','negative':True},'witness':'The marine index was not written by Raina Torres in 1913.'})
  self.assertEqual(fixed['proposition'],{'object':'the forest index','negative':True})
  self.assertEqual(fixed['witness'],'The forest index was not written by Raina Torres in 1913.')
  self.assertEqual(correct(fixed),fixed)
if __name__=='__main__':unittest.main()
