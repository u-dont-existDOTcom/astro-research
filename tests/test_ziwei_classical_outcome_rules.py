from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "tools" / "timing_tests" / "ziwei_classical_outcome_rules.json"


class ZiWeiClassicalOutcomeRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        cls.sources = cls.registry["source_witnesses"]
        cls.rules = cls.registry["rules"]

    def test_all_rules_have_a_known_source_witness(self) -> None:
        self.assertTrue(self.rules)
        for rule in self.rules:
            self.assertIn(rule["source_id"], self.sources, rule["rule_id"])
            self.assertTrue(rule["source_locator"], rule["rule_id"])
            self.assertTrue(rule["conditions"], rule["rule_id"])
            self.assertIn("empirical_status", rule, rule["rule_id"])
            self.assertIn("limitations", rule, rule["rule_id"])

    def test_twelve_branch_table_is_complete_but_not_scored(self) -> None:
        rows = self.registry["branch_table_coverage"]
        self.assertEqual(
            [row["branch"] for row in rows],
            ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"],
        )
        annual = next(
            rule for rule in self.rules
            if rule["rule_id"] == "quanshu-v3-annual-branch-outcome-matrix"
        )
        self.assertIn("36 source clauses transcribed from Wikisource Vol III", annual["normalization_status"])
        self.assertIn("Nanyang Hall seven-volume Vol V", annual["normalization_status"])
        self.assertEqual(annual["source_witness_ids"], ["quanshu_volume_3", "nanyang_seven_volume_vol5"])
        self.assertEqual(annual["empirical_status"], "not tested")
        clauses = self.registry["branch_table_clauses"]
        self.assertEqual(len(clauses), 36)
        self.assertEqual(len({row["clause_id"] for row in clauses}), 36)
        for branch in ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]:
            group = [row for row in clauses if row["annual_branch"] == branch]
            self.assertEqual(len(group), 3, branch)
            self.assertEqual({row["clause_type"] for row in group}, {
                "coincident_tai_sui_small_limit_favorable_heading",
                "coincident_tai_sui_small_limit_adverse_heading",
                "annual_tai_sui_star_list",
            })
            self.assertTrue(all(row["source_text"] and row["source_locator"] for row in group))
            self.assertTrue(all(row["empirical_status"] == "not tested" for row in group))
            self.assertEqual(group[0]["source_alternatives"][0]["source_id"], "nanyang_seven_volume_vol5")
            self.assertTrue(all(row["source_alternatives"][0]["source_text"] for row in group))

    def test_daily_hourly_rules_are_coordinates_not_event_algorithms(self) -> None:
        rule = next(
            rule for rule in self.rules
            if rule["rule_id"] == "iztro-v2-6-5-flow-day-hour-palaces"
        )
        self.assertEqual(rule["rule_type"], "modern_timing_coordinate")
        self.assertEqual(rule["source_id"], "iztro_setup_v2_6_5")
        self.assertIn("not a verified Vol II/III classical", " ".join(rule["conditions"]))
        self.assertTrue(any("minute" in item for item in rule["limitations"]))

    def test_competing_monthly_stem_variants_are_preserved(self) -> None:
        variants = self.registry["competing_variants"]
        monthly = next(row for row in variants if row["axis"] == "monthly Four Transformations stem")
        self.assertIn("use the monthly palace stem", monthly["variants"])
        self.assertIn("derive the monthly stem by the Five Tigers method", monthly["variants"])
        self.assertEqual(monthly["source_ids"], ["iztro_setup_v2_6_2"])

    def test_school_specific_flow_qu_is_not_universalized(self) -> None:
        variants = self.registry["competing_variants"]
        flow_qu = next(row for row in variants if row["axis"] == "transit-star family")
        self.assertTrue(any("Zhongzhou" in value for value in flow_qu["variants"]))
        self.assertIn("do not add Flow Qu to every chart by default", flow_qu["distinction"])

    def test_ethical_modifier_is_explicitly_excluded(self) -> None:
        rule = next(
            rule for rule in self.rules
            if rule["rule_id"] == "quanshu-v3-ethical-mitigation"
        )
        self.assertEqual(rule["scoring_status"], "excluded")
        self.assertIn("measurable predictive feature", rule["limitations"][0])

    def test_no_new_candidate_is_marked_validated_or_scored(self) -> None:
        self.assertIn("No empirical validation", self.registry["status"])
        for rule in self.rules:
            self.assertNotIn("validated", rule["empirical_status"])
            self.assertNotIn("scored", rule.get("scoring_status", ""))
        self.assertTrue(any("No new Zi Wei candidate is scored" in item for item in self.registry["not_admitted"]))

    def test_childhood_and_minor_limit_subperiods_are_separate(self) -> None:
        childhood = next(
            rule for rule in self.rules
            if rule["rule_id"] == "quanshu-v2-childhood-limit"
        )
        minor = next(
            rule for rule in self.rules
            if rule["rule_id"] == "quanshu-v3-minor-limit-six-month-split"
        )
        major = next(
            rule for rule in self.rules
            if rule["rule_id"] == "quanshu-v3-north-south-dipper-five-year-split"
        )
        self.assertEqual(childhood["timing_scope"], "childhood_age_limit")
        self.assertEqual(minor["temporal_resolution"], "six-month segment")
        self.assertEqual(major["temporal_resolution"], "five-year segment")

    def test_nanyang_witness_material_variants_are_explicit(self) -> None:
        variants = self.registry["branch_table_witness_variants"]
        self.assertEqual(len(variants), 12)
        by_id = {row["clause_id"]: row["difference"] for row in variants}
        self.assertIn("adds 壬", by_id["v3-子-coincident_tai_sui_small_limit_adverse_heading"])
        self.assertIn("material star-and-stem assignment variant", by_id["v3-丑-coincident_tai_sui_small_limit_adverse_heading"])
        self.assertIn("破财", by_id["v3-巳-coincident_tai_sui_small_limit_favorable_heading"])
        self.assertIn("发财", by_id["v3-巳-coincident_tai_sui_small_limit_favorable_heading"])
        self.assertIn("戊生人", by_id["v3-戌-coincident_tai_sui_small_limit_adverse_heading"])
        self.assertIn("戌生人", by_id["v3-戌-coincident_tai_sui_small_limit_adverse_heading"])

    def test_zi_hour_ten_ke_rule_is_not_collapsed_into_modern_rollover(self) -> None:
        rule = next(
            rule for rule in self.rules
            if rule["rule_id"] == "quanshu-v3-zi-hour-ten-ke-split"
        )
        self.assertEqual(rule["rule_type"], "birth_clock_boundary")
        self.assertIn("ten-ke", rule["outcome_summary"])
        self.assertTrue(any("modern clock minutes" in item for item in rule["limitations"]))
        alt = rule["source_alternatives"][0]
        self.assertEqual(alt["source_id"], "shidian_guji_new_carving_vol5")
        self.assertIn("上五刻", alt["source_text"])
        self.assertIn("下五刻", alt["source_text"])

    def test_zhou_deyuan_book_is_only_a_pending_bibliographic_lead(self) -> None:
        candidate = next(
            row for row in self.registry["pending_candidates"]
            if row["candidate_id"] == "zhou-deyuan-manual-lead"
        )
        self.assertEqual(candidate["admission_status"], "NOT_ADMITTED")
        self.assertEqual(candidate["discovery_status"], "PENDING_AUTHORIZED_SOURCE")
        self.assertIsNone(self.sources["zhou_deyuan_bibliographic_lead"]["url"])
        self.assertFalse(self.registry.get("modern_timing_systems"))

    def test_registry_contains_no_personal_outcome_package(self) -> None:
        serialized = json.dumps(self.registry, ensure_ascii=False).lower()
        self.assertNotIn("private interview response", serialized)
        self.assertNotIn("individual event chronology", serialized)


if __name__ == "__main__":
    unittest.main()
