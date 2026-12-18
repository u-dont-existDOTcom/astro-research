import unittest
from itertools import product

from tools.timing_tests.ziwei_bamboo_limit_atoms import (
    ACTORS, GEOMETRIES, ROSTERS, SOURCE_LOCATORS, bamboo_limit_atoms,
    symbolic_natal_layout_counts,
)
from tools.timing_tests.ziwei_natal_core import principal_star_branches


def b(**changes):
    kwargs = dict(star_branches={
        "Qi Sha": 0, "Po Jun": 4, "Tan Lang": 8, "Ju Men": 9},
        major_branch=0, minor_branch=9, geometry="same_trine_hypothesis",
        star_layer_hypothesis="natal")
    kwargs.update(changes)
    return bamboo_limit_atoms(**kwargs)


class TestBambooLimit(unittest.TestCase):
    def test_source_distinct_rosters_and_reverse_note(self):
        self.assertEqual(ROSTERS["quanshu_two"], ("Qi Sha", "Po Jun"))
        self.assertEqual(ROSTERS["jielan_three"], ("Qi Sha", "Po Jun", "Tan Lang"))
        self.assertEqual(SOURCE_LOCATORS["quanshu_wikisource"]["reverse_reference"], "帝皇局")
        self.assertEqual(SOURCE_LOCATORS["quanshu_shidian"]["reverse_reference"], "帝星局")
        self.assertIsNone(SOURCE_LOCATORS["jielan_edited"]["reverse_reference"])
        self.assertIsNone(b()["reverse_reference_resolved"])
        self.assertIsNone(b()["selected_binding"])
        self.assertIsNone(b()["score"])

    def test_single_anchor_vs_union(self):
        x = b()["roster_bindings"]
        self.assertIs(x["quanshu_two"]["major_all"], True)
        self.assertIs(x["jielan_three"]["major_all"], True)
        self.assertIs(x["jielan_three_plus_ju_men"]["either_limit_all"], False)
        self.assertIs(x["jielan_three_plus_ju_men"]["combined_limit_union_all"], True)
        self.assertIs(x["jielan_three_plus_ju_men"]["both_limits_each_all"], False)
        self.assertIs(b(major_branch=9, minor_branch=9)["major_minor_same_palace_atom"], True)

    def test_strict_trine_and_same_distinct(self):
        x = b(geometry="distinct_trine_hypothesis", major_branch=8)["roster_bindings"]
        self.assertIs(x["quanshu_two"]["major_all"], True)
        self.assertIs(x["jielan_three"]["major_all"], False)
        y = b(geometry="same_only_hypothesis", major_branch=0, minor_branch=4)["roster_bindings"]
        self.assertIs(y["quanshu_two"]["combined_limit_union_all"], True)
        self.assertIs(y["quanshu_two"]["either_limit_all"], False)
        self.assertIs(y["jielan_three"]["combined_limit_union_all"], False)

    def test_explicit_annual_adversity_does_not_overwrite_roster(self):
        x = b(annual_adverse_major=True, annual_adverse_minor=False)
        self.assertIs(x["jielan_annual_union_candidate"], True)
        self.assertIs(x["jielan_annual_either_complete_limit_candidate"], False)
        self.assertIs(x["jielan_annual_each_limit_candidate"], False)
        self.assertIsNone(x["quanshu_extended_union_with_additional_adverse_candidate"])
        self.assertIs(b(annual_adverse_major=False, annual_adverse_minor=False)["jielan_annual_union_candidate"], False)
        self.assertIsNone(b()["jielan_annual_union_candidate"])
        self.assertIs(b(additional_adverse_contact=True)["quanshu_extended_union_with_additional_adverse_candidate"], True)
        self.assertIsNone(x["outcome"])

    def test_missing_or_different_layer_no_silent_placement(self):
        x = b(star_layer_hypothesis="annual", star_branches={"Qi Sha": 0, "Po Jun": 4}, minor_branch=None)
        self.assertEqual(x["star_layer_hypothesis"], "annual")
        self.assertIsNone(x["stars"]["Tan Lang"])
        self.assertIs(x["roster_bindings"]["quanshu_two"]["major_all"], True)
        self.assertIsNone(x["roster_bindings"]["jielan_three"]["major_all"])
        self.assertIsNone(x["roster_bindings"]["jielan_three"]["combined_limit_union_all"])

    def test_all_natal_principal_layout_invariants(self):
        layouts = set()
        for bureau, day in product(range(2, 7), range(1, 31)):
            stars = dict(principal_star_branches(bureau, day))
            q, p, t, j = (stars[s] for s in ACTORS)
            self.assertEqual(((p - q) % 12, (t - q) % 12, (j - q) % 12), (4, 8, 9))
            layouts.add((q, p, t, j))
        self.assertEqual(len(layouts), 12)

    def test_exhaustive_grid_counts(self):
        expected = {
            "same_only_hypothesis": ((0,24,0),(0,0,0),(0,0,0),(0,0,0)),
            "distinct_trine_hypothesis": ((276,300,12),(0,72,0),(0,48,0),(0,0,0)),
            "same_trine_hypothesis": ((756,756,108),(756,756,108),(0,216,0),(0,216,0)),
            "same_trine_opposition_hypothesis": ((756,780,108),(756,756,108),(0,288,0),(0,288,0)),
        }
        fields = ("either_limit_all", "combined_limit_union_all", "both_limits_each_all")
        for geometry in GEOMETRIES:
            r = symbolic_natal_layout_counts(geometry=geometry)
            self.assertEqual(r["kernel_layouts"], 12)
            self.assertEqual(r["symbolic_layout_limit_pairs"], 1728)
            self.assertFalse(r["empirical"])
            self.assertEqual(tuple(tuple(r["counts"][roster][f] for f in fields) for roster in ROSTERS),
                             expected[geometry])

    def test_invalid_inputs(self):
        for changes in ({"major_branch": True}, {"minor_branch": 12},
                        {"geometry": "default"}, {"star_layer_hypothesis": "choose"},
                        {"star_branches": {"Other": 0}}, {"star_branches": {"Qi Sha": 1.2}},
                        {"annual_adverse_major": 1}, {"annual_adverse_minor": "yes"}):
            with self.assertRaises(ValueError):
                b(**changes)
        with self.assertRaises(ValueError):
            symbolic_natal_layout_counts(geometry="default")
