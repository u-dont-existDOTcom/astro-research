import unittest

import numpy as np

from tools.timing_tests.episode_comparison import (
    alert_days, daily_midrank, selection_count, shifted_means,
    upper_count, weakest_contrast,
)


class TestEpisodes(unittest.TestCase):
    def test_full_ties(self):
        a = [[2, 3, 3, 1], [1, 1, 1, 1]]
        np.testing.assert_allclose(daily_midrank(a), [[.375, .75, .75, .125], [.5]*4])
        np.testing.assert_array_equal(upper_count(a), [[3, 2, 2, 4], [4]*4])
        self.assertFalse(alert_days(a, .25).any())
        np.testing.assert_array_equal(alert_days(a, .5).sum(1), [2, 0])

    def test_shift_orientation_and_edges(self):
        a = np.arange(16).reshape(2, 8)
        windows = [(2, 1), (1, 7), (0, 8), (6, 2)]
        for out, (i, w) in zip(shifted_means(a, windows), windows, strict=True):
            for s in range(8):
                ref = a[:, (np.arange(i, i + w) + s) % 8].mean(axis=1)
                np.testing.assert_allclose(out[:, s], ref)

    def test_weakest_pair_and_local_comparison(self):
        a = [[4, 3, 1, 2, 5]]
        high, low = [(0, 1), (1, 1)], [(2, 1), (3, 1)]
        self.assertEqual(weakest_contrast(a, high, low)[0, 0], 1)
        out = weakest_contrast(a, high, low, [((0, 1), (4, 1))])
        self.assertEqual(out[0, 0], -1)

    def test_search_each_offset_including_ties(self):
        x = [[1, 0, 0, 0], [0, 1, 1, 0]]
        u = selection_count(x)
        np.testing.assert_array_equal(u, [1, 2, 2, 4])
        np.testing.assert_array_equal(u, np.minimum(selection_count(x[:1]), selection_count(x[1:])))
        all_winners = selection_count(np.eye(8))
        self.assertEqual(sum(all_winners <= all_winners[0]), 8)

    def test_matching_offsets_and_reference_loop(self):
        a = np.random.default_rng(17).integers(-2, 3, (7, 23))
        actual = selection_count(a)
        manual = [min(sum(v >= row[k] for v in row) for row in a) for k in range(23)]
        np.testing.assert_array_equal(actual, manual)
        np.testing.assert_array_equal(selection_count(np.roll(a, 3, axis=1)), np.roll(actual, 3))

    def test_invalid_inputs(self):
        for a in [[], [1, 2], [[1, np.nan]], [[1]], [[np.inf, 0]]]:
            with self.assertRaises(ValueError):
                daily_midrank(a)
        for window in [[], [(0, 0)], [(1, 2)], [(True, 1)]]:
            with self.assertRaises(ValueError):
                list(shifted_means([[1, 2]], window))
        with self.assertRaises(ValueError):
            alert_days([[0, 1]], 1)


class TestNestedClock(unittest.TestCase):
    def test_equal_thirteenths_reduce_to_a_single_cycle(self):
        from tools.timing_tests.albiruni_civil_exposure import curves
        from tools.timing_tests.albiruni_revolutions import CLASSES
        from tools.timing_tests.persian_firdaria import DOMICILES
        # An invented horizon crossing both year and month boundaries.
        edges = np.arange(310, 830, dtype=float) + .376
        width = 365.25 / (13 * 13)
        classes = np.array([d in CLASSES["malefic"] for d in DOMICILES], dtype=int)
        for asc in (0, 3, 11):
            ident = "biruni_fraction/julian_36525_equal/subperiod_sign_lord/malefic"
            v = curves(30 * asc + 5, edges)[ident]
            k = (edges[:-1] // width).astype(int)
            until = np.clip((k + 1) * width - edges[:-1], 0, 1)
            ref = until * classes[(asc + k) % 12] + (1 - until) * classes[(asc + k + 1) % 12]
            np.testing.assert_allclose(v, ref, atol=1e-9, rtol=0)
