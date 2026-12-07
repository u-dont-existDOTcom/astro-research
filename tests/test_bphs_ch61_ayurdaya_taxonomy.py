"""Integrity tests for the 32-method BPHS Chapter 61 Ayurdaya taxonomy."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_ch61_ayurdaya_taxonomy import (  # noqa: E402
    ASHTAKAVARGA_30_COUNT_DECOMPOSITION,
    FAMILIES,
    IYER_1885_GRAHA_GUNAKARA,
    IYER_1885_RASI_GUNAKARA,
    METHODS,
    PINDAYURDAYA_SCHOOL_SOURCE_REFERENCES,
    RASHMI_VALUES,
    SOURCE_STATED_ASHTAKAVARGA_DAYA_COUNT,
    SOURCE_STATED_TOTAL_TYPES,
    family_count,
    get_method,
    validate_taxonomy,
)


class BPHSChapter61AyurdayaTaxonomyTests(unittest.TestCase):
    def test_seven_family_counts_sum_to_the_source_stated_32(self):
        validate_taxonomy()
        self.assertEqual(
            [(f.family_id, f.count) for f in FAMILIES],
            [
                ("pinda", 12),
                ("dhruva", 4),
                ("rashmi", 4),
                ("amsaka", 4),
                ("ashtakavarga", 4),
                ("vishaya", 2),
                ("nakshatramsaka", 2),
            ],
        )
        self.assertEqual(sum(f.count for f in FAMILIES), 32)
        self.assertEqual(SOURCE_STATED_TOTAL_TYPES, 32)
        self.assertEqual(len(METHODS), 32)

    def test_pinda_twelve_is_three_schools_by_four_reduction_policies(self):
        self.assertEqual(family_count("pinda"), 12)
        pinda = [m for m in METHODS if m.family_id == "pinda"]
        self.assertEqual(len(pinda), 12)
        self.assertEqual(
            {m.variant_name.split(" / ")[0] for m in pinda},
            {"yavanacharya", "jeevasarma", "badarayana"},
        )
        self.assertEqual(
            {m.variant_name.split(" / ")[1] for m in pinda},
            {
                "neechardhaharana",
                "neechabhava",
                "kritaharana",
                "akritaharana",
            },
        )

    def test_pinda_school_cross_references_point_to_brihat_jataka_chapter_vii(self):
        yavanacharya = get_method("pinda_yavanacharya_neechardhaharana")
        jeevasarma = get_method("pinda_jeevasarma_neechardhaharana")
        badarayana = get_method("pinda_badarayana_neechardhaharana")
        self.assertIn("Bṛhat Jātaka VII.1", yavanacharya.source_reference)
        self.assertIn("BPHS Ch.61 vv.3-5", yavanacharya.source_reference)
        self.assertIn("multiple authorities", yavanacharya.notes)
        self.assertIn("Bṛhat Jātaka VII.9", jeevasarma.source_reference)
        self.assertIn("one-seventh-of-maximum-lifespan", jeevasarma.notes)
        self.assertIn("one-seventh of a 100-year maximum", badarayana.notes)
        self.assertNotIn("BPHS Ch.7", yavanacharya.notes)
        self.assertIn("Bṛhat Jātaka VII.1", PINDAYURDAYA_SCHOOL_SOURCE_REFERENCES["yavanacharya"])

    def test_dhruva_and_rashmi_each_have_four_reduction_variants(self):
        self.assertEqual(family_count("dhruva"), 4)
        self.assertEqual(family_count("rashmi"), 4)
        self.assertEqual(
            {m.variant_name for m in METHODS if m.family_id == "dhruva"},
            {
                "neechardhaharana",
                "neechabhava",
                "kritaharana",
                "akritaharana",
            },
        )

    def test_amsa_and_ashtakavarga_each_have_four_procedure_increase_variants(self):
        for family_id in ("amsaka", "ashtakavarga"):
            methods = [m for m in METHODS if m.family_id == family_id]
            self.assertEqual(len(methods), 4)
            self.assertEqual(
                {m.variant_name for m in methods},
                {
                    "standard / kritavriddhi",
                    "standard / akritavriddhi",
                    "prakramanugata / kritavriddhi",
                    "prakramanugata / akritavriddhi",
                },
            )

    def test_vishaya_and_nakshatramsaka_twofold_variants_are_named(self):
        self.assertEqual(family_count("vishaya"), 2)
        self.assertEqual(
            {m.variant_name for m in METHODS if m.family_id == "vishaya"},
            {"Parashara", "Prakriyamala"},
        )
        self.assertEqual(family_count("nakshatramsaka"), 2)
        self.assertEqual(
            {m.variant_name for m in METHODS if m.family_id == "nakshatramsaka"},
            {"Kalachakra", "Nakshatradasha"},
        )

    def test_32_total_and_30_local_ashtakavarga_count_are_different_scopes(self):
        self.assertEqual(SOURCE_STATED_TOTAL_TYPES, 32)
        self.assertEqual(SOURCE_STATED_ASHTAKAVARGA_DAYA_COUNT, 30)
        self.assertEqual(ASHTAKAVARGA_30_COUNT_DECOMPOSITION["status"], "unresolved")
        self.assertIn("Karana repeat", ASHTAKAVARGA_30_COUNT_DECOMPOSITION["notes"])

    def test_rashmi_value_disagreement_is_preserved_between_witnesses(self):
        vedicreader = RASHMI_VALUES["vedicreader_ch61_v7"]
        iyer = RASHMI_VALUES["iyer_1885_brihat_jataka_ix"]
        self.assertEqual(vedicreader["Mars"], 1)
        self.assertEqual(iyer["Mars"], 9)
        self.assertEqual(vedicreader["Saturn"], 25)
        self.assertEqual(vedicreader["Saturn_alternative"], 26)
        self.assertEqual(iyer["Saturn"], 26)

    def test_gunakara_tables_are_explicit_and_source_named(self):
        self.assertEqual(IYER_1885_RASI_GUNAKARA,
                         (7, 10, 8, 4, 10, 5, 7, 8, 9, 5, 11, 12))
        self.assertEqual(IYER_1885_GRAHA_GUNAKARA["Sun"], 5)
        self.assertEqual(IYER_1885_GRAHA_GUNAKARA["Jupiter"], 10)
        self.assertEqual(sum(IYER_1885_RASI_GUNAKARA), 96)
        self.assertEqual(sum(IYER_1885_GRAHA_GUNAKARA.values()), 45)

    def test_ashtakavarga_thirty_count_remains_unresolved_after_karana_repeat(self):
        candidate = ASHTAKAVARGA_30_COUNT_DECOMPOSITION
        self.assertEqual(candidate["candidate_formula"], "7*4+2=30")
        self.assertEqual(candidate["alternative_scope_hypothesis"], "30_per_mark_table_60_total")
        self.assertEqual(candidate["status"], "unresolved")
        self.assertIn("Karana repeat", candidate["notes"])

    def test_vishaya_is_named_only_and_bhava_daya_is_separate_auxiliary_rule(self):
        self.assertEqual(get_method("vishaya_parashara").specification,
                         "named_only_in_ch61")
        self.assertEqual(get_method("vishaya_prakriyamala").specification,
                         "named_only_in_ch61")
        self.assertIn("grammar treatise", get_method("vishaya_prakriyamala").notes)
        self.assertIn("not supplied", get_method("vishaya_parashara").notes)


if __name__ == "__main__":
    unittest.main()
