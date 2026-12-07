"""Synthetic tests for source-based Zi Wei cycle indexes."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from ziwei_classical_cycles import (  # noqa: E402
    ZiWeiCycleInput,
    calculate_cycles,
    decade_start_and_direction,
    minor_start_and_direction,
    annual_star_positions,
)


class ZiWeiDecadeStartTests(unittest.TestCase):
    def test_classical_adjacent_palace_rule(self):
        # Yang male and Yin female start one palace before Life and move forward.
        self.assertEqual(
            decade_start_and_direction(5, "male", "yang"),
            (4, 1),
        )
        self.assertEqual(
            decade_start_and_direction(5, "female", "yin"),
            (4, 1),
        )
        # Yin male and Yang female start one palace after Life and move backward.
        self.assertEqual(
            decade_start_and_direction(5, "male", "yin"),
            (6, -1),
        )
        self.assertEqual(
            decade_start_and_direction(5, "female", "yang"),
            (6, -1),
        )

    def test_suanqiu_software_variant_starts_in_life_palace(self):
        self.assertEqual(
            decade_start_and_direction(
                5, "male", "yang", "suanqiu_ziwei_chart_0_1_0"
            ),
            (5, 1),
        )

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            decade_start_and_direction(12, "male", "yang")
        with self.assertRaises(ValueError):
            decade_start_and_direction(5, "unknown", "yang")


class ZiWeiMinorLimitTests(unittest.TestCase):
    def test_birth_branch_groups_map_to_source_start_palaces(self):
        self.assertEqual(minor_start_and_direction(2, "male"), (4, 1))
        self.assertEqual(minor_start_and_direction(6, "male"), (4, 1))
        self.assertEqual(minor_start_and_direction(10, "male"), (4, 1))
        self.assertEqual(minor_start_and_direction(8, "female"), (10, -1))
        self.assertEqual(minor_start_and_direction(0, "female"), (10, -1))
        self.assertEqual(minor_start_and_direction(4, "female"), (10, -1))
        self.assertEqual(minor_start_and_direction(5, "male"), (7, 1))
        self.assertEqual(minor_start_and_direction(9, "female"), (7, -1))
        self.assertEqual(minor_start_and_direction(11, "male"), (1, 1))

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            minor_start_and_direction(12, "male")
        with self.assertRaises(ValueError):
            minor_start_and_direction(0, "other")

    def test_age_zero_is_not_a_valid_virtual_age(self):
        common = dict(
            life_palace=0,
            gender="male",
            birth_year_polarity="yang",
            five_element_bureau=2,
            birth_year_branch=2,
            current_year_branch=0,
        )
        with self.assertRaises(ValueError):
            calculate_cycles(ZiWeiCycleInput(current_age=0, **common))


class ZiWeiCycleOutputTests(unittest.TestCase):
    def test_decade_boundary_and_five_year_split(self):
        base = dict(
            life_palace=5,
            gender="male",
            birth_year_polarity="yang",
            five_element_bureau=2,
            birth_year_branch=2,
            current_year_branch=7,
        )
        age1 = calculate_cycles(ZiWeiCycleInput(current_age=1, **base))
        self.assertIsNone(age1.decade_palace)
        age2 = calculate_cycles(ZiWeiCycleInput(current_age=2, **base))
        self.assertEqual(age2.decade_palace, 4)
        self.assertEqual(age2.years_into_decade, 0)
        self.assertEqual(age2.dipper_phase, "first_five_years")
        age6 = calculate_cycles(ZiWeiCycleInput(current_age=6, **base))
        self.assertEqual(age6.years_into_decade, 4)
        self.assertEqual(age6.dipper_phase, "first_five_years")
        age7 = calculate_cycles(ZiWeiCycleInput(current_age=7, **base))
        self.assertEqual(age7.years_into_decade, 5)
        self.assertEqual(age7.dipper_phase, "last_five_years")
        age12 = calculate_cycles(ZiWeiCycleInput(current_age=12, **base))
        self.assertEqual(age12.decade_palace, 5)
        self.assertEqual(age12.decade_index, 1)

    def test_minor_limit_age_index_variants_are_explicit(self):
        common = dict(
            life_palace=0,
            gender="male",
            birth_year_polarity="yang",
            five_element_bureau=2,
            birth_year_branch=2,
            current_age=1,
            current_year_branch=9,
        )
        age_one = calculate_cycles(ZiWeiCycleInput(
            **common, minor_age_variant="age_one_at_start"
        ))
        age_zero = calculate_cycles(ZiWeiCycleInput(
            **common, minor_age_variant="age_zero_diagnostic"
        ))
        self.assertEqual(age_one.minor_palace, 4)
        self.assertEqual(age_zero.minor_palace, 5)

    def test_annual_tai_sui_uses_current_year_branch(self):
        result = calculate_cycles(ZiWeiCycleInput(
            life_palace=0,
            gender="female",
            birth_year_polarity="yin",
            five_element_bureau=3,
            birth_year_branch=11,
            current_age=28,
            current_year_branch=6,
        ))
        self.assertEqual(result.tai_sui_palace, 6)

    def test_four_flying_stars_use_the_source_offsets(self):
        result = annual_star_positions(current_year_branch=0)
        self.assertEqual(result.tai_sui_palace, 0)
        self.assertEqual(result.sang_men_palace, 2)
        self.assertEqual(result.diao_ke_palace, 10)
        self.assertEqual(result.bai_hu_palace, 8)
        self.assertEqual(result.guan_fu_palace, 4)
        self.assertIsNone(result.liu_lu_palace)
        self.assertIsNone(result.liu_yang_palace)
        self.assertIsNone(result.liu_tuo_palace)

    def test_annual_lu_yang_tuo_use_current_year_stem(self):
        # The Complete Book's example: Ji-Chou year -> Lu Horse, Yang Goat,
        # Tuo Snake.
        result = annual_star_positions(current_year_branch=1, current_year_stem=5)
        self.assertEqual(result.liu_lu_palace, 6)
        self.assertEqual(result.liu_yang_palace, 7)
        self.assertEqual(result.liu_tuo_palace, 5)

    def test_invalid_current_year_stem_rejected(self):
        with self.assertRaises(ValueError):
            annual_star_positions(current_year_branch=0, current_year_stem=10)

    def test_invalid_sexagenary_year_pair_rejected(self):
        with self.assertRaises(ValueError):
            annual_star_positions(current_year_branch=0, current_year_stem=5)

    def test_classical_and_modern_decade_palaces_are_distinct(self):
        common = dict(
            life_palace=5,
            gender="male",
            birth_year_polarity="yang",
            five_element_bureau=2,
            birth_year_branch=2,
            current_age=2,
            current_year_branch=2,
        )
        classical = calculate_cycles(ZiWeiCycleInput(
            **common, decade_start_variant="classical_adjacent_palace"
        ))
        modern = calculate_cycles(ZiWeiCycleInput(
            **common, decade_start_variant="suanqiu_ziwei_chart_0_1_0"
        ))
        self.assertEqual(classical.decade_palace, 4)
        self.assertEqual(modern.decade_palace, 5)


if __name__ == "__main__":
    unittest.main()
