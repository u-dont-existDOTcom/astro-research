"""Synthetic regression tests for BPHS Ashtakavarga primitives."""
from __future__ import annotations

import sys
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_ashtakavarga import (  # noqa: E402
    EXPECTED_BAV_TOTALS,
    EXPECTED_BAV_TOTALS_VARAHAMIHIRA,
    EXPECTED_BAV_TOTALS_SAN_THANAM_ENGLISH_OMISSION,
    EXPECTED_REKHA_COUNTS_BY_HOUSE,
    EXPECTED_REKHA_COUNTS_VARAHAMIHIRA,
    EXPECTED_REKHA_COUNTS_SAN_THANAM_ENGLISH_OMISSION,
    REKHA_HOUSES,
    GRAHA_MULTIPLIERS,
    PLANETS,
    RASHI_MULTIPLIERS,
    ashtakavarga_lifespan,
    compute_bav,
    compute_pinda,
    compute_sav,
    compute_sodhita_bav,
    derive_transit_target,
    ekadhipatya_shodhana,
    trikona_shodhana,
)

CHART = {
    "Sun": 0, "Moon": 1, "Mars": 2, "Mercury": 3,
    "Jupiter": 4, "Venus": 5, "Saturn": 6,
}
ASC = 7


class BAVConstructionTests(unittest.TestCase):
    def test_seven_planet_totals_and_separate_lagna_total(self):
        bav = compute_bav(CHART, ASC)
        self.assertEqual(set(bav), set(EXPECTED_BAV_TOTALS))
        for target, expected in EXPECTED_BAV_TOTALS.items():
            self.assertEqual(sum(bav[target]), expected, target)
        self.assertEqual(sum(compute_sav(bav)), 337)
        self.assertEqual(sum(bav["Ascendant"]), 49)

    def test_parashara_sanskrit_table_totals_and_house_counts(self):
        all_same_sign = {planet: 0 for planet in PLANETS}
        bav = compute_bav(all_same_sign, 0, "parashara_337")
        for target, expected in EXPECTED_BAV_TOTALS.items():
            self.assertEqual(sum(bav[target]), expected, target)
        for target, expected in EXPECTED_REKHA_COUNTS_BY_HOUSE.items():
            self.assertEqual(bav[target], expected, target)
        self.assertEqual(sum(compute_sav(bav)), 337)

    def test_parashara_jupiter_own_contributor_is_in_first_and_fourth(self):
        self.assertIn(1, REKHA_HOUSES["Jupiter"]["Jupiter"])
        self.assertIn(4, REKHA_HOUSES["Jupiter"]["Jupiter"])
        bav = compute_bav(CHART, ASC, "parashara_337")
        self.assertEqual(sum(bav["Jupiter"]), 56)

    def test_varahamihira_table_preserves_distinct_moon_and_venus_rows(self):
        all_same_sign = {planet: 0 for planet in PLANETS}
        bav = compute_bav(all_same_sign, 0, "varahamihira_337")
        for target, expected in EXPECTED_BAV_TOTALS_VARAHAMIHIRA.items():
            self.assertEqual(sum(bav[target]), expected, target)
        for target, expected in EXPECTED_REKHA_COUNTS_VARAHAMIHIRA.items():
            self.assertEqual(bav[target], expected, target)
        self.assertEqual(sum(compute_sav(bav)), 337)

    def test_parashara_varahamihira_tables_differ_in_four_rows_and_six_cells(self):
        from bphs_ashtakavarga import VARAHAMIHIRA_REKHAPRAD_HOUSES

        changed_rows = set()
        changed_cells = 0
        for target in EXPECTED_REKHA_COUNTS_BY_HOUSE:
            for contributor in REKHA_HOUSES[target]:
                parashara = set(REKHA_HOUSES[target][contributor])
                varahamihira = set(
                    VARAHAMIHIRA_REKHAPRAD_HOUSES[target][contributor]
                )
                if parashara != varahamihira:
                    changed_rows.add((target, contributor))
                    changed_cells += len(parashara.symmetric_difference(varahamihira))
        self.assertEqual(changed_rows, {
            ("Moon", "Moon"),
            ("Moon", "Mars"),
            ("Moon", "Jupiter"),
            ("Venus", "Mars"),
        })
        self.assertEqual(changed_cells, 6)

    def test_santhanam_english_omission_is_diagnostic_not_a_source_variant(self):
        all_same_sign = {planet: 0 for planet in PLANETS}
        bav = compute_bav(
            all_same_sign, 0, "santhanam_english_omission_54_diagnostic"
        )
        for target, expected in EXPECTED_BAV_TOTALS_SAN_THANAM_ENGLISH_OMISSION.items():
            self.assertEqual(sum(bav[target]), expected, target)
        for target, expected in EXPECTED_REKHA_COUNTS_SAN_THANAM_ENGLISH_OMISSION.items():
            self.assertEqual(bav[target], expected, target)
        self.assertEqual(sum(bav["Jupiter"]), 54)
        self.assertEqual(sum(compute_sav(bav)), 335)

    def test_moon_bav_contributors_match_santhanam_chapter_66(self):
        expected = {
            1: {"Mercury", "Moon", "Jupiter"},
            2: {"Jupiter", "Mars"},
            3: {"Mercury", "Sun", "Moon", "Mars", "Saturn", "Venus", "Ascendant"},
            4: {"Jupiter", "Venus", "Mercury"},
            5: {"Mars", "Mercury", "Venus", "Saturn"},
            6: {"Sun", "Moon", "Mars", "Saturn", "Ascendant"},
            7: {"Sun", "Moon", "Jupiter", "Mercury", "Venus"},
            8: {"Sun", "Mercury", "Jupiter"},
            9: {"Venus", "Moon"},
            10: {"Sun", "Mercury", "Jupiter", "Venus", "Moon", "Ascendant", "Mars"},
            11: set(PLANETS) | {"Ascendant"},
            12: set(),
        }
        actual = {
            house: {
                contributor
                for contributor, houses in REKHA_HOUSES["Moon"].items()
                if house in houses
            }
            for house in range(1, 13)
        }
        self.assertEqual(actual, expected)

    def test_sav_excludes_lagna_bav(self):
        bav = compute_bav(CHART, ASC)
        sav = compute_sav(bav)
        expected = tuple(sum(bav[p][sign] for p in PLANETS) for sign in range(12))
        self.assertEqual(sav, expected)
        self.assertEqual(sum(sav), 337)

    def test_unknown_bav_table_variant_is_rejected(self):
        with self.assertRaises(ValueError):
            compute_bav(CHART, ASC, "not-a-source-variant")

    def test_invalid_or_incomplete_chart_inputs_fail_closed(self):
        with self.assertRaises(ValueError):
            compute_bav({"Sun": 0}, ASC)
        bad = dict(CHART)
        bad["Mars"] = 12
        with self.assertRaises(ValueError):
            compute_bav(bad, ASC)
        with self.assertRaises(ValueError):
            compute_bav(CHART, -1)

    def test_invalid_bav_rows_fail_closed(self):
        with self.assertRaises(ValueError):
            compute_sav({"Sun": [0] * 11})
        with self.assertRaises(ValueError):
            compute_sav({"Sun": [0] * 12})


class TrikonaShodhanaTests(unittest.TestCase):
    def test_subtracts_smallest_from_nonzero_unequal_trine(self):
        row = [4, 0, 0, 0, 3, 0, 0, 0, 5, 0, 0, 0]
        out = trikona_shodhana(row)
        self.assertEqual((out[0], out[4], out[8]), (1, 0, 2))

    def test_one_or_two_zero_values_block_reduction(self):
        one_zero = [0, 0, 0, 0, 4, 0, 0, 0, 5, 0, 0, 0]
        two_zero = [0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0]
        self.assertEqual(trikona_shodhana(one_zero), tuple(one_zero))
        self.assertEqual(trikona_shodhana(two_zero), tuple(two_zero))

    def test_equal_nonzero_trine_is_zeroed(self):
        row = [2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0]
        out = trikona_shodhana(row)
        self.assertEqual((out[0], out[4], out[8]), (0, 0, 0))

    def test_varahamihira_trikona_removes_the_only_value_when_two_are_zero(self):
        two_zero = [0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0]
        one_zero = [0, 0, 0, 0, 4, 0, 0, 0, 5, 0, 0, 0]
        self.assertEqual(
            trikona_shodhana(two_zero, "parashara_ch67"),
            tuple(two_zero),
        )
        self.assertEqual(
            trikona_shodhana(two_zero, "varahamihira_ch9"),
            (0,) * 12,
        )
        self.assertEqual(
            trikona_shodhana(one_zero, "varahamihira_ch9"),
            tuple(one_zero),
        )


class EkadhipatyaShodhanaTests(unittest.TestCase):
    def test_source_variant_subtracts_smaller_from_empty_sign(self):
        row = [2] + [0] * 6 + [5] + [0] * 4
        out = ekadhipatya_shodhana(row, {0}, "source_verse_68_3_5")
        self.assertEqual((out[0], out[7]), (2, 3))

    def test_common_software_variant_sets_empty_sign_to_occupied_value(self):
        row = [2] + [0] * 6 + [5] + [0] * 4
        out = ekadhipatya_shodhana(row, {0}, "common_software")
        self.assertEqual((out[0], out[7]), (2, 2))

    def test_occupied_sign_higher_or_equal_zeroes_empty_sign(self):
        higher = [5] + [0] * 6 + [2] + [0] * 4
        equal = [3] + [0] * 6 + [3] + [0] * 4
        self.assertEqual((ekadhipatya_shodhana(higher, {0})[0],
                          ekadhipatya_shodhana(higher, {0})[7]), (5, 0))
        self.assertEqual(ekadhipatya_shodhana(equal, {0})[7], 0)

    def test_both_occupied_and_zero_input_are_not_reduced(self):
        row = [2] + [0] * 6 + [5] + [0] * 4
        both = ekadhipatya_shodhana(row, {0, 7})
        zero = ekadhipatya_shodhana([0] * 12, set())
        self.assertEqual((both[0], both[7]), (2, 5))
        self.assertEqual(zero, (0,) * 12)

    def test_both_unoccupied_unequal_is_preserved_in_source_variant(self):
        row = [2] + [0] * 6 + [5] + [0] * 4
        out = ekadhipatya_shodhana(row, set(), "source_verse_68_3_5")
        self.assertEqual((out[0], out[7]), (2, 5))

    def test_both_unoccupied_unequal_uses_minimum_only_in_common_variant(self):
        row = [2] + [0] * 6 + [5] + [0] * 4
        out = ekadhipatya_shodhana(row, set(), "common_software")
        self.assertEqual((out[0], out[7]), (2, 2))

    def test_both_unoccupied_equal_are_zeroed_by_source_rule(self):
        row = [3] + [0] * 6 + [3] + [0] * 4
        out = ekadhipatya_shodhana(row, set(), "source_verse_68_3_5")
        self.assertEqual((out[0], out[7]), (0, 0))

    def test_varahamihira_ekadhipatya_matches_brihat_jataka_ch9_rules(self):
        both_empty = [2] + [0] * 6 + [5] + [0] * 4
        occupied_lower = [2] + [0] * 6 + [5] + [0] * 4
        occupied_higher = [5] + [0] * 6 + [2] + [0] * 4
        self.assertEqual(
            ekadhipatya_shodhana(
                both_empty, set(), "varahamihira_ch9"
            )[0:8:7],
            (2, 2),
        )
        self.assertEqual(
            ekadhipatya_shodhana(
                occupied_lower, {0}, "varahamihira_ch9"
            )[0:8:7],
            (2, 2),
        )
        self.assertEqual(
            ekadhipatya_shodhana(
                occupied_higher, {0}, "varahamihira_ch9"
            )[0:8:7],
            (5, 0),
        )

    def test_all_dual_lord_pairs_are_processed_separately(self):
        pairs = ((0, 7), (1, 6), (2, 5), (8, 11), (9, 10))
        for first, second in pairs:
            row = [0] * 12
            row[first] = 2
            row[second] = 5
            out = ekadhipatya_shodhana(row, {first}, "source_verse_68_3_5")
            self.assertEqual(out[first], 2)
            self.assertEqual(out[second], 3)

    def test_invalid_occupancy_rejected(self):
        with self.assertRaises(ValueError):
            ekadhipatya_shodhana([0] * 12, {12})

    def test_sodhita_pipeline_processes_all_eight_bavs(self):
        bav = compute_bav(CHART, ASC)
        reduced = compute_sodhita_bav(bav, set(CHART.values()) | {ASC})
        self.assertEqual(set(reduced), set(EXPECTED_BAV_TOTALS))
        self.assertTrue(all(len(row) == 12 for row in reduced.values()))


class PindaAndTransitTargetTests(unittest.TestCase):
    def test_sanskrit_multiplier_tables(self):
        self.assertEqual(RASHI_MULTIPLIERS["sanskrit_verse"],
                         (7, 10, 8, 4, 10, 5, 7, 8, 9, 5, 11, 12))
        self.assertEqual(GRAHA_MULTIPLIERS["sanskrit_verse"]["Mars"], 8)
        self.assertEqual(GRAHA_MULTIPLIERS["santhanam_prose"]["Mars"], 3)

    def test_pinda_sums_rashi_and_all_occupying_planet_measures(self):
        row = [1] * 12
        result = compute_pinda("Sun", row, {p: 0 for p in PLANETS})
        self.assertEqual(result.rashi_pinda, 96)
        self.assertEqual(result.graha_pinda, 45)
        self.assertEqual(result.yoga_pinda, 141)

    def test_multiplier_variants_remain_separate(self):
        row = [1] * 12
        sanskrit = compute_pinda("Sun", row, {p: 0 for p in PLANETS}, "sanskrit_verse")
        prose = compute_pinda("Sun", row, {p: 0 for p in PLANETS}, "santhanam_prose")
        table = compute_pinda("Sun", row, {p: 0 for p in PLANETS}, "santhanam_table")
        self.assertEqual((sanskrit.rashi_pinda, sanskrit.graha_pinda), (96, 45))
        self.assertEqual((prose.rashi_pinda, prose.graha_pinda), (98, 44))
        self.assertEqual((table.rashi_pinda, table.graha_pinda), (97, 45))

    def test_varahamihira_ch9_pinda_multipliers_are_source_named(self):
        row = [1] * 12
        signs = {p: 0 for p in PLANETS}
        parashara = compute_pinda("Sun", row, signs, "sanskrit_verse")
        varahamihira = compute_pinda("Sun", row, signs, "varahamihira_ch9")
        self.assertEqual(varahamihira.rashi_pinda, parashara.rashi_pinda)
        self.assertEqual(varahamihira.graha_pinda, parashara.graha_pinda)
        self.assertEqual(varahamihira.multiplier_variant, "varahamihira_ch9")

    def test_transit_remainders_map_zero_to_last_item(self):
        result = derive_transit_target("Sun", CHART, [0] * 12, 0, "source_unspecified")
        self.assertEqual(result.nakshatra_index, 27)
        self.assertEqual(result.rashi_index, 12)

    def test_each_planet_uses_its_chapter_70_target_house(self):
        expected = {
            "Sun": 9, "Moon": 4, "Mars": 3, "Mercury": 4,
            "Jupiter": 5, "Venus": 7, "Saturn": 8,
        }
        for planet, house in expected.items():
            result = derive_transit_target(planet, CHART, [1] * 12, 10, "source_unspecified")
            self.assertEqual(result.source_house, house, planet)
            self.assertEqual(
                result.target_sign_index,
                (CHART[planet] + house - 1) % 12,
                planet,
            )

    def test_event_house_mapping_and_trines(self):
        result = derive_transit_target("Sun", CHART, [1] * 12, 28, "source_unspecified")
        self.assertEqual(result.input_layer, "source_unspecified")
        self.assertEqual(result.source_house, 9)
        self.assertEqual(result.target_sign_index, 8)
        self.assertEqual(result.product, 28)
        self.assertEqual(result.nakshatra_index, 1)
        self.assertEqual(result.rashi_index, 4)
        self.assertEqual(result.nakshatra_trine, (1, 10, 19))
        self.assertEqual(result.rashi_trine, (4, 8, 12))

    def test_transit_target_requires_a_declared_house_phala_layer(self):
        with self.assertRaises(ValueError):
            derive_transit_target("Sun", CHART, [1] * 12, 28, "guessed_reduced")
        reduced = derive_transit_target(
            "Mercury", CHART, [1] * 12, 28,
            "ashtakavarga_shodhita_unspecified_method",
        )
        self.assertEqual(
            reduced.input_layer, "ashtakavarga_shodhita_unspecified_method"
        )


class AshtakavargaLongevityTests(unittest.TestCase):
    def test_lifespan_uses_seven_planets_by_default(self):
        bav = {target: [1] * 12 for target in EXPECTED_BAV_TOTALS}
        result = ashtakavarga_lifespan(bav, "sanskrit_vedicpupil")
        self.assertEqual(len(result.included_targets), 7)
        self.assertEqual(result.total_years, Decimal(126) / Decimal("365.2425"))
        self.assertEqual(result.half_total_years, Decimal(63) / Decimal("365.2425"))

    def test_lagna_inclusion_is_an_explicit_sensitivity(self):
        bav = {target: [1] * 12 for target in EXPECTED_BAV_TOTALS}
        result = ashtakavarga_lifespan(bav, include_lagna=True)
        self.assertEqual(len(result.included_targets), 8)
        self.assertEqual(result.total_years, Decimal(144) / Decimal("365.2425"))
        self.assertEqual(result.half_total_years, Decimal(72) / Decimal("365.2425"))

    def test_sanskrit_and_translation_line_tables_are_separate(self):
        bav = {target: [0] * 12 for target in EXPECTED_BAV_TOTALS}
        for target in EXPECTED_BAV_TOTALS:
            bav[target][0] = 1
            bav[target][1] = 4
        sanskrit = ashtakavarga_lifespan(bav, "sanskrit_vedicpupil")
        santhanam = ashtakavarga_lifespan(bav, "santhanam_translation")
        self.assertNotEqual(sanskrit.total_years, santhanam.total_years)

    def test_lifespan_input_layer_is_explicit(self):
        bav = {target: [5] * 12 for target in EXPECTED_BAV_TOTALS}
        raw = ashtakavarga_lifespan(bav, input_layer="raw_bav")
        reduced = ashtakavarga_lifespan(bav, input_layer="shodhita_bav")
        self.assertEqual(raw.input_layer, "raw_bav")
        self.assertEqual(reduced.input_layer, "shodhita_bav")
        self.assertEqual(raw.total_years, reduced.total_years)

    def test_lifespan_rejects_missing_or_invalid_rows(self):
        with self.assertRaises(ValueError):
            ashtakavarga_lifespan({"Sun": [1] * 12})
        bav = {target: [9] * 12 for target in EXPECTED_BAV_TOTALS}
        with self.assertRaises(ValueError):
            ashtakavarga_lifespan(bav)


if __name__ == "__main__":
    unittest.main()
