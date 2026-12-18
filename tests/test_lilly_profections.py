import unittest
from fractions import Fraction

from tools.timing_tests import lilly_profections as lp


class LillyProfectionsTests(unittest.TestCase):
    def test_printed_example_and_endpoint(self):
        self.assertEqual(lp.normalized_table_minutes(30 * 60), 365 * 1440 + 349)
        self.assertEqual(lp.verified_table_minutes(23 * 60), 280 * 1440 + 27)
        self.assertEqual(lp.normalized_table_minutes(23 * 60), 280 * 1440 + 28)
        self.assertEqual(lp.verified_table_minutes(23), 4 * 1440 + 16 * 60 + 1)
        self.assertEqual(lp.normalized_table_minutes(23), 4 * 1440 + 16 * 60)
        self.assertEqual(lp.normalized_table_minutes(23 * 60 + 23),
                         284 * 1440 + 16 * 60 + 28)
        self.assertEqual(lp.verified_table_minutes(23 * 60 + 23),
                         284 * 1440 + 16 * 60 + 28)
        pos = 11 * 1800 + 6 * 60 + 37
        parts = lp.annual_lord_periods(pos, 0, 0, 366,
                                       clock="verified-printed-cells")
        self.assertEqual([p.lord for p in parts], ["Jupiter", "Mars"])
        self.assertEqual(parts[0].end, Fraction(284 * 1440 + 988, 1440))
        self.assertEqual(parts[1].start, parts[0].end)

    def test_actual_return_clock_differs(self):
        parts = lp.annual_lord_periods(11 * 1800 + 397, 0, 100, 465,
                                       clock="actual-return-linear")
        self.assertEqual(parts[0].end, 100 + Fraction(365 * 1403, 1800))
        self.assertNotEqual(parts[0].end - 100,
                            lp.arc_elapsed(1403, 100, 465,
                                           clock="normalized-printed-scale"))

    def test_exhaustive_annual_coordinates(self):
        for pos in range(lp.CIRCLE):
            parts = lp.annual_lord_periods(pos, 0, 0, 365,
                                           clock="actual-return-linear")
            self.assertEqual(parts[0].start, 0)
            self.assertEqual(parts[-1].end, 365)
            self.assertEqual(sum(p.end - p.start for p in parts), 365)
            self.assertEqual(len(parts), 1 if pos % 1800 == 0 else 2)
            self.assertTrue(all(p.start < p.end for p in parts))
            self.assertEqual(lp.annual_position(pos, 12), pos)

    def test_same_lord_separate_signs(self):
        parts = lp.annual_lord_periods(9 * 1800 + 900, 0, 0, 360,
                                       clock="actual-return-linear")
        self.assertEqual([p.sign for p in parts], [9, 10])
        self.assertEqual([p.lord for p in parts], ["Saturn", "Saturn"])
        self.assertEqual(parts[0].end, 180)

    def test_monthly_parts(self):
        parts = lp.monthly_periods(11 * 1800 + 123, 1, 7, 372)
        self.assertEqual(len(parts), 13)
        self.assertEqual([p.sign for p in parts], list(range(12)) + [0])
        self.assertEqual(parts[0].start, 7)
        self.assertEqual(parts[-1].end, 372)
        self.assertTrue(all(p.end - p.start == Fraction(365, 13) for p in parts))
        self.assertTrue(all(left.end == right.start
                            for left, right in zip(parts, parts[1:])))

    def test_contact_and_wrap(self):
        self.assertEqual(lp.forward_contact_arc(21599, 0), 1)
        self.assertEqual(lp.forward_contact_arc(10, 10), 0)
        self.assertEqual(lp.forward_contact_arc(10, 1809), 1799)
        self.assertIsNone(lp.forward_contact_arc(10, 1810))
        self.assertIsNone(lp.forward_contact_arc(10, 9))
        self.assertIsNone(lp.forward_contact_arc(10, 3610))

    def test_fail_closed_inputs(self):
        for bad in (-1, 21600, 1.0, True):
            with self.assertRaises(ValueError):
                lp.annual_position(bad, 0)
        for bad in (-1, 1.0, True):
            with self.assertRaises(ValueError):
                lp.annual_position(0, bad)
        with self.assertRaises(ValueError):
            lp.annual_lord_periods(0, 0, 0, 0, clock="actual-return-linear")
        with self.assertRaises(ValueError):
            lp.annual_lord_periods(0, 0, 0, 365, clock="unknown")
        with self.assertRaises(ValueError):
            lp.annual_lord_periods(1, 0, 0, 364, clock="normalized-printed-scale")
        with self.assertRaises(ValueError):
            lp.verified_table_minutes(2)
        with self.assertRaises(ValueError):
            lp.monthly_periods(0, 0, 0.0, 365)

    def test_nominal_daily_duration_is_not_exact_169_parts(self):
        self.assertNotEqual(169 * lp.PRINTED_DAY_MINUTES, lp.TABLE_YEAR_MINUTES)


if __name__ == "__main__":
    unittest.main()
