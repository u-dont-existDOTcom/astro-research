import itertools
import unittest

import numpy as np

from tools.timing_tests.chronology_controls import (
    hit_counts, importance_contrast, linked_weights, pattern, removal_bounds, shifted, stratified_tail,
)


class Tests(unittest.TestCase):
    def test_week_by_full_enumeration(self):
        for m in range(8):
            for k in range(8):
                counts = [0]*(k+1)
                for dates in itertools.combinations(range(7), k):
                    counts[sum(i < m for i in dates)] += 1
                self.assertEqual(counts, hit_counts(7, m, k))
                for h, n in enumerate(counts):
                    if n:
                        r = pattern(7, m, k, h)
                        self.assertEqual(r["at_least"], sum(counts[h:]))
                        self.assertEqual(r["configurations"], sum(counts))
                    else:
                        with self.assertRaises(ValueError):
                            pattern(7, m, k, h)

    def test_clusters_preserve_intermediate_links(self):
        v = linked_weights([1, 3, 5, 9, 10], 2)
        np.testing.assert_allclose(v, [1/3]*3+[.5, .5])
        with self.assertRaises(ValueError):
            linked_weights([5, 5], 1)

    def test_strata_without_replacement(self):
        r = stratified_tail([1, 1, 0, 0, 1, 0, 1], [0, 1, 3, 6], 'aaabbbc')
        self.assertEqual(r["masses"], [0, 0, 4, 4, 1])
        self.assertEqual(r["at_least"], 5)
        self.assertEqual(r["configurations"], 9)
        self.assertAlmostEqual(r["expected"], 8/3)

    def test_large_denominator(self):
        r = stratified_tail([1, 0]*50, range(0, 100, 2), [0]*100)
        self.assertGreater(r["configurations"], 2**63)
        self.assertEqual(r["at_least"], 1)

    def test_shifted_against_roll(self):
        x = np.array([1., 0., 0., 1., .5, 0.])
        windows = [(0, 1), (2, 3)]
        r = shifted(x, windows, [3, 1])
        scores = []
        for i in range(len(x)):
            y = np.roll(x, -i)
            scores.append((3*y[0]+y[2:5].mean())/4)
        self.assertAlmostEqual(r["mean"], scores[0])
        self.assertEqual(r["at_least"], sum(y >= scores[0] for y in scores))
        self.assertEqual(shifted([1]*10, [(0, 1)])["tail"], 1)

    def test_deletion_bounds(self):
        for h in range(7):
            for k in range(6):
                v = [sum(i < h for i in chosen) for chosen in itertools.combinations(range(6), 6-k)]
                r = removal_bounds(6, h, k)
                self.assertEqual((min(v), max(v)), (r["minimum_hits"], r["maximum_hits"]))

    def test_reject_unidentified_dates(self):
        for args in ((3, 1, 4, 0), (3, 2, 1, None), (4, 3, 1, 2)):
            with self.assertRaises(ValueError):
                pattern(*args)
        for ids in ([], [0, 0], [1, 2], [True]):
            with self.assertRaises(ValueError):
                stratified_tail([0, 1], ids, 'aa')
        with self.assertRaises(ValueError):
            shifted([0, 1], [(0, 1)], [0])
        with self.assertRaises(ValueError):
            removal_bounds(5, 3, 5)

    def test_rating_order_unknowns_and_ties(self):
        r = importance_contrast([1, 1, 0, 0, 0], [3, 0, 2, 1], [False, True, None, True])
        self.assertEqual((r["high_hits"], r["lower_hits"], r["unknown"]), (2, 0, 1))
        self.assertEqual(r["difference"], 1)
        self.assertEqual(r["offsets_at_least"], 1)
        self.assertAlmostEqual(r["random_label_tail"], 1/3)
        all_same = importance_contrast([1, 1, 1], [0, 1], [True, False])
        self.assertEqual(all_same["offsets_at_least"], 3)

    def test_no_rating_inference(self):
        r = importance_contrast([1, 0, 0], [1, 0], [None, True])
        self.assertIsNone(r["difference"])
        self.assertNotIn("random_label_tail", r)
        for ratings in ([1, 0], [True], [True, "unknown"]):
            with self.assertRaises(ValueError):
                importance_contrast([0, 1], [0, 1], ratings)
