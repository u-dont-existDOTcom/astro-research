import unittest

import numpy as np

from tools.timing_tests import short as s


class ShortTests(unittest.TestCase):
    def test_horse_triads(self):
        rows = np.tile(np.arange(12), (3, 1))
        for triad, arrival, responders in (
                ((2, 6, 10), 8, {1, 5, 8, 9}), ((8, 0, 4), 2, {2, 3, 7, 11}),
                ((5, 9, 1), 11, {0, 4, 8, 11}), ((11, 3, 7), 5, {2, 5, 6, 10})):
            for seed in triad:
                h = s.horse(seed, rows)
                self.assertEqual(np.flatnonzero(h["arrival/day"]).tolist(), [arrival])
                self.assertEqual(set(np.flatnonzero(h["response/month"])), responders)
        with self.assertRaises(ValueError):
            s.horse(12, rows)

    def test_jia_zi_and_two_layers(self):
        h = s.horse(0, [[11, 2], [7, 2], [11, 1]])
        self.assertEqual(h["partner/year"].tolist(), [True, False])
        self.assertEqual(h["arrival/two_layers"].tolist(), [False, True])
        self.assertEqual(h["response/two_layers"].tolist(), [True, True])

    def test_midnight_wrap_and_multiple_crossings(self):
        w = 360/64
        f = lambda t: (302+(-0.5+2.5*t)*w) % 360
        a = s.durations([0, 1, 2], f, 302, 64)
        np.testing.assert_allclose(a[0, [63, 0, 1]], [.2, .4, .4], atol=2e-6)
        np.testing.assert_allclose(a[1, [2, 3, 4]], [.4, .4, .2], atol=2e-6)
        self.assertEqual(a[0, 2], 0)

    def test_nonuniform_motion_and_short_day(self):
        h = 23/24
        f = lambda t: 360/384*(t/h)**2*2
        a = s.durations([0, h, h+25/24], f, 0, 384)
        self.assertAlmostEqual(a[0, 0], np.sqrt(.5), places=5)
        np.testing.assert_allclose(a.sum(axis=1), [1, 1])
        for edges, curve in (([1, 0], f), ([0, 1], lambda t: -t), ([0, 1], lambda t: np.nan)):
            with self.assertRaises(ValueError):
                s.durations(edges, curve, 0, 384)

    def test_moon_alone_and_shared_center(self):
        ch = [(1, 2, "a", "b"), (2, 3, "b", "c"), (4, 3, "d", "c"), (7, 8, "e", "f")]
        m = s.moon_table([1, 2, 4], ch, "abcdef")
        self.assertEqual(m["channels"][3], 2)
        self.assertEqual(m["centers"][3], 2)
        self.assertFalse(m["center/b"][3])
        self.assertTrue(m["center/c"][3])
        self.assertTrue(m["natal_gate"][1])
        self.assertFalse(m["any_channel"][2])
        self.assertFalse(m["any_channel"][7])

    def test_spheres_and_omitted_repeat(self):
        acts = [dict(side=a, body=b, gate=i+1, line=i%6+1)
                for i, (a, b) in enumerate((s.SPHERES | s.EXTRA).values())]
        self.assertEqual(s.targets(acts)["attraction"], (5, 5))
        self.assertEqual(s.targets(acts)["stability"], (14, 2))
        with self.assertRaises(ValueError):
            s.targets(acts+acts[:1])
        groups = s.roster(range(9))
        self.assertEqual([len(set(g)) for g in groups.values()], [24, 26, 48])
        self.assertNotIn("pulse/noon/radiance/key", groups["pulse"])
