"""Whole-related-construct-cluster 29/29 feature-key partition candidate."""
from __future__ import annotations
import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
R=ROOT/'tools/astrohd/reference/research'
class TwoFormCandidateV03Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.items=json.loads((R/'life_patterns_model_feature_candidate_items_v03.json').read_text())
  cls.split=json.loads((R/'life_patterns_two_form_split_candidate_v03.json').read_text())
 def test_58_items_and_no_deception_self_report(self):
  rows=self.items['items']
  self.assertEqual(len(rows),58)
  self.assertEqual(len({x['feature_id'] for x in rows}),58)
  self.assertNotIn('deception',{x['feature_id'] for x in rows})
  self.assertTrue(all(x['candidate_status']=='NEW_WORDING_NOT_COGNITIVELY_TESTED' for x in rows))
  self.assertEqual(self.items['status'],'REVIEWED_NOT_READY_MATERIAL_REVISION_REQUIRED')
  self.assertEqual(self.items['review_summary']['material_revision_or_split'],54)
  self.assertTrue(all(x['coding_status']=='NO_FROZEN_POSITIVE_NEGATIVE_MIXED_UNKNOWN_RULE' for x in rows))
 def test_forms_are_exactly_29_and_disjoint(self):
  forms=self.split['forms'];a=set(forms['A']['feature_ids']);b=set(forms['B']['feature_ids'])
  self.assertEqual((len(a),len(b)),(29,29))
  self.assertFalse(a&b);self.assertEqual(a|b,{x['feature_id'] for x in self.items['items']})
 def test_all_related_construct_clusters_stay_within_one_form(self):
  self.assertTrue(self.split['whole_related_construct_clusters_preserved'])
  self.assertEqual(self.split['related_construct_clusters_crossing_forms'],{})
  self.assertEqual(len(self.split['indivisible_components']),10)
  for name,entry in self.split['related_construct_cluster_assignments'].items():
   self.assertIn(entry['form'],('A','B'))
   self.assertTrue(entry['feature_ids'])
 def test_source_profile_coverage_is_at_least_two_per_form(self):
  for family in ('ptolemy','lilly'):
   for profile in self.split['western_profile_coverage'][family]:
    self.assertGreaterEqual(profile['form_a'],2,(family,profile))
    self.assertGreaterEqual(profile['form_b'],2,(family,profile))
  self.assertGreaterEqual(self.split['minimum_source_profile_features_per_form'],2)
 def test_model_family_coverage_and_hd_domain_balance_are_explicit(self):
  c=self.split['coverage']
  self.assertEqual(c['ptolemy_selector_used_features'],{'form_a':18,'form_b':17,'total':35})
  self.assertEqual(c['lilly_selector_used_features'],{'form_a':12,'form_b':12,'total':24})
  self.assertEqual(c['hd_archetype_26'],{'form_a':15,'form_b':11,'total':26})
  self.assertEqual(c['hd_specific_22'],{'form_a':11,'form_b':11,'total':22})
  for d in c['hd_specific_domains'].values():
   self.assertGreaterEqual(d['form_a'],1)
   self.assertGreaterEqual(d['form_b'],1)
  self.assertEqual(c['family_balance_objective']['sum_absolute_differences'],5)
 def test_not_a_frozen_or_validated_construct_holdout(self):
  self.assertEqual(self.split['status'],'REJECTED_FOR_CONSTRUCT_HELDOUT_AFTER_INDEPENDENT_REVIEW')
  self.assertIn('one connected leakage component',self.split['rejection_reason'])
  self.assertTrue(self.split['coverage_is_code_key_balance_not_semantic_equivalence'])
  self.assertEqual(self.split['source_semantic_equivalence_status'],'UNADJUDICATED_FOR_ALL_CROSS_FAMILY_OVERLAPS')
  self.assertIn('not proof of construct independence',self.split['validation_distinctions']['feature_key_heldout_candidate'])
  self.assertIn('Not provided',self.split['validation_distinctions']['item_level_replication'])
if __name__=='__main__':unittest.main()
