"""The two-form assignment is a mathematical candidate, not a frozen instrument."""
from __future__ import annotations
import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
R=ROOT/'tools/astrohd/reference/research'
class TwoFormCandidateV02Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.items=json.loads((R/'life_patterns_model_feature_candidate_items_v02.json').read_text())
  cls.split=json.loads((R/'life_patterns_two_form_split_candidate_v02.json').read_text())
 def test_58_unique_items_and_no_deception_self_report(self):
  items=self.items['items']
  self.assertEqual(len(items),58)
  self.assertEqual(len({x['feature_id'] for x in items}),58)
  self.assertNotIn('deception',{x['feature_id'] for x in items})
  self.assertTrue(all(x['candidate_status']=='NEW_WORDING_NOT_COGNITIVELY_TESTED' for x in items))
  self.assertTrue(all(x['coding_status']=='NO_FROZEN_POSITIVE_NEGATIVE_MIXED_UNKNOWN_RULE' for x in items))
 def test_two_forms_are_29_each_and_disjoint(self):
  forms=self.split['forms'];a=set(forms['A']['feature_ids']);b=set(forms['B']['feature_ids'])
  self.assertEqual(len(a),29);self.assertEqual(len(b),29)
  self.assertFalse(a&b);self.assertEqual(len(a|b),58)
  self.assertEqual(self.split['form_counts'],{'A_development':29,'B_held_out':29})
 def test_model_family_and_domain_coverage_balanced(self):
  c=self.split['coverage']
  self.assertEqual(c['hd_archetype_26'],{'form_a':13,'form_b':13,'total':26})
  self.assertEqual(c['hd_specific_22'],{'form_a':11,'form_b':11,'total':22})
  for key in ('ptolemy_selector_used_features','lilly_selector_used_features','ptolemy_rational_profile_features','ptolemy_sensory_affective_profile_features'):
   self.assertEqual(c[key]['form_a']+c[key]['form_b'],c[key]['total'])
   self.assertLessEqual(abs(c[key]['form_a']-c[key]['form_b']),1)
  self.assertEqual(c['lilly_selector_used_features']['total'],24)
  self.assertEqual(c['lilly_selector_used_features']['form_a'],12)
  self.assertEqual(c['lilly_selector_used_features']['form_b'],12)
  self.assertTrue(self.split['coverage_is_code_key_balance_not_semantic_equivalence'])
  self.assertEqual(self.split['source_semantic_equivalence_status'],'UNADJUDICATED_FOR_ALL_CROSS_FAMILY_OVERLAPS')
  for domain in c['hd_specific_domains'].values():
   self.assertEqual(domain['form_a']+domain['form_b'],domain['total'])
   self.assertLessEqual(abs(domain['form_a']-domain['form_b']),1)
 def test_every_western_profile_has_at_least_two_features_in_each_form(self):
  profiles=self.split['western_profile_coverage']
  for family in ('ptolemy','lilly'):
   for p in profiles[family]:
    self.assertGreaterEqual(p['form_a'],2,(family,p))
    self.assertGreaterEqual(p['form_b'],2,(family,p))
 def test_no_claim_of_replication_or_freeze(self):
  self.assertEqual(self.split['status'],'CANDIDATE_NOT_FROZEN_NOT_FOR_PARTICIPANT_USE')
  self.assertIn('Not provided',self.split['validation_distinctions']['item_level_replication'])
  self.assertIn('not proof of construct independence',self.split['validation_distinctions']['feature_key_heldout_candidate'])
  self.assertIn('fresh independent participant cohort',self.split['validation_distinctions']['multi_person_validation'])
if __name__=='__main__':unittest.main()
