"""Synthetic source-arithmetic tests for BPHS Kalachakra Dasha."""
from __future__ import annotations

import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_kalachakra_source import (  # noqa: E402
    ROWS, ROW_REVERSAL_PAIRS, SIGN_YEARS, antardasha_window, balance_from_elapsed_years,
    elapsed_years_actual_quarter, elapsed_years_fixed_15,
    longitude_balance, navamsa_sign_from_nakshatra_pada,
    row_for_nakshatra_pada, row_total,
    validate_source_registry,
)


class KalachakraSourceRegistryTests(unittest.TestCase):
    def test_all_source_groups_and_sixteen_rows_validate(self):
        validate_source_registry()
        self.assertEqual(len(ROWS), 16)

    def test_savya_apsavya_rows_are_exact_reversals_but_remain_separate(self):
        self.assertEqual(len(ROW_REVERSAL_PAIRS), 8)
        self.assertEqual(set(ROW_REVERSAL_PAIRS) | set(ROW_REVERSAL_PAIRS.values()), set(ROWS))
        for savya, apsavya in ROW_REVERSAL_PAIRS.items():
            self.assertEqual(ROWS[apsavya], tuple(reversed(ROWS[savya])))

    def test_row_membership_and_sign_years(self):
        self.assertEqual(row_for_nakshatra_pada(1, 1), "S1/1")
        self.assertEqual(row_for_nakshatra_pada(2, 3), "S2/3")
        self.assertEqual(row_for_nakshatra_pada(4, 1), "A1/1")
        self.assertEqual(row_for_nakshatra_pada(5, 4), "A2/4")
        self.assertEqual(row_total("S1/1"), 100)
        self.assertEqual(row_total("S1/2"), 85)
        self.assertEqual(row_total("S1/3"), 83)
        self.assertEqual(row_total("S1/4"), 86)
        self.assertEqual(SIGN_YEARS["Ar"], 7)
        self.assertEqual(SIGN_YEARS["Ta"], 16)

    def test_bphs_46_93_krittika_three_example(self):
        # Moon = 1 sign, 4°50' = 34°50'; 90 kalas into Krittika-3.
        result = longitude_balance(Fraction(2090, 60))
        self.assertEqual((result.nakshatra, result.pada, result.row_id), (3, 3, "S1/3"))
        self.assertEqual(result.navamsa_sign, "Aq")
        self.assertEqual(result.fraction_in_pada, Fraction(90, 200))
        self.assertEqual(result.row_total_years, 83)
        self.assertEqual(result.elapsed_row_years, Fraction(747, 20))  # 37.35
        self.assertEqual((result.birth_sign, result.birth_lord), ("Cp", "Saturn"))
        self.assertEqual(result.elapsed_in_birth_md, Fraction(7, 20))
        self.assertEqual(result.birth_md_remaining_years, Fraction(73, 20))  # 3.65
        self.assertEqual([p.sign for p in result.periods],
                         ["Cp", "Sg", "Ar", "Ta", "Ge", "Ta", "Ar", "Pi", "Aq"])
        # The source's printed nine-sign example includes repeated occurrences;
        # row order and occurrence identity are preserved rather than deduplicated.
        self.assertEqual(result.deha, "Ta")
        self.assertEqual(result.jeeva, "Ge")

    def test_apasavya_reverses_deha_and_jeeva_endpoints(self):
        result = balance_from_elapsed_years("A2/4", Fraction(0))
        self.assertEqual(result["deha"], "Ar")
        self.assertEqual(result["jeeva"], "Sg")
        self.assertEqual(result["birth_sign"], "Sg")

    def test_46_87_navamsa_result_is_not_silently_used_as_row_total(self):
        self.assertEqual(navamsa_sign_from_nakshatra_pada(5, 4), "Sc")
        mrigasira_four = longitude_balance(Fraction(65, 1))
        self.assertEqual((mrigasira_four.nakshatra, mrigasira_four.pada), (5, 4))
        self.assertEqual(mrigasira_four.navamsa_sign, "Sc")
        # The worked 46.90-91 Mrigasira-4 example uses a 100-year Apsavya row.
        # Keep that row total separate from the v.87 Navamsa sign until collation.
        self.assertEqual(mrigasira_four.row_total_years, 100)

    def test_fixed_15_and_actual_quarter_are_distinct_balance_methods(self):
        row = "A2/4"  # Mrigasira-4 source example, 100-year row
        elapsed_ghatikas = Fraction(13 * 3600 + 36 * 60 + 45, 3600)
        quarter_ghatikas = Fraction(14 * 3600 + 52 * 60 + 45, 3600)
        fixed = elapsed_years_fixed_15(row, elapsed_ghatikas)
        actual = elapsed_years_actual_quarter(row, elapsed_ghatikas, quarter_ghatikas)
        fixed_balance = balance_from_elapsed_years(row, fixed)
        actual_balance = balance_from_elapsed_years(row, actual)
        self.assertEqual(fixed, Fraction(363, 4))  # 90.75 years elapsed
        self.assertEqual(fixed_balance["birth_sign"], "Ta")
        self.assertEqual(fixed_balance["birth_md_remaining_years"], Fraction(9, 4))
        self.assertNotEqual(fixed, actual)
        self.assertEqual(actual_balance["birth_sign"], "Ta")
        self.assertEqual(actual_balance["birth_md_remaining_years"], Fraction(5403, 3571))
        printed_quarter = Fraction(14 * 3600 + 52 * 60 + 44, 3600)
        printed_balance = balance_from_elapsed_years(
            row, elapsed_years_actual_quarter(row, elapsed_ghatikas, printed_quarter))
        self.assertNotEqual(printed_balance["birth_md_remaining_years"],
                            actual_balance["birth_md_remaining_years"])

    def test_chapter_64_antardasha_uses_full_md_and_unchanged_row_denominator(self):
        # Aries Amsa row, Taurus MD: Taurus/Taurus = 16*16/100 = 2.56 years.
        balance = longitude_balance(Fraction(1, 2))  # Ashwini-1 / S1/1
        taurus_md = next(p for p in balance.periods if p.sign == "Ta")
        children = antardasha_window(balance, taurus_md)
        self.assertEqual(children[0].sign, "Ta")
        self.assertEqual(children[0].full_years, Fraction(256, 100))
        self.assertEqual([p.sign for p in children],
                         ["Ta", "Ge", "Cn", "Le", "Vi", "Li", "Sc", "Sg", "Ar"])

    def test_birth_md_antardasha_axis_is_clipped_not_restarted(self):
        balance = longitude_balance(Fraction(2090, 60))
        md = balance.periods[0]
        children = antardasha_window(balance, md)
        self.assertLess(children[0].full_start, 0)
        self.assertIsNone(children[0].visible_end)  # wholly pre-birth
        self.assertEqual(children[1].visible_start, 0)
        self.assertGreater(children[1].visible_end, 0)
        self.assertEqual(children[-1].full_end, md.full_end)

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            longitude_balance(True)
        with self.assertRaises(ValueError):
            longitude_balance(360)
        with self.assertRaises(ValueError):
            row_for_nakshatra_pada(28, 1)
        with self.assertRaises(ValueError):
            elapsed_years_actual_quarter("S1/1", 2, 0)


if __name__ == "__main__":
    unittest.main()
