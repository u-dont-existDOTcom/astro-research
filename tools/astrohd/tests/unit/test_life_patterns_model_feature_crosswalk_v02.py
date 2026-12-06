"""Independent-review corrections for the model-feature/question crosswalk."""
from __future__ import annotations
import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
R=ROOT/'tools/astrohd/reference/research'
class ModelFeatureCrosswalkV02Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=json.loads((R/'life_patterns_model_feature_question_crosswalk_v02.json').read_text())
  cls.bank=json.loads((R/'life_patterns_comprehensive_question_bank_v02.json').read_text())
  cls.features=cls.d['shared_features']+cls.d['hd_specific_features']
  cls.qids={q['id'] for g in cls.bank['questions'].values() for q in g}
 def test_feature_registry_and_question_ids_are_complete(self):
  self.assertEqual(len(self.d['shared_features']),37)
  self.assertEqual(len(self.d['hd_specific_features']),22)
  self.assertEqual(len({x['feature_id'] for x in self.features}),59)
  for f in self.features:
   self.assertTrue(set(f['direct_question_ids']+f['adjacent_question_ids']).issubset(self.qids),f['feature_id'])
   self.assertEqual(f['scoring_status'],'NO_SCORING_FROM_THIS_CROSSWALK')
 def test_sociality_and_solitude_share_one_indicator(self):
  by={x['feature_id']:x for x in self.features}
  self.assertEqual(by['sociability']['direct_indicator_group'],'SOCIALITY_SOLITUDE_BIPOLAR')
  self.assertEqual(by['solitude']['direct_indicator_group'],'SOCIALITY_SOLITUDE_BIPOLAR')
  self.assertEqual(by['sociability']['direct_question_ids'],['TF1-A0'])
  self.assertEqual(by['solitude']['direct_question_ids'],['TF1-A0'])
  self.assertEqual(by['sociability']['independent_indicator_count'],1)
 def test_unmapped_question_items_account_for_the_whole_bank(self):
  mapped={q for f in self.features for q in f['direct_question_ids']+f['adjacent_question_ids']}
  unmapped={x['question_id'] for x in self.d['unmapped_question_items']}
  self.assertEqual(mapped|unmapped,self.qids)
  self.assertFalse(mapped&unmapped)
  self.assertEqual(self.d['coverage_summary']['mapped_distinct_question_ids'],len(mapped))
  self.assertEqual(self.d['coverage_summary']['unmapped_question_item_count'],len(unmapped))
 def test_life_circumstance_and_mystery_items_not_scored_as_traits(self):
  used={q for f in self.features for q in f['direct_question_ids']+f['adjacent_question_ids']}
  for q in ('HOME','BONDS','VOCATION','STATUS','RESOURCES','PARENTING','MYSTERY'):
   self.assertNotIn(q,used)
 def test_anger_risk_spending_and_reputation_gaps_are_not_proxies(self):
  by={x['feature_id']:x for x in self.features}
  for fid in ('anger','confrontation','harshness','lavish_spending','boasting','faultfinding','modesty','risk','cheerfulness','timidity','trust_caution','projection_expectations','unsolicited_recognition','mood_social_expression','status_ladder','competition_win','notice_needs'):
   self.assertEqual(by[fid]['coverage_status'],'NOT_COVERED',fid)
 def test_aspiration_is_not_a_western_selector_feature_and_hd_equivalence_unresolved(self):
  aspiration=next(x for x in self.d['shared_features'] if x['feature_id']=='aspiration')
  self.assertFalse(aspiration['western_selector_uses_feature'])
  self.assertTrue(aspiration['hd_archetype_uses_feature'])
  for f in self.d['shared_features']:
   if f['hd_archetype_uses_feature']:
    self.assertEqual(f['hd_western_semantic_equivalence'],'NOT_ADJUDICATED_SAME_KEY_DOES_NOT_PROVE_SAME_HISTORICAL_CONSTRUCT')
 def test_deception_not_admissible_from_self_report(self):
  f=next(x for x in self.d['shared_features'] if x['feature_id']=='deception')
  self.assertEqual(f['coverage_status'],'NOT_ADMISSIBLE_FROM_SELF_REPORT')
  self.assertIn('NOT_ADMISSIBLE_FROM_SELF_REPORT',f['self_report_quality_flags'])
 def test_current_bank_is_not_split_ready(self):
  self.assertEqual(self.d['partition_status']['status'],'NOT_SPLIT_READY_WITH_CURRENT_83_ITEM_BANK')
  self.assertFalse(self.d['partition_status']['assigned'])
if __name__=='__main__':unittest.main()
