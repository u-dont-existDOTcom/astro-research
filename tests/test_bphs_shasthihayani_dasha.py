"""Synthetic tests for BPHS Shasthihayani Dasha source variants."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_shasthihayani_dasha import (  # noqa: E402
    LORD_ORDER,
    SANSKRIT_28_STAR_MAPPING,
    ALTERNATE_ENGLISH_27_STAR_MAPPING,
    build_sequence,
)


class ShasthihayaniTests(unittest.TestCase):
    def test_sanskrit_grouping_variant_has_28_units_and_3_4_alternation(self):
        self.assertEqual(len(SANSKRIT_28_STAR_MAPPING), 28)
        counts = [sum(1 for lord in SANSKRIT_28_STAR_MAPPING.values() if lord == x)
                  for x in LORD_ORDER]
        self.assertEqual(counts, [3, 4, 3, 4, 3, 4, 3, 4])

    def test_santhanam_table_variant_preserves_nonconsecutive_assignment(self):
        self.assertEqual(len(ALTERNATE_ENGLISH_27_STAR_MAPPING), 27)
        self.assertNotIn("Chitra", ALTERNATE_ENGLISH_27_STAR_MAPPING)
        self.assertEqual(ALTERNATE_ENGLISH_27_STAR_MAPPING["Punarvasu"], "Jupiter")
        self.assertEqual(ALTERNATE_ENGLISH_27_STAR_MAPPING["Uttara Ashadha"], "Sun")
        self.assertEqual(ALTERNATE_ENGLISH_27_STAR_MAPPING["Revati"], "Mars")

    def test_sanskrit_variant_sequence_and_duration(self):
        result = build_sequence("Ashwini")
        self.assertEqual(result.starting_lord, "Jupiter")
        self.assertEqual([x.planet for x in result.periods], list(LORD_ORDER))
        self.assertEqual([x.years for x in result.periods], [10, 10, 10, 6, 6, 6, 6, 6])
        self.assertEqual(result.total_years, 60)
        self.assertEqual(result.balance_policy, "not_specified_in_BPHS_vv40_41")

    def test_santhanam_variant_is_distinct(self):
        result = build_sequence(
            "Punarvasu", variant="santhanam_nonconsecutive_table"
        )
        self.assertEqual(result.starting_lord, "Jupiter")
        self.assertEqual(result.variant, "santhanam_nonconsecutive_table")
        # Under the Sanskrit grouping interpretation Punarvasu is in Sun's group.
        other = build_sequence("Punarvasu")
        self.assertEqual(other.starting_lord, "Sun")

    def test_chitra_is_not_filled_in_for_santhanam_table(self):
        with self.assertRaises(ValueError):
            build_sequence("Chitra", variant="santhanam_nonconsecutive_table")
        self.assertEqual(build_sequence("Chitra").starting_lord, "Moon")

    def test_invalid_birth_star_and_variant_rejected(self):
        with self.assertRaises(ValueError):
            build_sequence("Unknown")
        with self.assertRaises(ValueError):
            build_sequence(None)
        with self.assertRaises(ValueError):
            build_sequence("Ashwini", variant="unknown")


if __name__ == "__main__":
    unittest.main()

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]