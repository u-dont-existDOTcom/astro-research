"""Synthetic tests for source-based Zi Wei cycle indexes."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from ziwei_classical_cycles import (  # noqa: E402
    PALACE_NAMES,
    ZiWeiCycleInput,
    calculate_cycles,
    decade_start_and_direction,
    minor_start_and_direction,
)


# One invented bijection from the twelve palace sequence to branch positions.
EXAMPLE_PALACE_BRANCHES = tuple(range(12))


class ZiWeiDecadeStartTests(unittest.TestCase):
    def test_classical_adjacent_palace_rule(self):
        # Yang male and Yin female start at Parents and move forward.
        self.assertEqual(decade_start_and_direction("male", "yang"), (11, 1))
        self.assertEqual(decade_start_and_direction("female", "yin"), (11, 1))
        # Yin male and Yang female start at Siblings and move backward.
        self.assertEqual(decade_start_and_direction("male", "yin"), (1, -1))
        self.assertEqual(decade_start_and_direction("female", "yang"), (1, -1))

    def test_modern_software_variant_starts_in_life_palace(self):
        self.assertEqual(
            decade_start_and_direction(
                "male", "yang", "suanqiu_ziwei_chart_0_1_0"
            ),
            (0, 1),
        )

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            decade_start_and_direction("unknown", "yang")
        with self.assertRaises(ValueError):
            decade_start_and_direction("male", "other")


class ZiWeiMinorLimitTests(unittest.TestCase):
    def test_birth_branch_groups_map_to_source_start_branches(self):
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


class ZiWeiCycleOutputTests(unittest.TestCase):
    def _input(self, **overrides):
        values = dict(
            natal_palace_branches=EXAMPLE_PALACE_BRANCHES,
            gender="male",
            birth_year_polarity="yang",
            five_element_bureau=2,
            birth_year_branch=2,
            current_nominal_age=1,
            current_year_branch=9,
        )
        values.update(overrides)
        return ZiWeiCycleInput(**values)

    def test_nominal_age_one_starts_minor_limit_in_source_branch(self):
        result = calculate_cycles(self._input())
        self.assertEqual(result.minor_start_branch, 4)
        self.assertEqual(result.minor_branch, 4)
        self.assertEqual(result.minor_palace_index, 4)
        self.assertIsNone(result.decade_palace_index)

    def test_decade_boundary_and_first_five_last_five_split(self):
        age2 = calculate_cycles(self._input(current_nominal_age=2))
        self.assertEqual(age2.decade_palace_index, 11)  # Parents
        self.assertEqual(age2.years_into_decade, 0)
        self.assertEqual(age2.dipper_phase, "first_five_years")
        age6 = calculate_cycles(self._input(current_nominal_age=6))
        self.assertEqual(age6.years_into_decade, 4)
        self.assertEqual(age6.dipper_phase, "first_five_years")
        age7 = calculate_cycles(self._input(current_nominal_age=7))
        self.assertEqual(age7.years_into_decade, 5)
        self.assertEqual(age7.dipper_phase, "last_five_years")
        age12 = calculate_cycles(self._input(current_nominal_age=12))
        self.assertEqual(age12.decade_palace_index, 0)  # Life
        self.assertEqual(age12.decade_index, 1)

    def test_modern_software_decade_start_is_separate(self):
        classical = calculate_cycles(self._input(
            current_nominal_age=2,
            decade_start_variant="classical_adjacent_palace",
        ))
        modern = calculate_cycles(self._input(
            current_nominal_age=2,
            decade_start_variant="suanqiu_ziwei_chart_0_1_0",
        ))
        self.assertEqual(classical.decade_palace_index, 11)
        self.assertEqual(modern.decade_palace_index, 0)

    def test_minor_and_tai_sui_branch_map_to_natal_palaces(self):
        # Invented mapping is deliberately non-identity to test coordinate separation.
        branches = (4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3)
        result = calculate_cycles(self._input(
            natal_palace_branches=branches,
            birth_year_branch=2,
            current_nominal_age=1,
            current_year_branch=4,
        ))
        self.assertEqual(result.minor_branch, 4)
        self.assertEqual(result.minor_palace_index, 0)
        self.assertEqual(result.tai_sui_branch, 4)
        self.assertEqual(result.tai_sui_palace_index, 0)
        self.assertTrue(result.minor_tai_sui_same_palace)

    def test_decade_minor_and_tai_sui_interaction_positions(self):
        result = calculate_cycles(self._input(
            current_nominal_age=2,
            current_year_branch=10,
        ))
        self.assertEqual(result.decade_palace_index, 11)
        self.assertEqual(result.minor_palace_index, 5)
        self.assertEqual(result.tai_sui_palace_index, 10)
        self.assertFalse(result.decade_minor_same_palace)
        self.assertFalse(result.decade_tai_sui_same_palace)
        self.assertFalse(result.minor_tai_sui_same_palace)

    def test_requires_complete_natal_palace_branch_mapping(self):
        with self.assertRaises(ValueError):
            calculate_cycles(self._input(natal_palace_branches=(0,) * 12))
        with self.assertRaises(ValueError):
            calculate_cycles(self._input(natal_palace_branches=tuple(range(11))))
        with self.assertRaises(ValueError):
            calculate_cycles(self._input(current_nominal_age=0))
        with self.assertRaises(ValueError):
            calculate_cycles(self._input(current_nominal_age=2.5))
        with self.assertRaises(ValueError):
            calculate_cycles(self._input(current_year_branch=True))
        with self.assertRaises(ValueError):
            calculate_cycles(self._input(birth_year_branch=False))


if __name__ == "__main__":
    unittest.main()

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]