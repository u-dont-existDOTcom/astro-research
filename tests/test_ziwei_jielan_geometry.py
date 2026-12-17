from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from ziwei_jielan_geometry import (
    PALACE_ELEMENT_GROUPS, OPPOSITIONS, TRINE_GROUPS, SIZHENG_GROUP_CANDIDATES,
    STAR_ELEMENTS, branch_element_candidates,
    relation_diagnostics,
    star_palace_element_diagnostic,
)


class ZiWeiJielanGeometryTests(unittest.TestCase):
    def test_exhaustive_coordinate_pairs_and_two_sided_clamp(self):
        for a in range(12):
            for b in range(12):
                d = relation_diagnostics(a, b)
                delta = (b-a) % 12
                self.assertEqual(d["same_branch"], delta == 0)
                self.assertEqual(d["zheng_opposition"], delta == 6)
                self.assertEqual(d["he_distinct_trine"], delta in (4, 8))
                self.assertEqual(d["jia_adjacent_neighbor_candidate"], delta in (1, 11))
                self.assertIsNone(d["jia_two_sided_neighbor_candidate"])
                self.assertIsNone(d["gong_pair_contact"])
                self.assertIsNone(d["star_layer"])
                self.assertIsNone(d["period_role"])
                self.assertIsNone(d["score"])
                for c in range(12):
                    r = relation_diagnostics(a, b, c)
                    self.assertEqual(r["jia_two_sided_neighbor_candidate"],
                                     {b, c} == {(a-1) % 12, (a+1) % 12})
                    self.assertIsNone(r["score"])

    def test_two_literal_absolute_sizheng_groups_are_not_gong_default(self):
        for n, b in enumerate("子丑寅卯辰巳午未申酉戌亥"):
            r = relation_diagnostics(b, "子")
            groups = r["sizheng_named_group_membership"]
            self.assertEqual(groups["main_named_group"]["anchor"], b in "寅申巳亥")
            self.assertEqual(groups["reported_other_named_group"]["anchor"], b in "子午卯酉")
            self.assertFalse(groups["main_named_group"]["other"])
            self.assertTrue(groups["reported_other_named_group"]["other"])
            self.assertIsNone(r["gong_pair_contact"])

    def test_palace_element_source_variants_differ_at_six_named_branches(self):
        body = ["water", "water", "wood", "wood", "wood", "earth",
                "fire", "fire", "earth", "metal", "metal", "water"]
        variant = ["water", "earth", "wood", "wood", "earth", "fire",
                   "fire", "earth", "metal", "metal", "earth", "water"]
        diff = []
        for i, b in enumerate("子丑寅卯辰巳午未申酉戌亥"):
            d = branch_element_candidates(i)
            self.assertEqual(d["element_candidates"]["jielan_edited_body"], body[i])
            self.assertEqual(d["element_candidates"]["lianben_quanji_reported_variant"], variant[i])
            self.assertIsNone(d["selected_element"])
            if not d["agreement"]:
                diff.append(b)
        self.assertEqual(diff, list("丑辰巳未申戌"))

    def test_source_examples_and_cross_witness_sensitivity(self):
        d = star_palace_element_diagnostic("文昌", "午",
                                           palace_element_witness="jielan_edited_body")
        self.assertTrue(d["palace_controls_star"])
        self.assertFalse(d["palace_generates_star"])
        d = star_palace_element_diagnostic("廉贞", "寅",
                                           palace_element_witness="jielan_edited_body")
        self.assertTrue(d["palace_generates_star"])
        d = star_palace_element_diagnostic("廉贞", "亥",
                                           palace_element_witness="jielan_edited_body")
        self.assertTrue(d["palace_controls_star"])
        a = star_palace_element_diagnostic("破军", "丑",
                                           palace_element_witness="jielan_edited_body")
        b = star_palace_element_diagnostic("破军", "丑",
                                  palace_element_witness="lianben_quanji_reported_variant")
        self.assertTrue(a["same_element"])
        self.assertTrue(b["palace_controls_star"])
        self.assertIn("sensitivity", b["source_relation_scope"])

    def test_every_explicit_star_and_branch_has_exactly_one_directional_relation(self):
        for star in ("武曲", "贪狼", "廉贞", "巨门", "破军", "文昌", "天机", "文曲"):
            for i in range(12):
                for arm in ("jielan_edited_body", "lianben_quanji_reported_variant"):
                    d = star_palace_element_diagnostic(star, i, palace_element_witness=arm)
                    keys = ("same_element", "palace_generates_star", "palace_controls_star",
                            "star_generates_palace", "star_controls_palace")
                    self.assertEqual(sum(d[k] for k in keys), 1)
                    self.assertIsNone(d["brightness"])
                    self.assertIsNone(d["outcome"])
                    self.assertIsNone(d["score"])

    def test_registry_and_helper_match_with_provenance_limits(self):
        registry = json.loads((ROOT / "tools" / "timing_tests"
                               / "ziwei_jielan_competing_systems.json").read_text())
        r = registry["contact_and_element_witnesses"]
        self.assertIn("not independently collated", r["status"])
        self.assertEqual(tuple(r["oppositions"]["groups"]), OPPOSITIONS)
        self.assertEqual(tuple(r["trines"]["groups"]), TRINE_GROUPS)
        for key in SIZHENG_GROUP_CANDIDATES:
            self.assertEqual(tuple(r["sizheng"][key]), SIZHENG_GROUP_CANDIDATES[key])
        for key in PALACE_ELEMENT_GROUPS:
            self.assertEqual(r["palace_elements"][key]["groups"], PALACE_ELEMENT_GROUPS[key])
        self.assertEqual({**r["star_elements"]["explicit_five"],
                          **r["star_elements"]["example_assignments"]}, STAR_ELEMENTS)
        self.assertIsNone(r["palace_elements"]["selected_witness"])
        self.assertIsNone(r["period_priority_default"])
        self.assertEqual(r["nayin_star_example"]["named_star"], "武曲")
        bib = registry["independent_bibliography"]
        self.assertIn("no manifestation", bib["shanghai_library_linked_work_record"]["status"])
        self.assertIn("not independently verified", bib["hkpl_public_item_link_leads"]["status"])

    def test_bad_inputs_fail_closed(self):
        for bad in (True, False, -1, 12, 0.0, "", "子丑", "north", None):
            with self.assertRaises(ValueError):
                branch_element_candidates(bad)
            with self.assertRaises(ValueError):
                relation_diagnostics("子", bad)
        with self.assertRaises(ValueError):
            star_palace_element_diagnostic("紫微", "子", palace_element_witness="jielan_edited_body")
        with self.assertRaises(ValueError):
            star_palace_element_diagnostic("文昌", "子", palace_element_witness="modern")
        with self.assertRaises(TypeError):
            star_palace_element_diagnostic("文昌", "子")


if __name__ == "__main__":
    unittest.main()
