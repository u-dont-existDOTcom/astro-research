"""Synthetic tests for BPHS Chakra Dasha."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_chakra_dasha import (  # noqa: E402
    build_chakra_dasha,
    start_sign_for_birth_phase,
)


class ChakraDashaTests(unittest.TestCase):
    def test_start_sign_depends_on_birth_phase(self):
        common = dict(lagna_sign=0, lagna_lord_sign=5, second_house_sign=1)
        self.assertEqual(start_sign_for_birth_phase("night", **common), 0)
        self.assertEqual(start_sign_for_birth_phase("day", **common), 5)
        self.assertEqual(start_sign_for_birth_phase("sandhya", **common), 1)

    def test_forward_and_reverse_are_explicit_variants(self):
        forward = build_chakra_dasha(0, direction="forward")
        reverse = build_chakra_dasha(0, direction="reverse")
        self.assertEqual([x.sign_index for x in forward], list(range(12)))
        self.assertEqual([x.sign_index for x in reverse], [0, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1])

    def test_twelve_ten_year_periods_make_120_year_cycle(self):
        result = build_chakra_dasha(4, direction="forward")
        self.assertEqual(len(result), 12)
        self.assertEqual([x.years for x in result], [10] * 12)
        self.assertEqual(result[-1].end_age_years, 120)

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            start_sign_for_birth_phase("unknown", lagna_sign=0, lagna_lord_sign=1, second_house_sign=2)
        with self.assertRaises(ValueError):
            start_sign_for_birth_phase("day", lagna_sign=0, lagna_lord_sign=12, second_house_sign=2)
        with self.assertRaises(ValueError):
            build_chakra_dasha(0, direction="unknown")


if __name__ == "__main__":
    unittest.main()

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]