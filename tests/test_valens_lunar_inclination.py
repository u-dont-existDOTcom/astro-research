import unittest
from collections import Counter

from tools.timing_tests.valens_lunar_inclination import lunar_geometry


class LunarInclinationTests(unittest.TestCase):
    def test_riley_inclination_rows(self):
        # Zero-based output signs, in print order within each phase.
        # Cancer (3) uses the preceding prose including editorial restorations.
        rows = {
            3: ((1, 0, 11, 10, 9), (8, 7, 6, 5, 4, 3)),       # p. 98
            4: ((2, 1, 0, 11, 10), (9, 8, 7, 6, 5, 4)),       # p. 99
            5: ((3, 2, 1, 0, 11), (10, 9, 8, 7, 6, 5)),
            6: ((4, 3, 2, 1, 0), (11, 10, 9, 8, 7, 6)),
            7: ((5, 4, 3, 2, 1), (0, 11, 10, 9, 8, 7)),       # p. 100
            8: ((6, 5, 4, 3, 2), (1, 0, 11, 10, 9, 8)),
            9: ((7, 6, 5, 4, 3), (2, 1, 0, 11, 10, 9)),
            10: ((8, 7, 6, 5, 4), (3, 2, 1, 0, 11, 10)),
            11: ((9, 8, 7, 6, 5), (4, 3, 2, 1, 0, 11)),       # p. 101
            0: ((10, 9, 8, 7, 6), (5, 4, 3, 2, 1, 0)),
            1: ((11, 10, 9, 8, 7), (6, 5, 4, 3, 2, 1)),
            2: ((0, 11, 10, 9, 8), (7, 6, 5, 4, 3, 2)),
        }
        counts = Counter()
        for start, (waxing, waning) in rows.items():
            for phase, first, values in (("waxing", 1, waxing), ("waning", 6, waning)):
                for offset, target in enumerate(values, start=first):
                    current = (start + offset) % 12
                    geo = lunar_geometry(new_moon=start, moon=current, phase=phase, day=0)
                    self.assertEqual(geo.inclination_sign, target)
                    counts[geo.moon_to_inclination] += 1
        self.assertEqual(counts, {"aspect": 48, "aversion": 84})

    def test_moon_and_day_are_different_comparisons(self):
        # Aries conjunction, Moon in Taurus, inclination toward Aquarius.
        geo = lunar_geometry(new_moon=0, moon=1, phase="waxing", day=1)
        self.assertEqual(geo.moon_to_inclination, "aspect")
        self.assertEqual(geo.moon_to_day, "conjunction")
        self.assertFalse(geo.inclination_matches_day)
        # An inclination can match the day even without a Moon aspect.
        geo = lunar_geometry(new_moon=0, moon=2, phase="waxing", day=9)
        self.assertTrue(geo.inclination_matches_day)
        self.assertEqual(geo.moon_to_inclination, "aversion")
        self.assertEqual(geo.moon_to_day, "aversion")

    def test_phase_mismatch_missing_sign_and_syzygies(self):
        for n in range(12):
            for m in range(12):
                found = [p for p in ("waxing", "waning", "new", "full")
                         if lunar_geometry(new_moon=n, moon=m, phase=p, day=0) is not None]
                self.assertEqual(len(found), int(n != m))
                self.assertFalse({"new", "full"}.intersection(found))
        self.assertIsNone(lunar_geometry(new_moon=11, moon=5, phase="waxing", day=2))
        self.assertIsNone(lunar_geometry(new_moon=11, moon=4, phase="waning", day=2))

    def test_reject_unresolved_inputs(self):
        for k, value in (("moon", 12), ("day", -1), ("day", 3.0), ("new_moon", False),
                         ("phase", None), ("phase", "unknown")):
            args = dict(new_moon=5, moon=7, day=0, phase="waxing")
            args[k] = value
            with self.assertRaises(ValueError):
                lunar_geometry(**args)
