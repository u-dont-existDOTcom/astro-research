"""Regression tests for the current model-feature/question coverage audit."""
from __future__ import annotations
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CROSSWALK = ROOT / "tools/astrohd/reference/research/life_patterns_model_feature_question_crosswalk_v01.json"
BANK = ROOT / "tools/astrohd/reference/research/life_patterns_comprehensive_question_bank_v02.json"

class ModelFeatureQuestionCrosswalkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(CROSSWALK.read_text())
        cls.bank = json.loads(BANK.read_text())
        cls.question_ids = {q["id"] for group in cls.bank["questions"].values() for q in group}
        cls.features = cls.data["shared_features"] + cls.data["hd_specific_features"]

    def test_exact_model_feature_vocabularies_are_preserved(self):
        self.assertEqual(len(self.data["shared_features"]), 37)
        self.assertEqual(len(self.data["hd_specific_features"]), 22)
        self.assertEqual(len({x["feature_id"] for x in self.features}), 59)

    def test_all_question_ids_resolve_and_no_feature_is_scored_here(self):
        for feature in self.features:
            for key in ("direct_question_ids", "adjacent_question_ids"):
                self.assertTrue(set(feature[key]).issubset(self.question_ids), (feature["feature_id"], key))
            self.assertEqual(feature["scoring_status"], "NO_SCORING_FROM_THIS_CROSSWALK")
            self.assertIsNotNone(feature["measurement_limit"])

    def test_coverage_summary_matches_feature_rows(self):
        s = self.data["coverage_summary"]
        self.assertEqual(s["all_59"], {
            "total": 59,
            "direct_but_limited": 13,
            "partial_or_adjacent": 35,
            "not_covered": 10,
            "not_admissible_from_self_report": 1,
        })
        self.assertEqual(s["direct_feature_module_counts"], {
            "requires_optional_topic_for_direct_coverage": 7,
            "requires_conditional_probe_for_direct_coverage": 1,
            "has_core_or_supplemental_direct_item": 6,
        })

    def test_question_overlap_distinguishes_scoring_from_contamination(self):
        overlap = self.data["question_overlap"]
        self.assertEqual(overlap["directly_measured_feature_count"], 13)
        self.assertEqual(overlap["direct_scoring_components_with_at_least_one_directly_measured_feature"], 12)
        self.assertEqual(overlap["potential_contamination_component_count"], 12)
        largest = max(c["feature_count"] for c in overlap["potential_contamination_components"])
        self.assertEqual(largest, 48)

    def test_split_is_not_falsely_frozen(self):
        split = self.data["partition_status"]
        self.assertFalse(split["assigned"])
        self.assertEqual(split["status"], "NOT_SPLIT_READY")

    def test_selector_controls_are_separate_from_behavioral_models(self):
        models = self.data["current_selector_registry"]["models"]
        by_name = {x["family"]: x for x in models}
        self.assertEqual(sum(x["selector_count"] for x in models if x["family"].startswith("HD")), 121)
        self.assertEqual(sum(x["selector_count"] for x in models if x["family"].startswith("Western")), 1153)
        self.assertFalse(by_name["HD contextual/structural baseline"]["primary_behavior_model"])
        self.assertFalse(by_name["Western direct-sign baseline"]["primary_behavior_model"])

    def test_deception_is_not_scored_from_self_report(self):
        deception = next(x for x in self.data["shared_features"] if x["feature_id"] == "deception")
        self.assertEqual(deception["coverage_status"], "NOT_ADMISSIBLE_FROM_SELF_REPORT")
        self.assertEqual(deception["direct_question_ids"], [])
        self.assertEqual(deception["candidate_new_question_not_validated"], None)

if __name__ == "__main__":
    unittest.main()
