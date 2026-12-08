"""Synthetic source-arithmetic tests for BPHS Kalachakra Dasha."""
from __future__ import annotations

import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_kalachakra_source import (  # noqa: E402
    APASAVYA_BASE_SAVYA_ROW, APSAVYA_INTERPRETATION_RULES, APSAVYA_TRANSLATION_NOTES, CH64_AMSA_TABLE_PRINTED_PAGE, CH64_AMSA_TABLE_ROWS,
    PURNA_AYU_BY_NAVAMSA, ROWS, ROW_REVERSAL_PAIRS, SIGN_YEARS,
    antardasha_window, apsavya_friendship_override, balance_from_elapsed_years,
    elapsed_years_actual_quarter, elapsed_years_fixed_15,
    longitude_balance, navamsa_sign_from_nakshatra_pada,
    purna_ayu_from_navamsa_sign, row_for_nakshatra_pada, row_total,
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

    def test_all_twelve_chapter64_amsa_tables_map_to_eight_savya_templates(self):
        expected = {
            "Ar": "S1/1", "Ta": "S1/2", "Ge": "S1/3", "Cn": "S1/4",
            "Le": "S2/1", "Vi": "S2/2", "Li": "S2/3", "Sc": "S2/4",
            "Sg": "S1/1", "Cp": "S1/2", "Aq": "S1/3", "Pi": "S1/4",
        }
        self.assertEqual(CH64_AMSA_TABLE_ROWS, expected)
        self.assertEqual(set(CH64_AMSA_TABLE_PRINTED_PAGE), set(expected))
        self.assertEqual(len(set(CH64_AMSA_TABLE_ROWS.values())), 8)
        for amsa, row_id in expected.items():
            self.assertTrue(row_id.startswith("S"))
            self.assertEqual(row_total(row_id), PURNA_AYU_BY_NAVAMSA[amsa])

    def test_apsavya_rows_are_reverse_templates_not_separately_printed_ch64_tables(self):
        self.assertEqual(APASAVYA_BASE_SAVYA_ROW, {
            "A2/4": "S1/1", "A2/3": "S1/2", "A2/2": "S1/3", "A2/1": "S1/4",
            "A1/4": "S2/1", "A1/3": "S2/2", "A1/2": "S2/3", "A1/1": "S2/4",
        })
        for apsavya, savya in APASAVYA_BASE_SAVYA_ROW.items():
            self.assertEqual(ROWS[apsavya], tuple(reversed(ROWS[savya])))

    def test_apsavya_outcome_rules_use_chapter64_not_chapter46_numbering(self):
        self.assertEqual([x["verse"] for x in APSAVYA_INTERPRETATION_RULES],
                         ["64.56", "64.57", "64.58"])
        self.assertEqual([x["pramana_verse"] for x in APSAVYA_INTERPRETATION_RULES],
                         ["65.56", "65.57", "65.58"])
        self.assertEqual(APSAVYA_INTERPRETATION_RULES[0]["rule_id"],
                         "apsavya_same_result_framework")
        self.assertIn("Do not reverse", APSAVYA_INTERPRETATION_RULES[0]["implementation_note"])
        self.assertEqual(APSAVYA_INTERPRETATION_RULES[1]["operational_status"],
                         "EXPLANATORY_NOT_COMPUTABLE")

    def test_goud_apsavya_sign_lord_nature_note_is_separate_from_sanskrit_verses(self):
        self.assertEqual(len(APSAVYA_TRANSLATION_NOTES), 1)
        note=APSAVYA_TRANSLATION_NOTES[0]
        self.assertEqual(note["locator"], "printed p.834 prose note following the Chapter 64 outcome verses")
        self.assertEqual(note["note_type"], "TRANSLATOR_EXPLANATORY_PROSE_NOT_A_SANSKRIT_VERSE")
        self.assertEqual(note["implementation_status"], "NOT_COMPUTED")
        self.assertEqual(len(note["unresolved_inputs"]), 2)

    def test_apsavya_friendship_rule_applies_only_the_two_stated_overrides(self):
        self.assertEqual(apsavya_friendship_override("malefic", "friend"), "favourable")
        self.assertEqual(apsavya_friendship_override("benefic", "enemy"), "unfavourable")
        self.assertEqual(apsavya_friendship_override("benefic", "friend"), "not_specified")
        self.assertEqual(apsavya_friendship_override("malefic", "enemy"), "not_specified")
        self.assertEqual(apsavya_friendship_override("unknown", "friend"), "not_specified")
        with self.assertRaises(ValueError):
            apsavya_friendship_override("neutral", "friend")

    def test_all_108_nakshatra_padas_select_savya_table_or_apsavya_reverse(self):
        module = __import__("bphs_kalachakra_source")
        checked = 0
        for group, members in module.GROUPS.items():
            for nakshatra in members:
                for pada in range(1, 5):
                    row_id = f"{group}/{pada}"
                    longitude = Fraction((nakshatra - 1) * 40, 3) + Fraction((pada - 1) * 10, 3)
                    balance = longitude_balance(longitude)
                    self.assertEqual(balance.row_id, row_id)
                    if group.startswith("S"):
                        self.assertEqual(CH64_AMSA_TABLE_ROWS[balance.navamsa_sign], row_id)
                    else:
                        base = APASAVYA_BASE_SAVYA_ROW[row_id]
                        self.assertEqual(ROWS[row_id], tuple(reversed(ROWS[base])))
                    checked += 1
        self.assertEqual(checked, 27 * 4)

    def test_purna_ayu_scale_has_all_twelve_navamsa_signs(self):
        expected = {
            "Ar": 100, "Le": 100, "Sg": 100,
            "Ta": 85, "Vi": 85, "Cp": 85,
            "Ge": 83, "Li": 83, "Aq": 83,
            "Cn": 86, "Sc": 86, "Pi": 86,
        }
        self.assertEqual(PURNA_AYU_BY_NAVAMSA, expected)
        for sign, years in expected.items():
            self.assertEqual(purna_ayu_from_navamsa_sign(sign), years)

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
        self.assertEqual(result.purna_ayu_years, 83)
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
        self.assertEqual(mrigasira_four.purna_ayu_years, 86)
        # The worked 46.90-91 Mrigasira-4 example uses a 100-year Apsavya row.
        # The 86-year Purna Ayu from 46.89 is a separate age-level output.
        self.assertEqual(mrigasira_four.row_id, "A2/4")
        self.assertEqual(mrigasira_four.row_total_years, 100)
        self.assertEqual((mrigasira_four.deha, mrigasira_four.jeeva), ("Ar", "Sg"))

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
        aries_md = next(p for p in balance.periods if p.sign == "Ar")
        aries_children = antardasha_window(balance, aries_md)
        self.assertEqual(aries_children[0].sign, "Ar")
        self.assertEqual(aries_children[0].full_years, Fraction(49, 100))
        self.assertEqual([p.sign for p in children],
                         ["Ta", "Ge", "Cn", "Le", "Vi", "Li", "Sc", "Sg", "Ar"])

    def test_all_144_chapter64_antardasha_rotations_conserve_parent_period(self):
        module = __import__("bphs_kalachakra_source")
        checked = 0
        for group, members in module.GROUPS.items():
            for pada in range(1, 5):
                nakshatra = members[0]
                longitude = Fraction((nakshatra - 1) * 40, 3) + Fraction((pada - 1) * 10, 3)
                balance = longitude_balance(longitude)
                self.assertEqual(balance.birth_row_position, 0)
                for md in balance.periods:
                    children = antardasha_window(balance, md)
                    self.assertEqual(len(children), 9)
                    self.assertEqual(sum((child.full_years for child in children), Fraction(0)), md.full_years)
                    self.assertEqual([child.sign for child in children],
                                     [balance.row_signs[(md.row_position + i) % 9] for i in range(9)])
                    self.assertEqual([child.row_position for child in children],
                                     [(md.row_position + i) % 9 for i in range(9)])
                    self.assertEqual([child.wrap_index for child in children],
                                     [(md.row_position + i) // 9 for i in range(9)])
                    self.assertEqual(children[0].full_start, md.full_start)
                    self.assertEqual(children[-1].full_end, md.full_end)
                    checked += 1
        self.assertEqual(checked, 16 * 9)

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
