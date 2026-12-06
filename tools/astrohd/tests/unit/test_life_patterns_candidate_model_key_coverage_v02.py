"""Catalogue-level model coverage is an upper bound, not full-grid scoring."""
from __future__ import annotations
import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
R=ROOT/'tools/astrohd/reference/research'
class CandidateModelKeyCoverageTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=json.loads((R/'life_patterns_candidate_model_key_coverage_v02.json').read_text())
 def test_static_upper_bound_and_model_row_counts(self):
  self.assertEqual(self.d['status'],'STATIC_CATALOGUE_UPPER_BOUND_NOT_FULL_GRID_NOT_SCORING')
  self.assertEqual(self.d['candidate_grid_scope']['HD_archetype_rows'],40)
  self.assertEqual(self.d['candidate_grid_scope']['HD_specific_rows'],80)
  self.assertEqual(self.d['summary']['total_behavior_arm_count'],120)
 def test_eight_low_coverage_arms_and_no_zero_coverage(self):
  self.assertEqual(self.d['summary']['arms_with_less_than_two_keys_in_either_form'],8)
  self.assertEqual(self.d['summary']['arms_with_zero_keys_in_either_form'],0)
  self.assertEqual(len(self.d['summary']['low_coverage_arms']),8)
  self.assertTrue(all('|direct' in r['arm'] for r in self.d['summary']['low_coverage_arms']))
 def test_profile_and_domain_coverage_is_explicit(self):
  self.assertEqual(self.d['summary']['ptolemy_profile_minimum_per_form'],2)
  self.assertEqual(self.d['summary']['lilly_profile_minimum_per_form'],2)
  self.assertEqual(self.d['hd_specific_domain_coverage']['relationship']['form_b'],1)
 def test_full_grid_is_not_claimed(self):
  self.assertIn('not per-chart active-carrier coverage',self.d['method'])
  self.assertTrue(any('does not run the 3,506,400-row HD grid' in x for x in self.d['limits']))
if __name__=='__main__':unittest.main()
