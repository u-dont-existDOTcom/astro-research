"""The current feature graph does not support a construct-disjoint holdout."""
from __future__ import annotations
import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
R=ROOT/'tools/astrohd/reference/research'
class ConstructOverlapAuditTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.audit=json.loads((R/'life_patterns_construct_overlap_audit_v01.json').read_text())
  cls.split=json.loads((R/'life_patterns_two_form_split_candidate_v03.json').read_text())
 def test_all_58_features_connect_under_review_edges(self):
  self.assertEqual(self.audit['counts']['selfreport_candidate_features'],58)
  self.assertEqual(self.audit['counts']['cross_form_overlap_edges'],46)
  self.assertEqual(self.audit['counts']['connected_components_after_edges'],1)
  self.assertEqual(self.audit['counts']['largest_component_features'],58)
 def test_split_is_explicitly_rejected_for_construct_holdout(self):
  self.assertEqual(self.audit['current_split_assessment']['status'],'REJECTED_FOR_CONSTRUCT_HELDOUT_AFTER_INDEPENDENT_REVIEW')
  self.assertEqual(self.split['status'],'REJECTED_FOR_CONSTRUCT_HELDOUT_AFTER_INDEPENDENT_REVIEW')
  self.assertIn('Do not call this construct-heldout validation',self.split['rejection_reason'])
 def test_static_coverage_limitations_are_explicit(self):
  a=self.audit['current_split_assessment']
  self.assertEqual(a['hd_model_arms_below_two_static_feature_keys'],8)
  self.assertEqual(a['hd_model_arms_with_zero_static_feature_keys'],0)
  self.assertEqual(a['static_coverage_is_full_grid'],'No')
if __name__=='__main__':unittest.main()
