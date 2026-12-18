import unittest
from itertools import product

from tools.timing_tests.ziwei_xudaozang_period_actor_bindings import (
    period_quartet_binding_diagnostic, period_reverse_anchor_comparator,
    period_small_cry_candidates, three_day_locus_evidence,
)


class XudaozangPeriodActorBindingTests(unittest.TestCase):
    def test_conditional_branch_pairs_do_not_preserve_natal_quartet(self):
        result = period_quartet_binding_diagnostic()
        candidates = result["period_branch_pair_candidates"]
        expected = ((2, 8, 5, 11), (8, 2, 5, 11))
        for row, placement in zip(candidates.values(), expected):
            self.assertEqual(tuple(row["conditional_positions"].values()), placement)
            self.assertTrue(row["zhang_yi_opposite"])
            self.assertTrue(row["mao_ren_opposite"])
            self.assertEqual(row["compatible_natal_month_ordinals"], ())
        self.assertIsNone(result["actor_binding_selected"])
        self.assertIsNone(result["branch_as_fixed_position_selected"])

    def test_reverse_anchor_scope_and_direction_for_all_steps(self):
        for step in range(12):
            with self.subTest(step=step):
                result = period_reverse_anchor_comparator(step)
                self.assertEqual(result["period_reverse_candidates"],
                                 {"common_wu": (6-step)%12,
                                  "天刑": (9-step)%12, "天姚": (1-step)%12})
                self.assertEqual(result["natal_anchor_comparators"],
                                 {"天杖": (-step)%12,
                                  "天刑": (9+step)%12, "天姚": (1+step)%12})
                self.assertEqual(result["xing_same_coordinate"], step in (0, 6))
                self.assertEqual(result["yao_same_coordinate"], step in (0, 6))
                self.assertIsNone(result["common_wu_actor_assignment_selected"])
                self.assertIsNone(result["historical_count_index_selected"])

    def test_reverse_unsupplied_step_not_defaulted(self):
        result = period_reverse_anchor_comparator(None)
        self.assertTrue(all(v is None for v in result["period_reverse_candidates"].values()))
        self.assertTrue(all(v is None for v in result["natal_anchor_comparators"].values()))
        self.assertIsNone(result["xing_same_coordinate"])
        self.assertIsNone(result["yao_same_coordinate"])

    def test_small_cry_conventional_candidate_separate_from_natal_actor(self):
        partners = (1, 0, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2)
        for branch, partner in enumerate(partners):
            result = period_small_cry_candidates(branch)
            self.assertEqual(result["conventional_liuhe_candidate"], partner)
            self.assertIsNone(result["natal_cry_identity_selected"])
            self.assertIsNone(result["he_relation_selected"])
        self.assertIsNone(period_small_cry_candidates(None)["conventional_liuhe_candidate"])

    def test_three_day_star_and_migration_conditions_preserve_unknown(self):
        for star, palace in product((None, False, True), repeat=2):
            result = three_day_locus_evidence(auspicious_star_present=star, in_migration_palace=palace)
            self.assertIs(result["auspicious_star_condition"], star)
            self.assertIs(result["migration_palace_condition"], palace)
            expected = {
                (True, True): True, (True, None): None, (None, True): None,
                (None, None): None,
            }.get((star, palace), False)
            self.assertIs(result["both_conditions"], expected)
            self.assertIsNone(result["three_day_definition_selected"])
            self.assertIsNone(result["temporal_index_conversion_selected"])

    def test_invalid_input(self):
        for invalid in (-1, 12, False, "子", 1.0):
            with self.assertRaises(ValueError):
                period_reverse_anchor_comparator(invalid)
            with self.assertRaises(ValueError):
                period_small_cry_candidates(invalid)
        for invalid in (0, 1, "yes"):
            with self.assertRaises(ValueError):
                three_day_locus_evidence(auspicious_star_present=invalid,
                                         in_migration_palace=True)
            with self.assertRaises(ValueError):
                three_day_locus_evidence(auspicious_star_present=False,
                                         in_migration_palace=invalid)
