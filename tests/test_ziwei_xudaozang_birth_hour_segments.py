"""Exhaustive coordinate and source-identity checks; no personal event input."""
import unittest
import json
from pathlib import Path
from collections import Counter

from tools.timing_tests.ziwei_xudaozang_birth_hour_segments import (
    birth_hour_segment_evidence,
)


class BirthHourSegmentEvidenceTests(unittest.TestCase):
    def test_all_36_slots_37_occurrences(self):
        all_rows = []
        for b in range(12):
            for p in ("upper", "middle", "lower"):
                rows = birth_hour_segment_evidence(b, p)
                self.assertEqual(len(rows), 2 if (b,p) == (11,"upper") else 1)
                for r in rows:
                    self.assertEqual((r.branch, r.segment_position), (b,p))
                    self.assertIn(r.opening_anchor_page,r.scan_pages)
                    self.assertEqual(r.scan_source_id,"nlc_xudaozang_vol167")
                    self.assertTrue(93 <= r.raw_line <= 185)
                all_rows.extend(rows)
        self.assertEqual(len({r.record_id for r in all_rows}),37)
        self.assertEqual(Counter(r.opening_marker for r in all_rows), {
            "mother_first_text":13, "father_first_text":11,
            "no_conflict_text":11, "not_stated_in_opening":2,
        })

    def test_source_readings_and_duplicate_are_preserved(self):
        self.assertEqual(birth_hour_segment_evidence(0,"upper")[0].literal_opening_anchor,"先刻母")
        self.assertEqual(birth_hour_segment_evidence(2,"lower")[0].literal_opening_anchor,"先剋母")
        duplicate = birth_hour_segment_evidence(11,"upper")
        self.assertEqual([r.raw_line for r in duplicate],[179,183])
        self.assertEqual([r.occurrence for r in duplicate],[1,2])
        self.assertNotEqual(duplicate[0].heading_context,duplicate[1].heading_context)

    def test_missing_marker_is_distinct_from_literal_no_conflict(self):
        self.assertEqual(birth_hour_segment_evidence(5,"upper")[0].opening_marker,"not_stated_in_opening")
        self.assertEqual(birth_hour_segment_evidence(5,"lower")[0].opening_marker,"not_stated_in_opening")
        self.assertEqual(birth_hour_segment_evidence(5,"middle")[0].opening_marker,"mother_first_text")
        self.assertEqual(birth_hour_segment_evidence(0,"middle")[0].opening_marker,"no_conflict_text")

    def test_all_non_snake_branches_have_three_different_marker_classes_by_slot(self):
        for b in range(12):
            if b == 5:
                continue
            classes = {birth_hour_segment_evidence(b,p)[0].opening_marker for p in ("upper","middle","lower")}
            self.assertEqual(classes,{"mother_first_text","father_first_text","no_conflict_text"})

    def test_selected_editorial_corrections_and_current_locator(self):
        registry = Path(__file__).resolve().parents[1] / "tools/timing_tests/ziwei_xudaozang_18_flying_stars.json"
        data = json.loads(registry.read_text(encoding="utf-8"))
        rows = {r["slot_id"]:r for r in data["birth_hour_segment_outcomes"]}
        self.assertIn("93–185",data["timing_systems"]["birth_hour_segments"]["source_locator"])
        self.assertNotIn("parental loss order",data["timing_systems"]["birth_hour_segments"]["event_domains"])
        wu = rows["午-upper"]
        self.assertIn("discord rather than harmony",wu["editorial_paraphrase"])
        self.assertNotIn("safety in danger",wu["editorial_paraphrase"])
        self.assertEqual(wu["selected_editorial_review"]["pdf_pages_1_based"],[17,18])
        for slot in ("丑-middle","卯-middle","辰-middle","辰-lower","午-lower"):
            self.assertIn("children",rows[slot]["event_domains"])
        self.assertIn("parents",rows["午-lower"]["event_domains"])
        self.assertIn("marriage",rows["辰-lower"]["event_domains"])

    def test_no_default_or_clock_inference(self):
        for bad in (True, -1, 12, 1.0, "子", None):
            with self.assertRaises(ValueError):
                birth_hour_segment_evidence(bad,"upper")
        for bad in (None, 1, "first", "00:40", "四刻", "Upper"):
            with self.assertRaises(ValueError):
                birth_hour_segment_evidence(0,bad)


if __name__ == "__main__":
    unittest.main()
