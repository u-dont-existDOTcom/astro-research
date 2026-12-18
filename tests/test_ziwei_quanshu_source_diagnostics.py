from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"/"timing_tests"))
from ziwei_quanshu_birth_branch_taboos import WITNESSES
from ziwei_quanshu_source_diagnostics import classify_zi_hour_ke, compare_clamp_example


class QuanshuSourceDiagnosticsTests(unittest.TestCase):
    def test_ordinal_partition_all_ten_and_no_clock_inference(self):
        for witness in WITNESSES:
            for ordinal in range(1,11):
                r=classify_zi_hour_ke(ordinal,witness=witness)
                self.assertEqual(r["classified_side_branch"],"亥" if ordinal<=5 else "子")
                self.assertEqual(r["textual_day_relation"],"previous_night" if ordinal<=5 else "current_day")
                self.assertIsNone(r["civil_day_offset"])
                self.assertIsNone(r["clock_minute_interval"])
                self.assertIsNone(r["score"])
                self.assertIsNone(r["event_outcome"])
        self.assertEqual(classify_zi_hour_ke(5,witness="shidian_vol5")["source_portion"],"上五刻")
        self.assertEqual(classify_zi_hour_ke(6,witness="wikisource_vol3")["source_portion"],"下午刻")

    def test_exact_example_and_external_hypotheses_exhaustively(self):
        for witness in WITNESSES:
            exact=named=unordered=0
            for shang in range(12):
                for shi in range(12):
                    for limit in range(12):
                        r=compare_clamp_example(tian_shang_branch=shang,tian_shi_branch=shi,
                                                sui_limit_branch=limit,witness=witness)
                        exact+=r["exact_named_example"]
                        named+=r["external_named_neighbor_candidate"]
                        unordered+=r["external_unordered_neighbor_candidate"]
                        self.assertIsNone(r["star_layer"])
                        self.assertIsNone(r["sui_limit_role"])
                        self.assertIsNone(r["score"])
                        if r["exact_named_example"]:
                            self.assertTrue(r["external_named_neighbor_candidate"])
            self.assertEqual((exact,named,unordered),(1,12,24))

    def test_circular_and_swapped_neighborhood_not_exact_source(self):
        for shang,shi,limit,named in ((11,1,0,True),(2,0,1,False)):
            r=compare_clamp_example(tian_shang_branch=shang,tian_shi_branch=shi,
                                    sui_limit_branch=limit,witness="wikisource_vol3")
            self.assertTrue(r["external_unordered_neighbor_candidate"])
            self.assertEqual(r["external_named_neighbor_candidate"],named)
            self.assertFalse(r["exact_named_example"])

    def test_nanyang_distinct_page_locators(self):
        ordinal=classify_zi_hour_ke(1,witness="nanyang_vol5")
        clamp=compare_clamp_example(tian_shang_branch=0,tian_shi_branch=2,
                                    sui_limit_branch=1,witness="nanyang_vol5")
        self.assertTrue(ordinal["source_url"].endswith("/3276.html"))
        self.assertTrue(clamp["source_url"].endswith("/3281.html"))
        self.assertEqual(ordinal["ordinal_status"],"EXPLICIT_FIVE_KE_PARTITION")
        self.assertTrue(clamp["exact_named_example"])

    def test_validation(self):
        for bad in (0,11,True,1.0,"1",None):
            with self.assertRaises(ValueError):
                classify_zi_hour_ke(bad,witness="shidian_vol5")
        for bad in (-1,12,True,0.0,None):
            with self.assertRaises(ValueError):
                compare_clamp_example(tian_shang_branch=bad,tian_shi_branch=2,
                                      sui_limit_branch=1,witness="wikisource_vol3")
        with self.assertRaises(ValueError):
            classify_zi_hour_ke(1,witness="unknown")


if __name__=="__main__":
    unittest.main()
