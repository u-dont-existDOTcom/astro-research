from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from ziwei_xudaozang_hour_evidence import (
    KE_COUNT_WITNESSES,
    LIMIT_STAGE_EVIDENCE,
    historical_hour_polarity_evidence,
    limit_stage_evidence,
    ordinal_ke_evidence,
    traditional_hour_landmark_evidence,
)


class XudaozangHourEvidenceTests(unittest.TestCase):
    def test_all_landmark_slots_preserve_diplomatic_branch(self):
        raw = "子丑寅卯辰己午未申酉戌亥"
        expected_landmarks = (
            "半夜", "雞鳴", "平旦", "日出", "食時", "屬中",
            "日中", "日側", "晡時", "日入", "黃昏", "睡",
        )
        for i, branch in enumerate("子丑寅卯辰巳午未申酉戌亥"):
            with self.subTest(branch=branch):
                result = traditional_hour_landmark_evidence(i)
                self.assertEqual(result.candidate_branch, branch)
                self.assertEqual(result.printed_branch_glyph, raw[i])
                self.assertEqual(result.landmark_anchor, expected_landmarks[i])
                self.assertEqual(result.normalized_branch, None if i == 5 else branch)
                self.assertEqual(result.locator.pdf_pages_1_based, (11,))
                self.assertEqual(result.locator.raw_lines, (81, 83, 85, 87))

    def test_day_night_prose_is_complete_and_diagram_conflict_is_retained(self):
        for i, branch in enumerate("子丑寅卯辰巳午未申酉戌亥"):
            with self.subTest(branch=branch):
                result = historical_hour_polarity_evidence(i)
                expected = ("yang", "day") if branch in "卯辰巳午未申" else ("yin", "night")
                self.assertEqual((result.prose_polarity, result.prose_day_night), expected)
                self.assertEqual(result.prose_locator.pdf_pages_1_based, (5,))
                self.assertEqual(result.prose_locator.raw_lines, (1493, 1495))
                self.assertEqual(result.disagreement, branch == "巳")
                if branch == "巳":
                    self.assertEqual(result.selected_diagram_polarity, "yin")
                    self.assertEqual(result.diagram_raw_transcription_polarity, "yang")
                    self.assertEqual(result.diagram_locator.pdf_pages_1_based, (16,))
                    self.assertEqual(result.diagram_locator.raw_lines, (1707,))
                else:
                    self.assertIsNone(result.selected_diagram_polarity)
                    self.assertIsNone(result.diagram_locator)
                    self.assertIsNone(result.diagram_raw_transcription_polarity)

    def test_ordinal_ke_partition_has_two_groups_but_no_clock_conversion(self):
        self.assertEqual(
            [ordinal_ke_evidence(i).witness_group for i in range(1, 9)],
            ["first_four"] * 4 + ["later_through_eight"] * 4,
        )
        self.assertEqual(ordinal_ke_evidence(8).locator.raw_lines, (1491,))
        small, whole_day = KE_COUNT_WITNESSES
        self.assertEqual((small.count, whole_day.count), (8, 100))
        self.assertNotEqual(small.count * 12, whole_day.count)
        self.assertEqual(whole_day.short_anchor, "十二時中分為百刻")
        self.assertEqual(whole_day.locator.pdf_pages_1_based, (12,))
        self.assertEqual(whole_day.locator.raw_lines, (1621,))

    def test_limit_stages_remain_distinct_and_unindexed(self):
        expected = {
            "initial_limit": ("初限", "初限未能成"),
            "middle_limit": ("中限",),
            "late_life": ("晚年",),
            "limit_entry": ("限初交",),
            "at_limit": ("臨限",),
            "near_major_limit_end": ("大限將欲盡",),
            "limit_throughness": ("限若通",),
        }
        self.assertEqual({r.stage for r in LIMIT_STAGE_EVIDENCE}, set(expected))
        for stage, anchors in expected.items():
            rows = limit_stage_evidence(stage)
            self.assertEqual(tuple(row.short_anchor for row in rows), anchors)
            for row in rows:
                self.assertTrue(row.locator.pdf_pages_1_based)
                self.assertTrue(row.locator.raw_lines)
                self.assertTrue(row.source_context)
                self.assertFalse(hasattr(row, "age"))
        self.assertNotEqual(limit_stage_evidence("late_life"), limit_stage_evidence("middle_limit"))
        self.assertNotEqual(limit_stage_evidence("limit_entry"), limit_stage_evidence("initial_limit"))

    def test_invalid_inputs_fail_closed(self):
        for fn in (traditional_hour_landmark_evidence, historical_hour_polarity_evidence):
            for invalid in (-1, 12, True, "卯", 3.0):
                with self.assertRaises(ValueError):
                    fn(invalid)
        for invalid in (0, 9, True, "4", 4.0):
            with self.assertRaises(ValueError):
                ordinal_ke_evidence(invalid)
        for invalid in ("last_year", "first_decade", None, 0):
            with self.assertRaises(ValueError):
                limit_stage_evidence(invalid)


if __name__ == "__main__":
    unittest.main()
