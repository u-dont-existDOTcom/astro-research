from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))
from ziwei_jielan_brightness import star_brightness_candidates


class ZiWeiJielanBrightnessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads(
            (ROOT / "tools" / "timing_tests" / "ziwei_jielan_competing_systems.json").read_text(encoding="utf-8")
        )

    def test_returns_raw_categories_without_binary_collapse(self):
        row = star_brightness_candidates(self.registry, "天机", "卯")
        self.assertEqual(row["raw_status_candidates"], ["miao"])
        self.assertIsNone(row["binary_miao_decision"])
        self.assertIsNone(row["outcome_score"])

    def test_preserves_source_internal_ziwei_noon_conflict(self):
        row = star_brightness_candidates(self.registry, "紫微", "午")
        self.assertEqual(set(row["raw_status_candidates"]), {"miao", "idle"})
        self.assertTrue(row["conflict"])

    def test_preserves_source_internal_jumen_chou_conflict(self):
        row = star_brightness_candidates(self.registry, "巨门", "丑")
        self.assertEqual(set(row["raw_status_candidates"]), {"de_di", "fallen"})
        self.assertTrue(row["conflict"])

    def test_unknown_star_or_branch_is_not_silently_defaulted(self):
        with self.assertRaises(KeyError):
            star_brightness_candidates(self.registry, "不存在", "子")
        with self.assertRaises(ValueError):
            star_brightness_candidates(self.registry, "紫微", "甲")


if __name__ == "__main__":
    unittest.main()
