from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from ziwei_xudaozang_18 import xudaozang_sizheng_house_candidate
from ziwei_xudaozang_functional_houses import (
    ANGULAR_HOUSE_WITNESS, FUNCTIONAL_HOUSE_EVIDENCE, HOUSE_STRENGTH_GROUPS,
    HOUSE_TRINE_WITNESS, functional_house_candidate, functional_house_evidence,
    functional_house_geometry_candidates,
)


class FunctionalHouseTests(unittest.TestCase):
    def test_complete_numbered_source_headings_with_scan_and_raw_anchors(self):
        expected = (
            ("一命宮",45,367), ("二財帛宮",49,423), ("三兄弟宮",53,495),
            ("四田宅宮",56,557), ("五男女宮",57,573), ("六奴僕宮",59,607),
            ("七妻妾宮",60,623), ("八疾厄宮",62,647), ("九遷移宮",64,683),
            ("十官祿宮",66,701), ("十一福德宮",67,725), ("十二相貌宮",68,745),
        )
        for number, (heading, page, raw) in enumerate(expected, 1):
            row = functional_house_evidence(number)
            self.assertEqual((row.number, row.heading), (number, heading))
            self.assertEqual(row.locator.shelf_volume, 167)
            self.assertEqual(row.locator.pdf_pages_1_based, (page,))
            self.assertEqual(row.locator.raw_lines, (raw,))
        self.assertEqual(FUNCTIONAL_HOUSE_EVIDENCE[0].raw_heading, "－命宮")
        self.assertEqual(FUNCTIONAL_HOUSE_EVIDENCE[5].raw_heading, "六奴仆宮")
        self.assertNotIn("父母", {row.house for row in FUNCTIONAL_HOUSE_EVIDENCE})

    def test_qualitative_groups_partition_source_houses_without_weights(self):
        counts = {heading: sum(len(g.member_house_numbers) for g in HOUSE_STRENGTH_GROUPS
                              if g.heading == heading)
                  for heading in ("七強宮", "五強宮")}
        self.assertEqual(counts, {"七強宮": 7, "五強宮": 5})
        members = [n for g in HOUSE_STRENGTH_GROUPS for n in g.member_house_numbers]
        self.assertEqual(sorted(members), list(range(1, 13)))
        self.assertEqual(HOUSE_STRENGTH_GROUPS[0].member_house_numbers, (1,4,7,10))
        self.assertEqual(HOUSE_STRENGTH_GROUPS[-1].source_label, "次惡")
        self.assertEqual(HOUSE_STRENGTH_GROUPS[-1].locator.pdf_pages_1_based, (42,))

    def test_all_24_maps_are_bijective_and_consistent_with_angular_candidate(self):
        for life in range(12):
            result = functional_house_geometry_candidates(life)
            old = xudaozang_sizheng_house_candidate(life)
            for direction, sign in (("forward_consecutive", 1), ("reverse_consecutive", -1)):
                with self.subTest(life=life, direction=direction):
                    branches = result["branch_map_candidates"][direction]
                    self.assertEqual(branches, functional_house_candidate(life, direction))
                    self.assertEqual(set(branches.values()), set(range(12)))
                    for row in FUNCTIONAL_HOUSE_EVIDENCE:
                        self.assertEqual(branches[row.house], (life + sign*(row.number-1))%12)
                    for house, branch in old["branch_map_candidates"][direction].items():
                        self.assertEqual(branches[house], branch)
                    groups = result["group_candidates"][direction]
                    self.assertEqual(groups["source_named_angular_branches"], old["common_branch_group"])
                    self.assertEqual(groups["source_named_trine_pair_branches"],
                                     tuple(sorted(((life+4)%12, (life+8)%12))))
                    self.assertEqual(groups["candidate_trine_completion_branches"],
                                     tuple(sorted((life,(life+4)%12,(life+8)%12))))
                    self.assertEqual(sorted(b for v in groups["source_qualitative_group_branches"].values()
                                            for b in v), list(range(12)))
            self.assertNotEqual(result["branch_map_candidates"]["forward_consecutive"],
                                result["branch_map_candidates"]["reverse_consecutive"])
            self.assertIsNone(result["source_house_direction"])
            self.assertFalse(result["source_consecutiveness_attested"])
            self.assertIsNone(result["source_named_trine_completion"])
            self.assertIsNone(result["numeric_strength_weights"])
            self.assertIsNone(result["prediction_default"])

    def test_witnesses_retain_different_levels_of_textual_support(self):
        self.assertEqual(HOUSE_TRINE_WITNESS.named_house_numbers, (5, 9))
        self.assertEqual(HOUSE_TRINE_WITNESS.locator.raw_lines, (341,))
        self.assertEqual(ANGULAR_HOUSE_WITNESS.named_house_numbers, (4,7,10,1))
        self.assertEqual(ANGULAR_HOUSE_WITNESS.locator.shelf_volume, 168)

    def test_rejects_unsupported_coordinates_and_directions(self):
        for value in (True, False, -1, 12, 1.5, "子", None):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    functional_house_geometry_candidates(value)
        for value in (True, False, 0, 13, "1", None):
            with self.subTest(house_number=value):
                with self.assertRaises(ValueError):
                    functional_house_evidence(value)
        for value in ("clockwise", "modern", None, 1):
            with self.subTest(direction=value):
                with self.assertRaises(ValueError):
                    functional_house_candidate(0, value)


if __name__ == "__main__":
    unittest.main()
