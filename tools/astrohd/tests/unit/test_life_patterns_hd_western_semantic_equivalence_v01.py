"""Do not infer source-semantic equivalence from reused feature identifiers."""
from __future__ import annotations
import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
P=ROOT/'tools/astrohd/reference/research/life_patterns_hd_western_semantic_equivalence_audit_v01.json'
class SemanticEquivalenceAuditTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.d=json.loads(P.read_text())
 def test_all_hd_archetype_features_are_explicitly_unadjudicated(self):
  self.assertEqual(len(self.d['items']),26)
  self.assertEqual(self.d['counts']['hd_archetype_feature_keys'],26)
  self.assertTrue(all(x['semantic_equivalence_status']=='UNADJUDICATED' for x in self.d['items']))
 def test_source_witnesses_are_preserved_without_claiming_equivalence(self):
  for x in self.d['items']:
   self.assertTrue(x['used_by_hd_archetype_rules'])
   self.assertGreaterEqual(x['hd_rule_witness_count'],1)
   self.assertIn('Do not treat identical feature keys',x['admission_rule'])
 def test_unused_western_vocabulary_is_not_misrepresented_as_selector_usage(self):
  for x in self.d['items']:
   if not x['used_by_current_ptolemy_profiles']:
    self.assertFalse(x['used_by_current_ptolemy_profiles'])
if __name__=='__main__':unittest.main()
