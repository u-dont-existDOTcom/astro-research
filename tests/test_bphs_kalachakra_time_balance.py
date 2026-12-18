"""Invented input and the published BPHS worked example only."""
import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/timing_tests"))
from bphs_kalachakra_time_balance import MoonCrossings, find_moon_crossings, time_balance_arms
from bphs_kalachakra_source import antardasha_window, longitude_balance


class TimeBalanceTests(unittest.TestCase):
    def test_worked_bhabhog_bhayat_example(self):
        bhab = F(59*60+31, 60)
        bhay = F(58*60+15, 60)
        c = MoonCrossings(bhay/60, 65, F(0), bhab/60,
                          (bhab*3/4)/60, bhab/60)
        a, b, _, _ = time_balance_arms(c)
        self.assertEqual(a.elapsed_ghatikas, F(13*3600+36*60+45, 3600))
        self.assertEqual(a.balance.row_id, "A2/4")
        self.assertEqual(a.balance.elapsed_row_years, F(363, 4))
        self.assertEqual(a.balance.birth_md_remaining_years, F(9, 4))
        self.assertEqual(b.balance.birth_md_remaining_years, F(5403, 3571))
        self.assertEqual(b.divisor_ghatikas, bhab/4)

    def test_uniform_moon_makes_quarter_method_match_longitude(self):
        for arm in time_balance_arms(find_moon_crossings(
                lambda t: (34.5 + 13*t) % 360, 0.0)):
            if arm.method == "bphs_46_92_quarter_duration":
                self.assertAlmostEqual(float(arm.balance.elapsed_row_years),
                                       float(longitude_balance(34.5).elapsed_row_years), places=5)
        # At 13 1/3 degrees per day, the full Nakshatra lasts exactly
        # one day, so both time divisors and longitude agree.
        for arm in time_balance_arms(find_moon_crossings(
                lambda t: (34.5 + (40/3)*t) % 360, 0.0)):
            self.assertAlmostEqual(float(arm.balance.elapsed_row_years),
                                   float(longitude_balance(34.5).elapsed_row_years), places=5)

    def test_nonuniform_moon_separates_two_input_conventions(self):
        c = find_moon_crossings(lambda t: (65 + 13*t + .4*t*t) % 360, 0.0)
        arms = time_balance_arms(c)
        self.assertTrue(all(a.balance for a in arms))
        self.assertNotEqual(arms[0].elapsed_ghatikas, arms[2].elapsed_ghatikas)
        self.assertNotEqual(arms[1].divisor_ghatikas, arms[3].divisor_ghatikas)
        self.assertTrue(all(a.balance.row_id == "A2/4" for a in arms))

    def test_wrap_and_exact_boundary(self):
        for lon in (0., 359.9, 10., 30.):
            c = find_moon_crossings(lambda t: (lon + 13*t) % 360, 0.)
            self.assertLessEqual(c.pada_start_jd, 0)
            self.assertGreater(c.pada_end_jd, 0)
            for a in time_balance_arms(c):
                if a.balance is not None:
                    self.assertEqual(a.balance.row_id, longitude_balance(lon).row_id)
        c = find_moon_crossings(lambda t: (10 + 13*t) % 360, 0.)
        self.assertEqual(c.pada_start_jd, 0.)

    def test_equal_time_row_disagreement_and_fixed_overflow_are_not_repaired(self):
        # Angular second pada begins early, before the equal-time boundary.
        c = MoonCrossings(F(1,5), F(4), 0, 1, F(1,10), F(2,5))
        a,b,c,d = time_balance_arms(c)
        self.assertEqual(a.reason, "elapsed_outside_selected_quarter")
        self.assertIsNone(b.balance)
        self.assertTrue(c.balance and d.balance)
        # Longer than a nominal 15-ghatika quarter: fixed rule unavailable.
        c = MoonCrossings(F(3,10), F(1), 0, F(4,3), 0, F(1,3))
        a,b,c,d = time_balance_arms(c)
        self.assertEqual(a.reason, "elapsed_outside_formula_divisor")
        self.assertEqual(c.reason, "elapsed_outside_formula_divisor")
        self.assertTrue(b.balance and d.balance)

    def test_all_periods_keep_original_row_and_full_parent_axis(self):
        for lon in (1.25, 21., 48., 65., 359.):
            for a in time_balance_arms(find_moon_crossings(
                    lambda t: (lon+13*t) % 360, 0.)):
                if a.balance is None:
                    continue
                md = a.balance.periods[0]
                children = antardasha_window(a.balance, md)
                self.assertEqual(children[0].full_start, md.full_start)
                self.assertEqual(children[-1].full_end, md.full_end)
                self.assertEqual(sum(x.full_years for x in children), md.full_years)
                self.assertEqual(len(a.balance.periods), 9)

    def test_fail_closed_on_bad_crossings_and_motion(self):
        with self.assertRaises(ValueError):
            time_balance_arms(MoonCrossings(0, 10, 1, 2, 1, 2))
        for provider in (lambda t: 10., lambda t: (10-13*t)%360,
                         lambda t: float("nan"), lambda t: (10+.1*t)%360):
            with self.assertRaises(ValueError):
                find_moon_crossings(provider, 0.)


if __name__ == "__main__":
    unittest.main()
