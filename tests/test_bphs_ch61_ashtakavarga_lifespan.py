"""Integrity tests for the BPHS Chapter 61 Ashtakavarga Daya source model."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_ch61_ashtakavarga_lifespan import (  # noqa: E402
    GUNAKARA,
    KARANA_MARK,
    OUTPUT_MODES,
    PROCEDURE_VARIANTS,
    get_output_mode,
    get_procedure_variant,
    validate_registry,
)


class BPHSChapter61AshtakavargaDayaTests(unittest.TestCase):
    def test_four_procedural_variants_are_distinct_from_four_output_modes(self):
        validate_registry()
        self.assertEqual(len(PROCEDURE_VARIANTS), 4)
        self.assertEqual(
            {v.variant_id for v in PROCEDURE_VARIANTS},
            {
                "standard_kritavriddhi",
                "standard_akritavriddhi",
                "prakramanugata_kritavriddhi",
                "prakramanugata_akritavriddhi",
            },
        )
        self.assertEqual(len(OUTPUT_MODES), 4)
        self.assertEqual(
            {v.mode_id for v in OUTPUT_MODES},
            {
                "bhinna_rekha_div30",
                "samudaya_rekha_div27",
                "bhinna_karana_div30",
                "samudaya_karana_div27",
            },
        )

    def test_bhinna_and_samudaya_divisors_are_distinct(self):
        bhinna = get_output_mode("bhinna_rekha_div30")
        samudaya = get_output_mode("samudaya_rekha_div27")
        self.assertEqual((bhinna.aggregation, bhinna.mark_kind, bhinna.divisor),
                         ("bhinna", "rekha", 30))
        self.assertEqual((samudaya.aggregation, samudaya.mark_kind, samudaya.divisor),
                         ("samudaya", "rekha", 27))

    def test_karana_is_bindu_and_count_complement_is_labeled_as_derived(self):
        bhinna = get_output_mode("bhinna_karana_div30")
        samudaya = get_output_mode("samudaya_karana_div27")
        self.assertEqual((bhinna.mark_kind, bhinna.divisor), ("karana", 30))
        self.assertEqual((samudaya.mark_kind, samudaya.divisor), ("karana", 27))
        self.assertEqual(KARANA_MARK["mark"], "bindu")
        self.assertEqual(KARANA_MARK["paired_sthana_mark"], "rekha")
        self.assertEqual(KARANA_MARK["contributors_per_sign"], 8)
        self.assertEqual(KARANA_MARK["derived_count_formula"],
                         "karana_count = 8 - rekha_count")
        self.assertEqual(KARANA_MARK["formula_status"],
                         "derived_from_eight_mutually_exclusive_marks")
        self.assertEqual(KARANA_MARK["formula_stage"],
                         "raw_marks_before_trikona_shodhana")
        self.assertIn("Ch.66 v.69", KARANA_MARK["source"])
        self.assertIn("vv.70-72", KARANA_MARK["source"])
        self.assertIn("Parashara convention", KARANA_MARK["nomenclature_note"])

    def test_gunakara_factors_are_provenanced_and_sum_to_expected_totals(self):
        self.assertEqual(GUNAKARA["rasi"]["Leo"], 10)
        self.assertEqual(GUNAKARA["rasi"]["Virgo"], 5)
        self.assertEqual(GUNAKARA["graha"]["Jupiter"], 10)
        self.assertEqual(sum(GUNAKARA["rasi"].values()), 96)
        self.assertEqual(sum(GUNAKARA["graha"].values()), 45)
        self.assertIn("Iyer", GUNAKARA["provenance"])

    def test_30_count_is_not_misrepresented_as_the_four_method_variants(self):
        # The 30 count is a separate local Chapter 61 v.15 statement.
        # The full 32-family count is catalogued in a separate taxonomy module.
        self.assertEqual(len(PROCEDURE_VARIANTS), 4)
        self.assertEqual(len(OUTPUT_MODES), 4)
        self.assertEqual(get_output_mode("bhinna_karana_div30").divisor, 30)
        self.assertEqual(get_output_mode("samudaya_karana_div27").divisor, 27)


if __name__ == "__main__":
    unittest.main()
