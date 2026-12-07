"""Synthetic tests for BPHS Ashtottari Dasha."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_ashtottari_dasha import (  # noqa: E402
    LORDS,
    build_timeline,
    cycle_length_years,
    locate_birth_unit,
)


class AshtottariUnitTests(unittest.TestCase):
    def test_28_unit_sequence_and_group_sizes(self):
        self.assertEqual(len(LORDS), 8)
        self.assertEqual([x.group_size for x in LORDS], [4, 3, 4, 3, 4, 3, 4, 3])
        self.assertEqual(len(__import__("bphs_ashtottari_dasha").NAKSHATRA_UNITS), 28)
        self.assertEqual(cycle_length_years(), 108)

    def test_ardra_starts_sun_group(self):
        index, unit, fraction = locate_birth_unit(66 + 40 / 60)
        self.assertEqual((index, unit.name), (0, "Ardra"))
        self.assertEqual(unit.lord_index, 0)
        self.assertAlmostEqual(fraction, 0)

    def test_abhijit_is_a_distinct_saturn_unit(self):
        start = 276 + 40 / 60
        end = 280 + 53 / 60 + 20 / 3600
        index, unit, fraction = locate_birth_unit((start + end) / 2)
        self.assertEqual(unit.name, "Abhijit")
        self.assertEqual(unit.lord_index, 4)
        self.assertEqual(unit.unit_index_within_lord, 2)
        self.assertAlmostEqual(fraction, 0.5)

    def test_shravana_remainder_is_the_fourth_saturn_unit(self):
        start = 280 + 53 / 60 + 20 / 3600
        index, unit, fraction = locate_birth_unit(start)
        self.assertEqual(unit.name, "Shravana (after Abhijit)")
        self.assertEqual(unit.lord_index, 4)
        self.assertEqual(unit.unit_index_within_lord, 3)

    def test_wraparound_rahu_group_and_venus_group(self):
        _, ashvini, _ = locate_birth_unit(0.0)
        _, mrigashira, _ = locate_birth_unit(60.0)
        self.assertEqual((ashvini.lord_index, ashvini.unit_index_within_lord), (6, 2))
        self.assertEqual((mrigashira.lord_index, mrigashira.unit_index_within_lord), (7, 2))


class AshtottariTimelineTests(unittest.TestCase):
    def test_full_birth_balance_at_start_of_ardra(self):
        periods = build_timeline(66 + 40 / 60, horizon_years=120)
        self.assertEqual(periods[0].planet, "Sun")
        self.assertAlmostEqual(periods[0].end_age_years, 6.0)
        self.assertTrue(periods[0].is_birth_balance)

    def test_birth_balance_reduces_as_moon_moves_through_group(self):
        # Punarvasu is the second of four Sun units; at its start 3/4 of
        # the Sun's 6-year period remains.
        periods = build_timeline(80.0, horizon_years=120)
        self.assertEqual(periods[0].planet, "Sun")
        self.assertAlmostEqual(periods[0].end_age_years, 4.5)

        # At the end of Ashlesha, only a tiny fraction of Sun remains.
        near_end = 120.0 - 1e-6
        periods2 = build_timeline(near_end, horizon_years=120)
        self.assertEqual(periods2[0].planet, "Sun")
        self.assertLess(periods2[0].end_age_years, 0.00001)

    def test_sequence_advances_after_birth_balance(self):
        periods = build_timeline(66 + 40 / 60, horizon_years=30)
        self.assertEqual(
            [x.planet for x in periods[:4]],
            ["Sun", "Moon", "Mars", "Mercury"],
        )
        self.assertAlmostEqual(periods[1].start_age_years, 6.0)
        self.assertAlmostEqual(periods[1].end_age_years, 21.0)

    def test_360_day_and_tropical_years_are_explicit(self):
        savana = build_timeline(66 + 40 / 60, year_basis="savanna_360", horizon_years=1)
        tropical = build_timeline(66 + 40 / 60, year_basis="tropical", horizon_years=1)
        self.assertAlmostEqual(savana[0].duration_days, 6 * 360)
        self.assertAlmostEqual(tropical[0].duration_days, 6 * 365.2425)

    def test_invalid_inputs_rejected(self):
        for value in (-0.1, 360.0, float("nan"), "10"):
            with self.assertRaises(ValueError):
                locate_birth_unit(value)
        with self.assertRaises(ValueError):
            build_timeline(66.7, year_basis="unknown")
        with self.assertRaises(ValueError):
            build_timeline(66.7, horizon_years=0)
        with self.assertRaises(ValueError):
            build_timeline(66.7, horizon_years="ten")


if __name__ == "__main__":
    unittest.main()

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]