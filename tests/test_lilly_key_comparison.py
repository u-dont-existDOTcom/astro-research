import unittest
import numpy as np
from tools.timing_tests.lilly_key_comparison import (
    CANDIDATES, YEAR_DAYS, rate_candidates, activation_curve, score_curve, compare_charts,
)


class LillyKeyComparisonTests(unittest.TestCase):
    def test_rates_are_explicit(self):
        r = rate_candidates(186 + 37/60, 359.5, .4)
        self.assertEqual(tuple(r), CANDIDATES)
        self.assertAlmostEqual(r[CANDIDATES[3]], .9)
        self.assertEqual(r[CANDIDATES[4]], 3265 / 3600)
        self.assertEqual(r[CANDIDATES[5]], .9)
        self.assertNotEqual(r[CANDIDATES[1]], r[CANDIDATES[2]])
        missing = rate_candidates(211, None, None)
        self.assertIsNone(missing[CANDIDATES[3]])
        self.assertIsNone(missing[CANDIDATES[4]])
        self.assertIsNone(missing[CANDIDATES[5]])

    def test_fixed_modern_clock_and_missing(self):
        days = np.arange(30) + YEAR_DAYS - 10
        c = activation_curve([1], 0, days, 1)
        self.assertAlmostEqual(c[10], 1)
        self.assertIsNone(activation_curve([1], 0, days, None))
        with self.assertRaises(ValueError):
            activation_curve([-1], 0, days, 1)

    def test_constant_and_degenerate_are_not_scores(self):
        windows = [(5, 1), (100, 3), (200, 9)]
        shifts = np.arange(1, 3000)
        score = score_curve(np.full(3000, .3), windows, shifts)
        self.assertEqual(score["status"], "constant_curve")
        self.assertNotIn("z", score)
        score = score_curve(np.arange(10), [(0, 10)], [1, 2, 3])
        self.assertEqual(score["status"], "degenerate_shift_distribution")
        self.assertEqual(score_curve(None, windows, shifts)["status"], "source_unavailable")

    def test_maxima_and_identical_exposure(self):
        windows = [(5, 2), (10, 1)]
        shifts = np.arange(1, 30)
        a = np.arange(30, dtype=float)
        rows = [{key: a.copy() for key in CANDIDATES} for _ in range(2)]
        rows[1][CANDIDATES[-1]] = None
        result = compare_charts(rows, windows, shifts)
        self.assertEqual(result["eligible"], list(CANDIDATES[:-1]))
        self.assertEqual(result["decoy_max_at_least_reference"], 1)
        self.assertEqual(result["scores"][1][CANDIDATES[-1]]["status"], "source_unavailable")
        self.assertAlmostEqual(result["max_z_by_chart"][0], result["max_z_by_chart"][1])
        all_missing = [dict.fromkeys(CANDIDATES) for _ in range(2)]
        self.assertEqual(compare_charts(all_missing, windows, shifts)["status"],
                         "no_common_source_candidate")
        flat = {key: np.zeros_like(a) for key in CANDIDATES}
        complete = compare_charts([rows[0], flat], windows, shifts)
        self.assertEqual(complete["standardized_status"], "no_common_rankable_candidate")
        self.assertEqual(complete["source_complete"], list(CANDIDATES))
        self.assertEqual(complete["max_excess_by_chart"][1], 0)
        with self.assertRaises(ValueError):
            score_curve(a, windows, [1, 1])
