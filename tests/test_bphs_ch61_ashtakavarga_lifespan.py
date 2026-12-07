"""Integrity tests for the separate BPHS Chapter 61 Ashtakavarga Daya taxonomy."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from bphs_ch61_ashtakavarga_lifespan import (  # noqa: E402
    SOURCE_STATED_DAYA_TYPES,
    SOURCE_STATED_TOTAL_LIFESPAN_TYPES,
    VARIANTS,
    get_variant,
    validate_registry,
)


class BPHSChapter61AshtakavargaDayaTests(unittest.TestCase):
    def test_fourfold_taxonomy_is_explicit(self):
        validate_registry()
        self.assertEqual(len(VARIANTS), 4)
        self.assertEqual(SOURCE_STATED_TOTAL_LIFESPAN_TYPES, 32)
        self.assertEqual(SOURCE_STATED_DAYA_TYPES, 30)
        self.assertNotEqual(SOURCE_STATED_TOTAL_LIFESPAN_TYPES,
                            SOURCE_STATED_DAYA_TYPES)
        self.assertEqual(
            {v.rule_id for v in VARIANTS},
            {
                "bhinna_rekha_div30",
                "samudaya_rekha_div27",
                "bhinna_karana_div30",
                "samudaya_karana_div27",
            },
        )

    def test_bhinna_and_samudaya_rekha_divisors_are_distinct(self):
        bhinna = get_variant("bhinna_rekha_div30")
        samudaya = get_variant("samudaya_rekha_div27")
        self.assertEqual((bhinna.aggregation, bhinna.value_kind, bhinna.divisor),
                         ("bhinna", "rekha", 30))
        self.assertEqual((samudaya.aggregation, samudaya.value_kind, samudaya.divisor),
                         ("samudaya", "rekha", 27))
        self.assertIn("Trikona and Ekadhipatya", bhinna.preprocessing)

    def test_karana_arms_remain_partial_until_value_construction_is_known(self):
        bhinna = get_variant("bhinna_karana_div30")
        samudaya = get_variant("samudaya_karana_div27")
        self.assertEqual((bhinna.value_kind, bhinna.divisor), ("karana", 30))
        self.assertEqual((samudaya.value_kind, samudaya.divisor), ("karana", 27))
        self.assertEqual(bhinna.status, "partial")
        self.assertEqual(samudaya.status, "partial")
        self.assertIn("not defined", bhinna.notes)
        self.assertIn("does not define", samudaya.notes)

    def test_source_count_discrepancy_is_not_resolved_by_registry(self):
        # The source witness says 32 total lifespan types in v.3 but 30
        # in the v.15 Daya discussion; this registry does not infer the missing two.
        self.assertEqual(get_variant("bhinna_rekha_div30").chapter, "61")
        self.assertIn("15", get_variant("bhinna_karana_div30").verses)


if __name__ == "__main__":
    unittest.main()
