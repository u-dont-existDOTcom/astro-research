import unittest

import numpy as np

from tools.timing_tests.cross_family_shift_rank import rank_curve
from tools.timing_tests.sign_specificity import CLASSICAL, SETS, ROTATIONS, sign_screen, compare, paired_coverage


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
