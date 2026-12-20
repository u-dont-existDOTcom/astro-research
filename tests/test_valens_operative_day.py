from datetime import date, datetime, timedelta
import unittest

from tools.timing_tests.valens_operative_day import civil_day, count_from_residual


class OperativeDayTests(unittest.TestCase):
    def test_riley_example(self):
        residual = 365 - (5 * 30 + 13) + (30 + 10) + 1
        self.assertEqual(residual, 243)
        result = count_from_residual(36, residual, 5)
        self.assertEqual((result.total_quarters, result.place, result.sign), (432 * 4, 12, 4))

    def test_quarter_days_and_wrap(self):
        r = count_from_residual(3, 2, 11)
        self.assertEqual((r.total_quarters, r.place, r.sign), (71, 5, 3))
        self.assertEqual(count_from_residual(4, 4, 11).place, 1)
        self.assertEqual(count_from_residual(0, 0, 0).place, 12)

    def test_before_and_at_birthday(self):
        born = date(1960, 3, 5)
        before = civil_day(born, date(1964, 3, 4), 1, counting="inclusive")
        at = civil_day(born, date(1964, 3, 5), 1, counting="inclusive")
        self.assertEqual((before.full_years, before.residual_days), (3, 366))
        self.assertEqual((at.full_years, at.residual_days), (4, 1))

    def test_place_independent_of_ascendant(self):
        for asc in range(12):
            places = [count_from_residual(11, day, asc) for day in range(1, 13)]
            marked = [r for r in places if r.place == 7]
            self.assertEqual([(r.residual_days, r.sign) for r in marked], [(10, (asc + 6) % 12)])

    def test_week_coverage_and_alternative(self):
        born = date(1960, 3, 5)
        start = date(1998, 5, 1)
        days = [start + timedelta(days=i) for i in range(18)]
        seq = [civil_day(born, d, 8, counting="inclusive") for d in days]
        later = [civil_day(born, d + timedelta(days=1), 8, counting="elapsed") for d in days]
        self.assertEqual(seq, later)
        self.assertEqual(sum(any(r.place == 7 for r in seq[i:i+7]) for i in range(12)), 7)

    def test_bad_inputs(self):
        for args in ((True, 0, 1), (0, -1, 0), (-1, 1, 3), (2, 0.5, 1), (1, 1, 12)):
            with self.assertRaises(ValueError):
                count_from_residual(*args)
        born = date(1980, 2, 29)
        for b, d, mode in ((born, date(1981, 4, 1), "elapsed"),
                           (born, born - timedelta(days=1), "inclusive"),
                           (born.replace(day=5), born, "guess"),
                           (datetime(1971, 5, 6), born, "inclusive")):
            with self.assertRaises(ValueError):
                civil_day(b, d, 0, counting=mode)
