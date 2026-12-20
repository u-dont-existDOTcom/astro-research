import unittest

import numpy as np

from tools.timing_tests.cross_family_shift_rank import rank_curve
from tools.timing_tests.sign_specificity import CLASSICAL, SETS, ROTATIONS, sign_screen, compare, paired_coverage, paired_screen


class SignSpecificityTests(unittest.TestCase):
    def test_domiciles_and_rotation(self):
        self.assertEqual(CLASSICAL, (0, 7, 9, 10))
        self.assertEqual(len(set(SETS)), 495)
        self.assertEqual(len(set(ROTATIONS)), 12)
        scores = np.ones(495)
        scores[SETS.index(CLASSICAL)] = .5
        self.assertEqual(compare(scores)["rotations"]["higher"], 11)
        self.assertEqual(compare(scores)["all_subsets"]["higher"], 494)

    def test_all_subsets_against_direct_shifts(self):
        x = np.array([0, 1, 2, 0, 8, 10, 1, 7, 11, 3, 4, 5, 9, 2, 6, 5, 5])
        windows = [(2, 1), (4, 3), (13, 4)]
        for choice, row in zip(SETS, sign_screen(x, windows), strict=True):
            active = np.isin(x, choice)
            direct = rank_curve(active, windows, np.arange(1, len(x)))
            self.assertEqual(row["rank"], direct["rank"])
            self.assertEqual(row["positive_days"], int(active.sum()))

    def test_flat_and_invalid(self):
        rows = sign_screen([0]*4, [(0, 1)])
        self.assertEqual(rows[0]["tied_shifts"], 3)
        self.assertEqual(compare([r["rank"] for r in rows])["all_subsets"]["tied"], 494)
        for x in ([1, -1], [2, 12], [3.5, 7], [0]):
            with self.assertRaises(ValueError):
                sign_screen(x, [(0, 1)])
        with self.assertRaises(ValueError):
            compare([1, 0])

    def test_joint_coverage_keeps_windows_equally_weighted(self):
        a = [1, 1, 1, 0, 0, 0]
        b = [1, 0, 0, 1, 0, 0]
        r = paired_coverage(a, b, [(0, 1), (1, 4)])
        self.assertEqual([r[k]["days"] for k in ("neither", "first_only", "second_only", "both")],
                         [2, 2, 1, 1])
        self.assertEqual(r["both"]["event_fraction"], .5)
        self.assertEqual(r["both"]["ratio"], 3)
        self.assertEqual(r["either"]["event_fraction"], .875)
        self.assertIsNone(paired_coverage(a, a, [(0, 1)])["second_only"]["ratio"])
        for other in ([1], [0, 0, 0, 0, 0, 2]):
            with self.assertRaises(ValueError):
                paired_coverage(a, other, [(0, 1)])

    def test_product_and_background(self):
        # Each rule flags three of four events. Two overlap. Independent days
        # in the calendar give two flags of each type and two of neither.
        a = [0, 0, 0, 1, 0, 1, 1, 1]
        b = [0, 0, 1, 0, 1, 0, 1, 1]
        q = paired_screen(a, b, [(0, 4)])
        r = q["target"]
        self.assertEqual(r["calendar"], .25)
        self.assertEqual(r["expected_product"], 9/16)
        self.assertEqual(r["excess"], -1/16)
        self.assertEqual(q["other_offsets"], 7)
        self.assertGreaterEqual(q["shifted_best_ge_classical"], q["shifted_best_ge_best"])
        with self.assertRaises(ValueError):
            paired_screen(a, b[:-1], [(0, 4)])

    def test_joint_direct_enumeration(self):
        a = np.arange(15) % 12
        b = (7*a+3) % 12
        windows = [(0, 1), (5, 4), (11, 2)]
        result = paired_screen(a, b, windows)
        for x in result["rows"]:
            both = np.isin(a, x["signs"]) & np.isin(b, x["signs"])
            self.assertEqual(x["rank"], rank_curve(both, windows, np.arange(1, len(a)))["rank"])
