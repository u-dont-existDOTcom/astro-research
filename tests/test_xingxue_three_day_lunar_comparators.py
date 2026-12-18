import unittest
from fractions import Fraction
from tools.timing_tests.xingxue_three_day_lunar_comparators import (
    LODGE_ORDER, xingxue_lodge_step_comparators, yuheng_lunar_region,
)


class ThreeDayComparatorsTests(unittest.TestCase):
    def test_original_tail_fixture_distinguishes_comparators(self):
        rows = xingxue_lodge_step_comparators("尾")["rows"]
        self.assertEqual([k for k, v in rows.items()
                          if v["matches_printed_tail_example"]],
                         ["inclusive_three_lodges_front_increasing"])
        row = rows["inclusive_three_lodges_front_increasing"]
        self.assertEqual((row["front"], row["back"]), ("斗", "房"))

    def test_all_lodges_and_unselected_chronology(self):
        self.assertEqual(len(set(LODGE_ORDER)), 28)
        for k, lodge in enumerate(LODGE_ORDER):
            result = xingxue_lodge_step_comparators(lodge)
            row = result["rows"]["inclusive_three_lodges_front_increasing"]
            self.assertEqual(row["front"], LODGE_ORDER[(k+2) % 28])
            self.assertEqual(row["back"], LODGE_ORDER[(k-2) % 28])
            self.assertIsNone(result["chronological_direction_selected"])
            self.assertIsNone(result["xudaozang_binding_selected"])
            if lodge != "尾":
                self.assertIsNone(row["matches_printed_tail_example"])

    def test_source_arc_wrap_and_edges(self):
        for actor, strict, inclusive in ((0, True, True), (45, False, True),
                                          (315, False, True), (314, False, False),
                                          (316, True, True)):
            row = yuheng_lunar_region(moon=0, actor=actor, full_circle=360)
            self.assertEqual(row["strict_45_candidate"], strict)
            self.assertEqual(row["inclusive_45_candidate"], inclusive)
            self.assertIsNone(row["endpoint_policy_selected"])

    def test_full_circle_requires_explicit_units(self):
        row = yuheng_lunar_region(moon=0, actor=320, full_circle=Fraction(1461,4))
        self.assertEqual(row["distance_source_units"], Fraction(181,4))
        self.assertFalse(row["inclusive_45_candidate"])
        self.assertTrue(yuheng_lunar_region(moon=0, actor=320, full_circle=360)
                        ["inclusive_45_candidate"])

    def test_invalid_values(self):
        for params in (dict(moon=0, actor=0, full_circle=90),
                       dict(moon=-1, actor=0, full_circle=360),
                       dict(moon=0, actor=360, full_circle=360),
                       dict(moon=True, actor=0, full_circle=360)):
            with self.assertRaises(ValueError):
                yuheng_lunar_region(**params)
        with self.assertRaises(ValueError):
            xingxue_lodge_step_comparators("unknown")
