"""Synthetic tests for BPHS Yogini Dasha."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_yogini_dasha import (  # noqa: E402
    YOGINIS,
    build_timeline,
    cycle_length_years,
    starting_yogini_index,
)


class YoginiSequenceTests(unittest.TestCase):
    def test_yogini_order_and_planet_lords(self):
        self.assertEqual(
            [(x.name, x.planet, x.years) for x in YOGINIS],
            [
                ("Mangala", "Moon", 1),
                ("Pingala", "Sun", 2),
                ("Dhanya", "Jupiter", 3),
                ("Bhramari", "Mars", 4),
                ("Bhadrika", "Mercury", 5),
                ("Ulka", "Saturn", 6),
                ("Siddha", "Venus", 7),
                ("Sankata", "Rahu", 8),
            ],
        )
        self.assertEqual(cycle_length_years(), 36)

    def test_starting_yogini_uses_birth_star_plus_three_modulo_eight(self):
        # One-based Ashwini=1; (1+3) % 8 = 4 -> fourth Yogini, Bhramari.
        self.assertEqual(starting_yogini_index(0), 3)
        # One-based Mrigashira=5; (5+3) % 8 = 0 -> eighth Yogini, Sankata.
        self.assertEqual(starting_yogini_index(4), 7)
        # One-based Ardra=6; (6+3) % 8 = 1 -> first Yogini, Mangala.
        self.assertEqual(starting_yogini_index(5), 0)

    def test_first_period_balance_uses_elapsed_birth_nakshatra_fraction(self):
        periods = build_timeline(5, 0.25, horizon_years=10)
        self.assertEqual(periods[0].yogini, "Mangala")
        self.assertAlmostEqual(periods[0].nominal_years, 1)
        self.assertAlmostEqual(periods[0].end_age_years, 0.75)
        self.assertAlmostEqual(periods[0].duration_days, 270)

    def test_following_periods_use_full_nominal_years(self):
        periods = build_timeline(5, 0.25, horizon_years=10)
        self.assertEqual(periods[1].yogini, "Pingala")
        self.assertAlmostEqual(periods[1].start_age_years, 0.75)
        self.assertAlmostEqual(periods[1].end_age_years, 2.75)
        self.assertAlmostEqual(periods[1].duration_days, 720)

    def test_yogini_sequence_repeats_after_eight_periods(self):
        periods = build_timeline(5, 0.0, horizon_years=80)
        self.assertEqual(periods[0].yogini, periods[8].yogini)
        self.assertEqual(periods[0].planet, periods[8].planet)
        self.assertEqual(periods[0].nominal_years, periods[8].nominal_years)
        self.assertEqual(periods[8].cycle_number, 1)

    def test_360_day_and_tropical_years_are_explicit_variants(self):
        savana = build_timeline(5, 0.0, year_basis="savanna_360", horizon_years=1)
        tropical = build_timeline(5, 0.0, year_basis="tropical", horizon_years=1)
        self.assertAlmostEqual(savana[0].duration_days, 360)
        self.assertAlmostEqual(tropical[0].duration_days, 365.2425)

    def test_invalid_inputs_rejected(self):
        for invalid in (-1, 27, 1.5, True):
            with self.assertRaises(ValueError):
                starting_yogini_index(invalid)
        for fraction in (-0.1, 1.0, float("nan")):
            with self.assertRaises(ValueError):
                build_timeline(0, fraction)
        with self.assertRaises(ValueError):
            build_timeline(0, 0, year_basis="unknown")
        with self.assertRaises(ValueError):
            build_timeline(0, 0, horizon_years=0)
        with self.assertRaises(ValueError):
            build_timeline(0, "half")
        with self.assertRaises(ValueError):
            build_timeline(0, 0, horizon_years="ten")


if __name__ == "__main__":
    unittest.main()

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]