import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUTPUT_PATH = ROOT / "tools/astrohd/reference/research/life_patterns_source_feature_semantic_adjudication_v01.json"
SCRIPT_PATH = ROOT / "tools/astrohd/scripts/build_life_patterns_source_feature_semantic_adjudication_v01.py"
AUDIT_PATH = ROOT / "tools/astrohd/reference/research/life_patterns_source_feature_semantic_equivalence_audit_v03.json"

SPEC = importlib.util.spec_from_file_location("source_semantic_adjudication_v01_builder", SCRIPT_PATH)
BUILDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILDER)


class LifePatternsSourceFeatureSemanticAdjudicationV01Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(OUTPUT_PATH.read_text(encoding="utf-8"))
        cls.items = cls.data["items"]
        cls.by_feature = {x["feature_id"]: x for x in cls.items}
        cls.audit = json.loads(AUDIT_PATH.read_text(encoding="utf-8"))

    def test_builder_is_reproducible(self):
        self.assertEqual(BUILDER.build(), self.data)

    def test_exact_33_feature_67_pair_coverage(self):
        self.assertEqual(len(self.items), 33)
        self.assertEqual(len(self.by_feature), 33)
        self.assertEqual(self.data["counts"]["pairwise_comparisons"], 67)
        self.assertEqual(sum(self.data["counts"]["pair_counts"].values()), 67)
        self.assertEqual(self.data["counts"]["pair_counts"], {
            "PTOLEMY_LILLY": 25,
            "PTOLEMY_HD": 25,
            "LILLY_HD": 17,
        })

    def test_vocabulary_only_aspiration_is_not_counted_as_an_active_ptolemy_model_overlap(self):
        rows = self.data["non_active_source_vocabulary_crossovers"]
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual(row["feature_id"], "aspiration")
        self.assertEqual(row["status"], "NOT_AN_ACTIVE_PTOLEMY_PROFILE_COMPARISON")
        self.assertNotIn("aspiration", self.by_feature)

    def test_pairwise_coverage_matches_original_audit(self):
        expected = {}
        for row in self.audit["items"]:
            if len(row["families_using_key"]) > 1:
                expected[row["feature_id"]] = len(row["families_using_key"]) * (len(row["families_using_key"]) - 1) // 2
        actual = {x["feature_id"]: len(x["pairwise_adjudications"]) for x in self.items}
        self.assertEqual(actual, expected)

    def test_all_pairwise_statuses_are_explicit_and_unpooled(self):
        allowed = {
            "SAME_OBSERVABLE_CORE",
            "NARROWER_OBSERVABLE_OVERLAP",
            "ADJACENT_DISTINCT",
            "NON_EQUIVALENT",
        }
        for item in self.items:
            for pair in item["pairwise_adjudications"]:
                self.assertIn(pair["status"], allowed)
                self.assertTrue(pair["rationale"].strip())
                self.assertEqual(pair["shared_score_permission"], "NOT_AUTHORIZED")
                self.assertTrue(pair["measurement_implication"].strip())

    def test_no_item_is_declared_independently_reviewed_or_validated(self):
        self.assertEqual(self.data["status"], "PROVISIONAL_TEXTUAL_ADJUDICATION_NOT_INDEPENDENTLY_REVIEWED")
        for item in self.items:
            self.assertEqual(item["source_semantic_status"], "PROVISIONAL_TEXTUAL_ADJUDICATION_PENDING_INDEPENDENT_REVIEW")
            self.assertEqual(item["scoring_or_pooling"], "NOT_AUTHORIZED")
            self.assertTrue(item["review_note"])

    def test_condition_presence_is_recorded_separately_from_semantic_status(self):
        for item in self.items:
            summary = item["condition_summary"]
            self.assertIn("appears_in_both_condition_sets", summary["ptolemy"])
            self.assertIn("appears_in_both_condition_sets", summary["lilly"])
            self.assertIn("direct_rule_ids", summary["hd"])
            self.assertIn("proxy_rule_ids", summary["hd"])
            self.assertTrue(summary["ptolemy"]["interpretation_limit"])
            self.assertTrue(summary["lilly"]["interpretation_limit"])
            self.assertTrue(summary["hd"]["interpretation_limit"])
            self.assertTrue(summary["ptolemy"]["coding_note"])
            self.assertTrue(summary["lilly"]["coding_note"])
            for row in summary["ptolemy"]["dignified_occurrences"] + summary["ptolemy"]["opposite_occurrences"]:
                self.assertIn("operational_map_code", row)
                self.assertNotIn("value", row)
            for row in summary["lilly"]["strong_occurrences"] + summary["lilly"]["weak_occurrences"]:
                self.assertIn("operational_map_code", row)
                self.assertNotIn("value", row)

    def test_known_condition_overlap_examples_are_preserved(self):
        # These examples prevent a false universal strong/weak or dignified/opposite polarity.
        for feature in ("boasting", "deception", "pleasure", "work"):
            self.assertTrue(self.by_feature[feature]["condition_summary"]["ptolemy"]["appears_in_both_condition_sets"], feature)
        for feature in ("boasting", "solitude", "trust_caution"):
            self.assertTrue(self.by_feature[feature]["condition_summary"]["lilly"]["appears_in_both_condition_sets"], feature)

    def test_deception_remains_excluded_from_candidate_bank(self):
        bank = json.loads((ROOT / "tools/astrohd/reference/research/life_patterns_model_feature_candidate_items_v04.json").read_text(encoding="utf-8"))
        self.assertNotIn("deception", {x["feature_id"] for x in bank["items"]})
        self.assertEqual(self.by_feature["deception"]["candidate_measurement_decision"], "EXCLUDED_FROM_SELF_REPORT_CANDIDATE_BANK")

    def test_known_non_equivalent_bridges_are_not_pooled(self):
        expected = {
            ("faultfinding", "PTOLEMY_HD"),
            ("faultfinding", "LILLY_HD"),
            ("talk", "PTOLEMY_HD"),
            ("talk", "LILLY_HD"),
            ("trust_caution", "PTOLEMY_HD"),
            ("trust_caution", "LILLY_HD"),
        }
        actual = {
            (item["feature_id"], pair["pair"])
            for item in self.items
            for pair in item["pairwise_adjudications"]
            if pair["status"] == "NON_EQUIVALENT"
        }
        self.assertTrue(expected.issubset(actual))

    def test_source_provenance_and_edition_conflict_are_explicit(self):
        sources = self.data["source_register"]
        self.assertIn("Tetrabiblos", sources["ptolemy"]["work"])
        self.assertIn("1940", sources["ptolemy"]["translation_witness"])
        self.assertIn("second edition", sources["lilly"]["edition"])
        self.assertIn("World Astrology", sources["lilly"]["operational_map_witness"])
        self.assertIn("conflict", sources["lilly"]["edition"])
        self.assertIn("CVII", sources["lilly"]["method_chapter"])
        self.assertIn("CVIII", sources["lilly"]["profile_chapter"])
        self.assertIn("not a standalone natal personality algorithm", sources["lilly"]["source_method_limit"])
        self.assertIn("secondary", sources["human_design"]["source_limit"].casefold())
        self.assertTrue(sources["human_design"]["map_limitations"])

    def test_no_private_participant_or_birth_data(self):
        serialized = json.dumps(self.data, ensure_ascii=False).casefold()
        for forbidden in ("zz-test-person-name-01", "2099-12-31", "23:59", "zz-test-collaborator-02", "zz-test-chart-subject-03"):
            self.assertNotIn(forbidden, serialized)


if __name__ == "__main__":
    unittest.main()
