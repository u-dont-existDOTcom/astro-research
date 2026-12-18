"""Regression for the independently computed 2057 near-midnight new moon."""
import sys
import unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "timing_tests"))
from ziwei_newmoon_diagnostic import new_moon_utc


class NewMoonDiagnosticTests(unittest.TestCase):
    def test_moshier_places_2057_new_moon_after_beijing_midnight(self):
        result = new_moon_utc(2057, 9, 28)
        expected = datetime(2057, 9, 28, 16, 0, 35, tzinfo=timezone.utc)
        self.assertLess(abs((result - expected).total_seconds()), 2)
        self.assertEqual(result.astimezone(timezone.utc).date(), date(2057, 9, 28))
        beijing = timezone(timedelta(hours=8))
        self.assertEqual(result.astimezone(beijing).date(), date(2057, 9, 29))
        self.assertGreater(result.timestamp(), datetime(
            2057, 9, 28, 16, 0, 0, tzinfo=timezone.utc).timestamp())


if __name__ == "__main__":
    unittest.main()
