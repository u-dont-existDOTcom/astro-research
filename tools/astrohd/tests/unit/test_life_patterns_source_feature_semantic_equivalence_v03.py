"""Shared feature keys across astrology traditions must not imply equivalence."""
from __future__ import annotations
import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
P=ROOT/'tools/astrohd/reference/research/life_patterns_source_feature_semantic_equivalence_audit_v03.json'
class SourceFeatureSemanticEquivalenceTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=json.loads(P.read_text())
 def test_source_families_are_registered(self):
  self.assertEqual(set(self.d['sources']),{'ptolemy','lilly','hd'})
  self.assertGreater(self.d['counts']['keys_used_by_multiple_active_model_families'],0)
  self.assertGreater(self.d['counts']['keys_with_source_vocabulary_crossovers'],0)
 def test_every_cross_family_overlap_is_unadjudicated(self):
  for item in self.d['items']:
   if item['source_vocabulary_crossovers']:
    self.assertEqual(item['semantic_equivalence_status'],'UNADJUDICATED_SOURCE_VOCABULARY_CROSSOVER')
    self.assertTrue(all(x['status']=='UNADJUDICATED' for x in item['source_vocabulary_crossovers']))
   if item['active_model_family_overlaps']:
    self.assertTrue(all(x['status']=='UNADJUDICATED' for x in item['active_model_family_overlaps']))
 def test_source_vocabulary_overlap_is_separate_from_active_profile_usage(self):
  aspiration=next(x for x in self.d['items'] if x['feature_id']=='aspiration')
  self.assertTrue(aspiration['ptolemy_source_vocabulary_present'])
  self.assertFalse(aspiration['used_by_current_ptolemy_profiles'])
  self.assertTrue(aspiration['source_vocabulary_crossovers'])
  self.assertEqual(aspiration['semantic_equivalence_status'],'UNADJUDICATED_SOURCE_VOCABULARY_CROSSOVER')
 def test_no_cross_family_pair_is_promoted(self):
  self.assertEqual(self.d['status'],'SOURCE_VOCABULARY_AND_ACTIVE_MODEL_OVERLAPS_NOT_ADJUDICATED')
  self.assertIn('not proof that the two historical authors intended identical constructs',self.d['pairwise_policy']['Ptolemy-Lilly'])
  self.assertIn('not historical equivalence',self.d['pairwise_policy']['Ptolemy-HD-archetype'])
if __name__=='__main__':unittest.main()
