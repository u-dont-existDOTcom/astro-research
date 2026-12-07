"""Synthetic tests for Zi Wei annual auxiliary-star placements."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from ziwei_annual_stars import (  # noqa: E402
    branch_positions_to_palaces,
    calculate_annual_star_branches,
)


class ZiWeiAnnualStarTests(unittest.TestCase):
    def test_tai_sui_and_four_annual_stars(self):
        result = calculate_annual_star_branches(
            current_year_branch=0, birth_year_branch=0
        )
        self.assertEqual(result.tai_sui, 0)
        self.assertEqual(result.sangmen, 2)
        self.assertEqual(result.diaoke, 10)
        self.assertEqual(result.baihu, 8)
        self.assertEqual(result.guanfu, 4)

    def test_tian_de_yue_de_and_jie_shen(self):
        result = calculate_annual_star_branches(
            current_year_branch=1, birth_year_branch=3
        )
        self.assertEqual(result.tian_de, 10)  # Rooster start + Ox year
        self.assertEqual(result.yue_de, 1)    # Rat start + Ox year
        self.assertEqual(result.jie_shen, 7)  # Dog count backward to Rabbit birth year

    def test_annual_lu_yang_tuo_follow_year_stem(self):
        # Ji stem (index 5) has Lu Cun at Horse, Yang Ren at Goat,
        # and Tuo Luo at Snake, matching the source's Ji-Chou example.
        result = calculate_annual_star_branches(
            current_year_branch=1,
            birth_year_branch=1,
            current_year_stem=5,
        )
        self.assertEqual(result.liu_lu, 6)
        self.assertEqual(result.liu_yang, 7)
        self.assertEqual(result.liu_tuo, 5)

    def test_lu_yang_tuo_are_unknown_without_year_stem(self):
        result = calculate_annual_star_branches(0, 0)
        self.assertIsNone(result.liu_lu)
        self.assertIsNone(result.liu_yang)
        self.assertIsNone(result.liu_tuo)

    def test_flying_three_killers_by_year_trine(self):
        self.assertEqual(
            calculate_annual_star_branches(2, 0).flying_three_killers,
            (11, 3, 7),
        )
        self.assertEqual(
            calculate_annual_star_branches(0, 0).flying_three_killers,
            (5, 9, 1),
        )
        self.assertEqual(
            calculate_annual_star_branches(11, 0).flying_three_killers,
            (8, 0, 4),
        )
        self.assertEqual(
            calculate_annual_star_branches(5, 0).flying_three_killers,
            (2, 6, 10),
        )

    def test_dou_jun_month_and_hour_rule(self):
        # Tai Sui at Rat; lunar month 3 counts back to Dog; Horse hour adds 6.
        result = calculate_annual_star_branches(
            current_year_branch=0,
            birth_year_branch=0,
            birth_lunar_month=3,
            birth_hour_branch=6,
        )
        self.assertEqual(result.dou_jun, 4)
        self.assertIsNone(calculate_annual_star_branches(0, 0).dou_jun)

    def test_map_branch_positions_to_natal_palaces(self):
        # Invented non-identity map: branch b is in palace (b+3) mod 12.
        branches = tuple((i + 9) % 12 for i in range(12))
        result = calculate_annual_star_branches(0, 0)
        palaces = branch_positions_to_palaces(result, branches)
        self.assertEqual(palaces["tai_sui"], 3)
        self.assertEqual(palaces["sangmen"], 5)
        self.assertEqual(palaces["flying_three_killers"], (8, 0, 4))
        self.assertIsNone(palaces["liu_lu"])

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            calculate_annual_star_branches(12, 0)
        with self.assertRaises(ValueError):
            calculate_annual_star_branches(0, 12)
        with self.assertRaises(ValueError):
            calculate_annual_star_branches(0, 0, birth_lunar_month=13, birth_hour_branch=0)
        with self.assertRaises(ValueError):
            calculate_annual_star_branches(0, 0, birth_lunar_month=1)
        with self.assertRaises(ValueError):
            calculate_annual_star_branches(0, 0, current_year_stem=10)
        with self.assertRaises(ValueError):
            branch_positions_to_palaces(
                calculate_annual_star_branches(0, 0), (0,) * 12
            )
        with self.assertRaises(ValueError):
            branch_positions_to_palaces(
                calculate_annual_star_branches(0, 0), (False,) + tuple(range(1, 12))
            )


if __name__ == "__main__":
    unittest.main()

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]