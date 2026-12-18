import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "timing_tests"))

from tools.timing_tests.ziwei_wang_daily_cursor import compare_regular_month_day_cursors
from ziwei_transit_stars import ordinal_subperiod_geometry


class WangDailyCursorTests(unittest.TestCase):
    def test_month_boundary_divergence(self):
        for length, expected in ((29, 5), (30, 6)):
            r = compare_regular_month_day_cursors(0, completed_month_lengths=(length,),
                                                   current_month_length=30, lunar_day=1)
            self.assertEqual(r["wang_continuous_day_branch"], expected)
            self.assertEqual(r["jielan_reset_day_branch"], 1)
            self.assertFalse(r["agreement"])

    def test_no_reset_through_actual_month_lengths(self):
        for anchor in range(12):
            for length in (29, 30):
                last = compare_regular_month_day_cursors(anchor, completed_month_lengths=(30,),
                                                          current_month_length=length, lunar_day=length)
                first = compare_regular_month_day_cursors(anchor, completed_month_lengths=(30,length),
                                                           current_month_length=29, lunar_day=1)
                self.assertEqual((last["wang_continuous_day_branch"]+1)%12,
                                 first["wang_continuous_day_branch"])

    def test_reset_arm_matches_existing_kernel(self):
        for anchor in range(12):
            lengths = (29,30)*5+(29,)
            for m in range(1,13):
                for day in (1,29):
                    r = compare_regular_month_day_cursors(anchor, completed_month_lengths=lengths[:m-1],
                                                           current_month_length=29, lunar_day=day)
                    kernel = ordinal_subperiod_geometry(anchor,1,0,effective_target_month=m,
                                                        lunar_day=day,hour_branch=0)
                    self.assertEqual(r["jielan_reset_day_branch"],kernel.day_life_branch)
                    self.assertIsNone(r["wang_month_life_branch"])
                    self.assertIsNone(r["wang_hour_branch"])
                    self.assertIsNone(r["calendar_or_leap_policy"])
                    self.assertIsNone(r["selected_method"])
                    self.assertIsNone(r["score"])
                    self.assertIsNone(r["event_outcome"])

    def test_first_month_coincides(self):
        for day in range(1,31):
            r = compare_regular_month_day_cursors(11, completed_month_lengths=(),
                                                   current_month_length=30,lunar_day=day)
            self.assertTrue(r["agreement"])

    def test_reject_implicit_or_impossible_months(self):
        for anchor, lengths, current, day in ((True,(),29,1),(12,(),29,1),(0,(28,),29,1),
            (0,(29,)*12,29,1),(0,(),29,30),(0,(),31,1),(0,(),29,True),(0,[29],29,1)):
            with self.assertRaises(ValueError):
                compare_regular_month_day_cursors(anchor,completed_month_lengths=lengths,
                                                 current_month_length=current,lunar_day=day)
