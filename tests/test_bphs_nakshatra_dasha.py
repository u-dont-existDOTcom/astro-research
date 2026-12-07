"""Synthetic tests for BPHS Ch.46 Nakshatra-Dasha sequence selectors."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_nakshatra_dasha import (  # noqa: E402
    build_sequence,
    inclusive_nakshatra_count,
)


class NakshatraCountTests(unittest.TestCase):
    def test_inclusive_forward_count(self):
        self.assertEqual(inclusive_nakshatra_count(7, 7), 1)
        self.assertEqual(inclusive_nakshatra_count(7, 8), 2)
        self.assertEqual(inclusive_nakshatra_count(26, 0), 2)
        self.assertEqual(inclusive_nakshatra_count(18, 5), 15)

    def test_invalid_nakshatra_indexes_rejected(self):
        with self.assertRaises(ValueError):
            inclusive_nakshatra_count(-1, 0)
        with self.assertRaises(ValueError):
            inclusive_nakshatra_count(0, 27)


class BPHSNakshatraDashaSequenceTests(unittest.TestCase):
    def test_shodashottari_order_years_and_total(self):
        result = build_sequence("Shodashottari", 7)
        self.assertEqual(result.starting_lord, "Sun")
        self.assertEqual(
            [(x.planet, x.years) for x in result.periods],
            [
                ("Sun", 11), ("Mars", 12), ("Jupiter", 13), ("Saturn", 14),
                ("Ketu", 15), ("Moon", 16), ("Mercury", 17), ("Venus", 18),
            ],
        )
        self.assertEqual(result.total_years, 116)

    def test_dwadashottari_count_is_birth_star_to_revati(self):
        result = build_sequence("Dwadashottari", 26)
        self.assertEqual(result.count, 1)
        self.assertEqual(result.starting_lord, "Sun")
        self.assertEqual(result.total_years, 112)
        self.assertEqual(
            [x.years for x in result.periods],
            [7, 9, 11, 13, 15, 17, 19, 21],
        )

    def test_panchottari_starts_from_anuradha_mitra(self):
        result = build_sequence("Panchottari", 16)
        self.assertEqual(result.count, 1)
        self.assertEqual(result.starting_lord, "Sun")
        self.assertEqual(result.total_years, 105)
        self.assertEqual(
            [x.planet for x in result.periods],
            ["Sun", "Mercury", "Saturn", "Mars", "Venus", "Moon", "Jupiter"],
        )

    def test_chaturashiti_is_seven_twelve_year_periods(self):
        result = build_sequence("Chaturashiti-sama", 14)
        self.assertEqual(result.starting_lord, "Sun")
        self.assertEqual(result.total_years, 84)
        self.assertEqual([x.years for x in result.periods], [12] * 7)

    def test_dwisaptati_uses_eight_nine_year_periods(self):
        result = build_sequence("Dwisaptati-sama", 18)
        self.assertEqual(result.count, 1)
        self.assertEqual(result.starting_lord, "Sun")
        self.assertEqual(result.total_years, 72)
        self.assertEqual([x.years for x in result.periods], [9] * 8)
        self.assertEqual(
            result.balance_policy,
            "explicit_vimshottari_style_balance_but_fraction_rule_pending",
        )

    def test_shattrimshat_uses_shravana_start_and_ascending_years(self):
        result = build_sequence("Shattrimshat-sama", 21)
        self.assertEqual(result.count, 1)
        self.assertEqual(result.starting_lord, "Moon")
        self.assertEqual(result.total_years, 36)
        self.assertEqual([x.years for x in result.periods], list(range(1, 9)))

    def test_shatabdika_uses_the_source_stated_100_year_period_total(self):
        result = build_sequence("Shatabdika", 26)
        self.assertEqual(result.total_years, 100)
        self.assertEqual(result.starting_lord, "Sun")
        self.assertEqual(
            [(x.planet, x.years) for x in result.periods],
            [
                ("Sun", 5), ("Moon", 5), ("Venus", 10), ("Mercury", 10),
                ("Jupiter", 20), ("Mars", 20), ("Saturn", 30),
            ],
        )
        with self.assertRaises(ValueError):
            build_sequence("Shatabdika", 26, shatabdika_variant="verse_34_literal_33")

    def test_dedicated_ashtottari_and_shasthihayani_not_misrouted(self):
        with self.assertRaisesRegex(ValueError, "dedicated source-variant engine"):
            build_sequence("Ashtottari", 5)
        with self.assertRaisesRegex(ValueError, "dedicated source-variant engine"):
            build_sequence("Shasthihayani", 5)

    def test_unknown_system_rejected(self):
        with self.assertRaises(ValueError):
            build_sequence("Imaginary Dasha", 0)


if __name__ == "__main__":
    unittest.main()

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]