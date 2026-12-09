"""Invented-data tests for the period exposure scorer."""
import json
import sys
import unittest
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"/"timing_tests"))
from kalachakra_event_scoring import (daily_exposure, shifted_event_scores,
    quiet_burden, bind_outcomes, outcome_variants, matching_intervals,
    amsa_for_occurrence)


class PeriodExposureTests(unittest.TestCase):
    def test_fractional_overlap_and_union(self):
        np.testing.assert_allclose(daily_exposure([(0.5,1.5),(1,2.25)],4),[0.5,1,0.25,0])

    def test_shift_preserves_width_and_equal_event_weight(self):
        s=shifted_event_scores([[(0,1)],[(1,3)]],[(0,1),(1,3)],4)
        self.assertAlmostEqual(s["observed"],(1+2/3)/2)
        self.assertAlmostEqual(s["mean_exposure"],(1/4+2/4)/2)
        self.assertEqual(len(s["z_by_shift"]),4)

    def test_constant_is_not_ranked(self):
        s=shifted_event_scores([[(0,4)]],[(1,2)],4)
        self.assertEqual(s["observed"],1)
        self.assertIsNone(s["z"])

    def test_quiet_clipping_does_not_count_gap(self):
        q=quiet_burden([(0,4.5)],[(0,1),(3,5)],5)
        self.assertEqual(q["episodes"],2)
        self.assertAlmostEqual(q["active_fraction"],2.5/3)

    def test_separate_repeated_occurrences(self):
        d=json.loads((ROOT/"tools"/"timing_tests"/"bphs_kalachakra_outcomes.json").read_text())
        p=[{"row_id":"S1/3","position":0,"sign":"Ta","start":0,"end":1},
           {"row_id":"S1/3","position":7,"sign":"Ta","start":1,"end":2}]
        b=bind_outcomes(d,p,"goud65","S1/3","Ge")
        self.assertEqual(b[0][2][0]["outcome_id"],"Ge-01")
        self.assertEqual(b[1][2][0]["outcome_id"],"Ge-08")
        self.assertEqual(matching_intervals(b,clause_ids=["Ge-08"]),((1,2),))

    def test_variants_and_cross_row_label_choice(self):
        self.assertEqual(len(set(outcome_variants())),40)
        self.assertEqual(amsa_for_occurrence("R2000/S1/1","S2/2","Vi","lower"),"Ar")
        self.assertEqual(amsa_for_occurrence("R2000/S1/1","S2/2","Vi","upper"),"Sg")
        self.assertEqual(amsa_for_occurrence("R2000/S2/2","S2/2","Vi","upper"),"Vi")

    def test_not_admit_apsavya_silently(self):
        with self.assertRaises(ValueError):
            amsa_for_occurrence("A2/4","A2/4","Sc","lower")


if __name__=="__main__":
    unittest.main()
