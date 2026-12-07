"""Synthetic tests for BPHS Kaala Dasha."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_kaala_dasha import PLANET_ORDER, build_kaala_dasha  # noqa: E402


class KaalaDashaTests(unittest.TestCase):
    def test_purna_and_mugdha_use_two_fifteenths(self):
        for phase in ("purna", "mugdha"):
            result = build_kaala_dasha(phase, 15)
            self.assertAlmostEqual(result.base_years, 2)
            self.assertEqual(result.periods[0].years, 2)
            self.assertEqual(result.periods[-1].years, 18)

    def test_khanda_and_sudha_use_four_fifteenths(self):
        for phase in ("khanda", "sudha"):
            result = build_kaala_dasha(phase, 7.5)
            self.assertAlmostEqual(result.base_years, 2)
            self.assertEqual(result.periods[0].years, 2)
            self.assertEqual(result.periods[-1].years, 18)

    def test_nine_planets_follow_natural_serial_order(self):
        result = build_kaala_dasha("purna", 10)
        self.assertEqual([x.planet for x in result.periods], list(PLANET_ORDER))
        self.assertEqual([x.serial_number for x in result.periods], list(range(1, 10)))
        self.assertAlmostEqual(result.total_years, result.base_years * 45)

    def test_phase_elapsed_bounds(self):
        with self.assertRaises(ValueError):
            build_kaala_dasha("purna", 20.1)
        with self.assertRaises(ValueError):
            build_kaala_dasha("khanda", 10.1)
        with self.assertRaises(ValueError):
            build_kaala_dasha("other", 1)
        with self.assertRaises(ValueError):
            build_kaala_dasha("purna", float("nan"))


if __name__ == "__main__":
    unittest.main()

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]