import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BANK_PATH = ROOT / "tools/astrohd/reference/research/life_patterns_model_feature_candidate_items_v04.json"
SCRIPT_PATH = ROOT / "tools/astrohd/scripts/build_life_patterns_model_feature_candidate_items_v04.py"
AUDIT_PATH = ROOT / "tools/astrohd/reference/research/life_patterns_source_feature_semantic_equivalence_audit_v03.json"

SPEC = importlib.util.spec_from_file_location("candidate_items_v04_builder", SCRIPT_PATH)
BUILDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILDER)


class LifePatternsCandidateItemsV04Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
        cls.items = cls.bank["items"]
        cls.by_feature = {item["feature_id"]: item for item in cls.items}
        cls.audit = json.loads(AUDIT_PATH.read_text(encoding="utf-8"))

    def test_builder_output_is_reproducible(self):
        self.assertEqual(BUILDER.build(), self.bank)

    def test_feature_and_question_part_counts(self):
        self.assertEqual(self.bank["item_count"], 58)
        self.assertEqual(len(self.items), 58)
        self.assertEqual(len(self.by_feature), 58)
        self.assertEqual(self.bank["question_part_count"], 63)
        self.assertEqual(sum(len(x["question_parts"]) for x in self.items), 63)

    def test_all_question_parts_have_fixed_anchors_and_defined_scales(self):
        scales = self.bank["response_scales"]
        part_ids = []
        for item in self.items:
            for part in item["question_parts"]:
                part_ids.append(part["question_part_id"])
                self.assertIn(part["response_scale_id"], scales)
                self.assertTrue(part["closed_question"].strip())
                self.assertTrue(part["opportunity_denominator"].strip())
                self.assertTrue(part["follow_up"].strip())
                self.assertEqual(part["question_order"], ["CLOSED_RESPONSE", "NARRATIVE_FOLLOW_UP"])
                period = part["reference_period"]
                question = part["closed_question"].casefold()
                if period == "assessment_task":
                    self.assertIn("at the assessment", question)
                elif period == "current_snapshot":
                    self.assertIn("at the time of the assessment", question)
                else:
                    self.assertIn(part["reference_period_text"].casefold(), question)
        self.assertEqual(len(part_ids), len(set(part_ids)))

    def test_no_active_form_or_construct_partition_survives(self):
        for item in self.items:
            for field in ("form", "partition_role", "related_construct_clusters", "candidate_question"):
                self.assertNotIn(field, item)
        self.assertEqual(self.bank["legacy_split"]["status"], "REJECTED_AS_CONSTRUCT_HELDOUT_VALIDATION")
        self.assertEqual(self.bank["legacy_split"]["active_form_assignments"], "NONE")
        self.assertEqual(self.bank["legacy_split"]["active_partition_assignments"], "NONE")
        self.assertEqual(self.bank["participant_use"], "NOT_PERMITTED")

    def test_source_key_counts_and_deception_exclusion_reconcile(self):
        audit_items = self.audit["items"]
        vocabulary = {x["feature_id"] for x in audit_items if x.get("ptolemy_source_vocabulary_present")}
        ptolemy = {x["feature_id"] for x in audit_items if x.get("used_by_current_ptolemy_profiles")}
        lilly = {x["feature_id"] for x in audit_items if x.get("lilly_profile_indices")}
        self.assertEqual(len(vocabulary), 37)
        self.assertEqual(len(ptolemy), 36)
        self.assertEqual(len(lilly), 25)
        self.assertNotIn("deception", self.by_feature)
        self.assertIn("deception", ptolemy)
        self.assertIn("deception", lilly)
        excluded = {x["feature_id"]: x for x in self.bank["excluded_source_features"]}
        self.assertIn("deception", excluded)
        self.assertIn("stigmatizing", excluded["deception"]["reason"])
        counts = self.bank["count_reconciliation"]
        self.assertEqual(counts["candidate_shared_vocabulary_features"], 36)
        self.assertEqual(counts["candidate_hd_specific_features"], 22)
        self.assertEqual(counts["candidate_feature_records"], 58)

    def test_cross_family_semantics_remain_unadjudicated(self):
        self.assertEqual(self.bank["source_semantic_status"], "CROSS_FAMILY_OVERLAPS_UNADJUDICATED")
        shared = [
            x for x in self.items
            if x["feature_definition_source_family"].startswith("Ptolemy III.13 vocabulary key")
        ]
        hd = [x for x in self.items if x["feature_definition_source_family"] == "HD-specific source map"]
        self.assertEqual(len(shared), 36)
        self.assertEqual(len(hd), 22)
        shared_statuses = {x["source_semantic_equivalence_status"] for x in shared}
        self.assertEqual(shared_statuses, {"UNADJUDICATED_SOURCE_VOCABULARY_CROSSOVER", "SINGLE_FAMILY_OR_UNUSED_VOCABULARY_KEY"})
        self.assertEqual(sum(x["source_semantic_equivalence_status"] == "UNADJUDICATED_SOURCE_VOCABULARY_CROSSOVER" for x in shared), 33)
        self.assertEqual(sum(x["source_semantic_equivalence_status"] == "SINGLE_FAMILY_OR_UNUSED_VOCABULARY_KEY" for x in shared), 3)
        self.assertTrue(all(x["source_semantic_equivalence_status"] == "HD_SPECIFIC_SOURCE_FEATURE" for x in hd))
        self.assertTrue(self.bank["measurement_rules"]["no_cross_family_pooling_before_source_adjudication"])
        self.assertTrue(self.bank["measurement_rules"]["opportunity_denominator_or_explicit_nonopportunity_anchor_required"])

    def test_five_compound_features_are_separate_question_parts(self):
        expected = {"aspiration", "completion_pull", "frankness", "low_consequence_correction", "practical"}
        actual = {fid for fid, item in self.by_feature.items() if len(item["question_parts"]) == 2}
        self.assertEqual(actual, expected)
        for fid in expected:
            self.assertIn("TWO_SEPARATE", self.by_feature[fid]["evidence_plan"]["self_report_role"])
            note = self.by_feature[fid]["evidence_plan"]["scoring_note"].casefold()
            self.assertTrue("separate" in note or "do not combine" in note, fid)

    def test_review_identified_socially_observable_features_need_independent_evidence(self):
        expected = {
            "anger", "harshness", "boasting", "modesty", "faultfinding", "confrontation",
            "cheerfulness", "talk", "eloquence", "verbal_group_guidance", "reliability", "leadership",
        }
        for fid in expected:
            plan = self.by_feature[fid]["evidence_plan"]
            self.assertTrue(plan["independent_evidence_required"], fid)
            self.assertEqual(plan["self_report_role"], "BACKGROUND_ONLY_NOT_SCORED", fid)
        self.assertFalse(self.by_feature["eloquence"]["evidence_plan"]["primary_scored_sources"] == ["SELF_REPORT"])

    def test_other_perception_features_also_require_independent_sources(self):
        expected = {"notice_needs", "persuasion_capacity", "projection_expectations", "unsolicited_recognition"}
        for fid in expected:
            self.assertTrue(self.by_feature[fid]["evidence_plan"]["independent_evidence_required"], fid)

    def test_evidence_classes_are_distinct(self):
        classes = self.bank["evidence_source_classes"]
        self.assertIn("PARTICIPANT_RECALLED_OTHERS_COMMENTS", classes)
        self.assertIn("INDEPENDENT_INFORMANT", classes)
        self.assertIn("not independent", classes["PARTICIPANT_RECALLED_OTHERS_COMMENTS"])
        for item in self.items:
            for source in item["evidence_plan"]["primary_scored_sources"]:
                self.assertIn(source, classes)

    def test_optional_sensitive_items_remain_skippable(self):
        for fid in ("faith_practice", "burst_rest", "mood_social_expression", "selective_disclosure", "trust_caution", "timidity"):
            self.assertTrue(self.by_feature[fid]["participant_may_skip"], fid)
        self.assertEqual(self.bank["recruitment_authorization"], "NONE")
        self.assertEqual(self.bank["scoring_status"], "NO_FROZEN_SCORING_OR_CODING_RULES")

    def test_no_person_specific_or_birth_record_content(self):
        serialized = json.dumps(self.bank, ensure_ascii=False).casefold()
        for forbidden in ("zz-test-person-name-01", "2099-12-31", "23:59", "zz-test-collaborator-02", "zz-test-chart-subject-03"):
            self.assertNotIn(forbidden, serialized)

if __name__ == "__main__":
    unittest.main()
