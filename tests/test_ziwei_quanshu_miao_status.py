from __future__ import annotations
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"/"timing_tests"))
from ziwei_quanshu_miao_status import per_star_dignity, compare_annual_heading_to_dignity

class QuanshuPerStarMiaoStatusTests(unittest.TestCase):
    def test_exact_source_categories_are_returned_without_collapsing_wang(self):
        self.assertEqual(per_star_dignity("太阴","丑")["reported_category"],"庙")
        self.assertEqual(per_star_dignity("天同","子")["reported_category"],"旺")
        self.assertEqual(per_star_dignity("廉贞","寅")["reported_category"],"庙")
        self.assertEqual(per_star_dignity("巨门","辰")["reported_category"],"陷")
        self.assertNotEqual(per_star_dignity("天同","子")["reported_category"],"庙")

    def test_absent_star_or_unclassified_branch_fails_closed(self):
        self.assertEqual(per_star_dignity("左辅","子")["status"],"NOT_STATED_IN_THIS_WITNESS")
        self.assertEqual(per_star_dignity("天府","午")["reported_category"],"旺")
        self.assertEqual(per_star_dignity("武曲","寅")["status"],"NOT_CLASSIFIED_IN_THIS_ENTRY")

    def test_same_volume_annual_heading_counterexamples_are_reported_not_repaired(self):
        taiyin=compare_annual_heading_to_dignity("太阴","丑","adverse_not_in_temple")
        lianzhen=compare_annual_heading_to_dignity("廉贞","寅","adverse_not_in_temple")
        tiantong=compare_annual_heading_to_dignity("天同","子","favorable_in_temple")
        self.assertIn("same-witness tension",taiyin["alignment_diagnostic"])
        self.assertIn("same-witness tension",lianzhen["alignment_diagnostic"])
        self.assertIn("WANG_IN_FAVORABLE",tiantong["alignment_diagnostic"])
        self.assertIsNone(taiyin["event_outcome"])
        self.assertIsNone(taiyin["score"])

    def test_invalid_branch_fails_closed(self):
        with self.assertRaises(ValueError): per_star_dignity("紫微","甲")
        with self.assertRaises(ValueError): per_star_dignity("紫微",12)

if __name__=="__main__": unittest.main()
