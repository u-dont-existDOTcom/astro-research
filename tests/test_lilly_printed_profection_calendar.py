import unittest
from collections import Counter
from fractions import Fraction

from tools.timing_tests import lilly_printed_profection_calendar as lp


class LillyPrintedCalendarTests(unittest.TestCase):
    def test_full_row_inventory_and_missing(self):
        self.assertEqual(len(lp.DEGREE_DHM), 31)
        self.assertEqual(len(lp.MINUTE_DHM), 61)
        self.assertEqual(sum(r is None for r in lp.DEGREE_DHM + lp.MINUTE_DHM), 2)
        self.assertEqual(len(lp.cell_comparison()), 90)
        self.assertEqual(sum(r[2] is None for r in lp.cell_comparison()), 2)
        for arc in (5 * 60, 50):
            with self.assertRaises(ValueError):
                lp.collated_table_minutes(arc)
        self.assertEqual(lp.collated_table_minutes(35), 7*1440 + 147)
        self.assertEqual(lp.collated_table_minutes(39), 7*1440 + 1316)
        self.assertEqual(lp.collated_table_minutes(56), 11*1440 + 523)
        self.assertEqual(lp.collated_table_minutes(58), 11*1440 + 1108)
        self.assertEqual(lp.collated_table_minutes(1403), 284*1440 + 988)
        self.assertEqual(lp.collated_table_minutes(88), 17*1440 + 1234)
        self.assertEqual(lp.collated_table_minutes(145), 29*1440 + 608)
        self.assertEqual(lp.collated_table_minutes(383), 77*1440 + 1031)
        self.assertEqual(lp.collated_table_minutes(397), 80*1440 + 801)

    def test_expanded_clock_binding(self):
        from tools.timing_tests.lilly_profections import annual_lord_periods
        parts = annual_lord_periods(1800 - 145, 0, 0, 365,
                                    clock="collated-printed-table")
        self.assertEqual(parts[0].end, Fraction(29 * 1440 + 608, 1440))
        with self.assertRaises(ValueError):
            annual_lord_periods(1800 - 50, 0, 0, 365,
                                 clock="collated-printed-table")

    def test_contact_arithmetic_and_threshold_failure(self):
        rows = lp.contact_audit()
        self.assertEqual(len(rows), 10)
        self.assertEqual(rows[2]["printed_ordinal"], 80)
        self.assertEqual(rows[2]["arcminutes"], 383)
        self.assertEqual(rows[2]["rounding_candidates"][0]["nearest_half_up"], 78)
        self.assertEqual(rows[3]["rounding_candidates"][0]["truncate"], 162)
        self.assertEqual(rows[4]["rounding_candidates"][0]["truncate"], 235)
        self.assertEqual(rows[5]["printed_ordinal"], 264)
        self.assertFalse(rows[5]["source_cell_uncertain"])
        self.assertEqual(rows[6]["printed_ordinal"], 284)
        self.assertEqual(lp.threshold_intersection(), {"all_rows": (), "two_row_subset": ()})

    def test_ordinal_labels_and_printed_anomalies(self):
        for feb in (28, 29):
            labels = lp.calendar_labels(9, 19, february_days=feb)
            self.assertEqual(len(set(labels)), 365 + (feb == 29))
            self.assertEqual(labels[0], (9, 19))
            self.assertEqual(labels[-1], (9, 18))
            self.assertEqual(lp.ordinal_date(18, 9, 19, february_days=feb), (10, 6))
        self.assertEqual(lp.ordinal_date(284, 9, 19, february_days=28), (6, 29))
        self.assertEqual(lp.ordinal_date(284, 9, 19, february_days=29), (6, 28))
        self.assertEqual(lp.literal_selected_dates(164), ((2, 29), (3, 1)))
        self.assertEqual(lp.literal_selected_dates(444), ((5, 20),))
        self.assertEqual(lp.ordinal_date(244, 9, 19, february_days=28), (5, 20))
        self.assertEqual(lp.literal_selected_dates(284), ((6, 29),))
        with self.assertRaises(ValueError):
            lp.ordinal_date(0, 9, 19, february_days=28)

    def test_literal_p722_inventory_and_comparators(self):
        self.assertEqual(len(lp.P722_LITERAL_CELLS), 366)
        self.assertEqual(set(lp.P722_LITERAL_CELLS), set(
            lp.calendar_labels(9, 19, february_days=29)))
        self.assertEqual({d for d, n in lp.P722_LITERAL_CELLS.items() if n is None},
                         {(9,3),(9,7),(1,20),(3,12),(3,13),(4,8),(4,11),
                          (7,20),(8,19),(8,20),(8,27)})
        self.assertTrue(all(lp.P722_LITERAL_CELLS[d] == n
                            for d, n in lp.SEPTEMBER_TABLE_ANCHORS.items()))
        self.assertEqual(lp.literal_calendar_dates(164), ((2,29),(3,1)))
        self.assertEqual(lp.literal_calendar_dates(244), ())
        self.assertEqual(lp.literal_calendar_dates(444), ((5,20),))
        self.assertEqual(lp.literal_calendar_dates(365), ((9,18),))
        self.assertEqual(lp.literal_calendar_dates(366), ())
        def counts(feb):
            return Counter("unknown" if raw is None else "extra" if normal is None
                           else raw-normal for _,raw,normal in
                           lp.literal_calendar_comparison(february_days=feb))
        self.assertEqual(counts(28), {0:353,"unknown":11,"extra":1,200:1})
        self.assertEqual(counts(29), {0:163,-1:191,"unknown":11,199:1})

    def test_return_interpolation(self):
        # 25 arcminutes = 1500 arcseconds; daily motion 59'10" printed.
        self.assertEqual(lp.exact_daily_return_minutes(1500, 0, 3550),
                         Fraction(1440 * 1500, 3550))
        self.assertEqual(lp.exact_daily_return_minutes(100, 360*3600-100, 400), 720)
        self.assertEqual(lp.exact_daily_return_minutes(123, 123, 400), 0)
        # Maginus nearest 59'8" printed table example: truncate seconds
        # separately for the 20 and 5 arcminute parts.
        self.assertEqual(sum(int(lp.exact_daily_return_minutes(x, 0, 3548) * 60)
                             for x in (1200, 300)), 10*3600+8*60+47)
        with self.assertRaises(ValueError):
            lp.exact_daily_return_minutes(400, 0, 400)

    def test_fortune_source_specific_wrap(self):
        circle = 360*3600
        self.assertEqual(lp.revolution_fortune(100, 300, circle-100), 100)
        self.assertEqual(lp.revolution_fortune(300, 100, 50), circle-150)

    def test_invalid_coordinates(self):
        for bad in (-1, 1801, True, 1.0):
            with self.assertRaises(ValueError):
                lp.collated_table_minutes(bad)
        with self.assertRaises(ValueError):
            lp.calendar_labels(2, 29, february_days=28)
        with self.assertRaises(ValueError):
            lp.calendar_labels(1, 1, february_days=30)
        with self.assertRaises(ValueError):
            lp.revolution_fortune(0, 0, True)


if __name__ == "__main__":
    unittest.main()
