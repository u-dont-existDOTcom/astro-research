from datetime import datetime, timezone, timedelta
from fractions import Fraction
import unittest

from tools.timing_tests.lilly_nominal_date_realization import (
    PT, NB, TABLE_MAX, MODERN_YEAR, nominal_offsets, calendar_components, printed_sweep,
)
from tools.timing_tests.lilly_primary_direction_keys import printed_naibod_age


class NominalDateRealizationTests(unittest.TestCase):
    def test_ptolemy_nominal_vs_elapsed(self):
        b=datetime(2000,1,31,12,tzinfo=timezone.utc)
        r=nominal_offsets(6,b)
        self.assertEqual(r[PT[0]],MODERN_YEAR/10)
        self.assertEqual(r[PT[1]],36)
        self.assertEqual(r[PT[2]],35) # leap year February clamp + six elapsed days
        self.assertEqual(nominal_offsets(0,b)[PT[2]],0)

    def test_calendar_single_clamp_and_utc_anchor(self):
        b=datetime(2000,2,29,12,tzinfo=timezone.utc)
        self.assertEqual(calendar_components(b,years=1),365)
        # 13 months added in one step: March 29, not March 28.
        self.assertEqual(calendar_components(b,years=1,months=1),394)
        self.assertEqual(calendar_components(b,years=1,hours=6),Fraction(1461,4))
        offset=b.astimezone(timezone(timedelta(hours=9)))
        self.assertEqual(nominal_offsets(715,b),nominal_offsets(715,offset))
        with self.assertRaises(ValueError):
            nominal_offsets(715,b.replace(tzinfo=None))

    def test_naibod_works_and_refuses_unknowns(self):
        b=datetime(2000,1,1,tzinfo=timezone.utc)
        r=nominal_offsets(715,b)
        y,d,h=printed_naibod_age(715)
        self.assertEqual((y,d,h),(12,33,14))
        self.assertEqual(r[NB[1]],12*365+33+Fraction(14,24))
        self.assertEqual(r[NB[2]]-r[NB[1]],3)
        self.assertEqual(r[NB[3]]-r[NB[1]],3)
        for arc in (39,99,TABLE_MAX+1):
            r=nominal_offsets(arc,b)
            self.assertIsNotNone(r[NB[0]])
            self.assertTrue(all(r[k] is None for k in NB[1:]))

    def test_labeled_sweep(self):
        r=printed_sweep()
        self.assertEqual(len(r["values"]),5369)
        self.assertEqual(len(r["unresolved"]),91)
        self.assertEqual(set(r["values"]) | set(r["unresolved"]),set(range(TABLE_MAX+1)))
        self.assertTrue(all(x%60==39 for x in r["unresolved"]))
        self.assertEqual(r["adjacent_nonincreasing"],{})
        known=list(r["values"].values())
        self.assertTrue(all(b>a for a,b in zip(known,known[1:])))
        self.assertLess(r["minimum_error"],r["maximum_error"])
