from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from ziwei_natal_core import natal_core
from ziwei_classical_cycles import ZiWeiCycleInput, calculate_cycles
from ziwei_annual_stars import calculate_annual_star_branches
from ziwei_annual_clause_bindings import (
    bind_all_annual_branch_clauses,
    bind_annual_branch_clause_coordinates,
    build_chart_variable_snapshot,
)


class ZiWeiAnnualClauseBindingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads(
            (ROOT / "tools" / "timing_tests" / "ziwei_classical_outcome_rules.json").read_text(encoding="utf-8")
        )

    def fixture(self, age=3, current_year_branch=0):
        natal = natal_core(0, 0, 1, 1, 0, leap_policy="same")
        cycles = calculate_cycles(ZiWeiCycleInput(
            natal_palace_branches=natal.palace_branches,
            gender="male",
            birth_year_polarity="yang",
            five_element_bureau=natal.bureau,
            birth_year_branch=natal.year_branch,
            current_nominal_age=age,
            current_year_branch=current_year_branch,
        ))
        annual = calculate_annual_star_branches(
            current_year_branch,
            natal.year_branch,
            current_year_stem=0,
        )
        return natal, cycles, annual, build_chart_variable_snapshot(natal, cycles, annual)

    def clause(self, clause_id):
        return next(row for row in self.registry["branch_table_clauses"] if row["clause_id"] == clause_id)

    def test_snapshot_exposes_natal_and_annual_star_layers_separately(self):
        natal, cycles, annual, snapshot = self.fixture()
        self.assertEqual(snapshot.current_year_branch, cycles.tai_sui_branch)
        self.assertEqual(snapshot.current_minor_limit_branch, cycles.minor_branch)
        self.assertEqual(snapshot.tai_sui_palace_index, cycles.tai_sui_palace_index)
        self.assertEqual(snapshot.minor_limit_palace_index, cycles.minor_palace_index)
        self.assertIn("Zi Wei", dict(snapshot.natal_star_branches))
        self.assertIn(("tai_sui", annual.tai_sui), snapshot.annual_star_branches)
        self.assertNotEqual(set(snapshot.natal_star_occupancy_by_branch), set())
        self.assertNotEqual(set(snapshot.annual_star_occupancy_by_branch), set())

    def test_coincident_branch_rule_binds_tai_sui_and_minor_limit(self):
        natal, cycles, annual, snapshot = self.fixture(age=3, current_year_branch=0)
        self.assertEqual(cycles.minor_branch, 0)
        row = bind_annual_branch_clause_coordinates(
            self.clause("v3-子-coincident_tai_sui_small_limit_favorable_heading"), snapshot
        )
        self.assertTrue(row["annual_tai_sui_branch_match"])
        self.assertTrue(row["minor_limit_branch_match"])
        self.assertEqual(row["coordinate_binding_status"], "COORDINATES_MATCH")
        self.assertEqual(row["target_natal_palace_index"], snapshot.natal_palace_by_branch[0])
        self.assertEqual(row["natal_life_palace_index"], 0)
        self.assertFalse(row["complete_source_condition_evaluated"])
        self.assertIsNone(row["event_outcome"])
        self.assertIsNone(row["score"])

    def test_noncoincident_minor_limit_does_not_match_two_coordinate_clause(self):
        natal, cycles, annual, snapshot = self.fixture(age=2, current_year_branch=0)
        self.assertNotEqual(cycles.minor_branch, 0)
        row = bind_annual_branch_clause_coordinates(
            self.clause("v3-子-coincident_tai_sui_small_limit_favorable_heading"), snapshot
        )
        self.assertTrue(row["annual_tai_sui_branch_match"])
        self.assertFalse(row["minor_limit_branch_match"])
        self.assertEqual(row["coordinate_binding_status"], "COORDINATES_DO_NOT_MATCH")

    def test_natal_life_palace_constraint_is_not_inferred_for_every_clause(self):
        natal, cycles, annual, snapshot = self.fixture()
        adverse = bind_annual_branch_clause_coordinates(
            self.clause("v3-子-coincident_tai_sui_small_limit_adverse_heading"), snapshot
        )
        self.assertFalse(adverse["natal_life_branch_match"])
        favorable = bind_annual_branch_clause_coordinates(
            self.clause("v3-子-coincident_tai_sui_small_limit_favorable_heading"), snapshot
        )
        self.assertIsNone(favorable["natal_life_branch_match"])

    def test_annual_star_list_does_not_require_minor_limit_coincidence(self):
        natal, cycles, annual, snapshot = self.fixture(age=2, current_year_branch=0)
        row = bind_annual_branch_clause_coordinates(
            self.clause("v3-子-annual_tai_sui_star_list"), snapshot
        )
        self.assertTrue(row["annual_tai_sui_branch_match"])
        self.assertIsNone(row["minor_limit_branch_match"])
        self.assertEqual(row["coordinate_binding_status"], "COORDINATES_MATCH")

    def test_all_36_clauses_bind_coordinates_without_scoring(self):
        natal, cycles, annual, snapshot = self.fixture()
        results = bind_all_annual_branch_clauses(self.registry, snapshot)
        self.assertEqual(len(results), 36)
        self.assertTrue(all(row["complete_source_condition_evaluated"] is False for row in results))
        self.assertTrue(all(row["event_outcome"] is None and row["score"] is None for row in results))
        self.assertTrue(all(row["brightness_value_available"] is None for row in results))

    def test_source_star_layer_is_natal_and_annual_positions_are_not_substituted(self):
        _, _, _, snapshot = self.fixture()
        row = bind_annual_branch_clause_coordinates(
            self.clause("v3-子-coincident_tai_sui_small_limit_favorable_heading"), snapshot
        )
        self.assertEqual(row["source_star_layer"], "natal")
        self.assertFalse(row["annual_star_layer_used_by_source_clause"])
        self.assertEqual(
            row["source_star_candidates_at_target_branch"],
            snapshot.natal_star_occupancy_by_branch[0],
        )
        self.assertNotEqual(
            row["source_star_candidates_at_target_branch"],
            row["annual_star_candidates_at_target_branch"],
        )

    def test_source_groups_and_miao_diagnostics_are_exposed_without_scoring(self):
        _, _, _, snapshot = self.fixture()
        row = bind_annual_branch_clause_coordinates(
            self.clause("v3-子-coincident_tai_sui_small_limit_favorable_heading"), snapshot
        )
        self.assertEqual(len(row["source_group_bindings"]), 4)
        self.assertTrue(all(x["filter_match_evaluated"] is False for x in row["source_group_bindings"]))
        by_star = {x["raw_star_token"]: x for x in row["per_star_dignity_diagnostics"]}
        self.assertEqual(by_star["天同"]["dignity"]["reported_category"], "旺")
        self.assertFalse(row["per_star_dignity_applied_to_outcome"])
        self.assertIsNone(row["event_outcome"])
        self.assertIsNone(row["score"])

    def test_snapshot_rejects_incoherent_cycle_palace_mapping(self):
        natal, cycles, annual, snapshot = self.fixture()
        bad = type(cycles)(**{**cycles.__dict__, "tai_sui_palace_index": (cycles.tai_sui_palace_index + 1) % 12})
        with self.assertRaises(ValueError):
            build_chart_variable_snapshot(natal, bad, annual)


if __name__ == "__main__":
    unittest.main()
