import unittest
from tools.timing_tests.ziwei_xudaozang_hour_tables import (
    A_ROWS, B_ROWS, BRANCHES, NINE_YANG, NINE_YIN,
    YANG_ELEMENTS, DIAGRAM_A_MAO_YAO_ELEMENT,
    hour_rotation_candidate, hour_row_diagnostic,
)


class XudaozangHourTableTests(unittest.TestCase):
    def test_two_complete_row_inventories_and_phase_anchors(self):
        for label, rows, start in (("A", A_ROWS, "卯"), ("B", B_ROWS, "酉")):
            self.assertEqual(len(rows), 12)
            self.assertEqual({row.hour for row in rows}, set(BRANCHES))
            self.assertEqual(hour_rotation_candidate(BRANCHES.index(start), diagram=label),
                             NINE_YANG + NINE_YIN)
            for hour in range(12):
                diag = hour_row_diagnostic(hour, diagram=label)
                self.assertEqual(diag["row"].hour, BRANCHES[hour])
                self.assertIsNone(diag["selected_rule"])
                self.assertEqual(set(diag["rotation_candidate"]), set(NINE_YANG + NINE_YIN))
                self.assertEqual(len(diag["rotation_candidate"]), 18)
        self.assertNotEqual(hour_rotation_candidate(0, diagram="A"),
                            hour_rotation_candidate(0, diagram="B"))

    def test_rotation_candidate_repeats_after_nine_source_rows(self):
        for label, rows in (("A", A_ROWS), ("B", B_ROWS)):
            for first, tenth in zip(rows[:3], rows[9:]):
                self.assertEqual(hour_rotation_candidate(BRANCHES.index(first.hour), diagram=label),
                                 hour_rotation_candidate(BRANCHES.index(tenth.hour), diagram=label))

    def test_explicit_physical_columns_and_printed_mismatches(self):
        row = hour_row_diagnostic(9, diagram="B")["row"]
        self.assertEqual(tuple(map(len, row.scan_columns)), (8, 8, 2))
        row = hour_row_diagnostic(4, diagram="A")["row"]
        self.assertEqual(tuple(map(len, row.scan_columns)), (7, 7, 4))
        hai = hour_row_diagnostic(11, diagram="B")
        self.assertEqual(hai["verified_position_mismatches"], ((7, "紅", "姚"),))
        shen = hour_row_diagnostic(8, diagram="B")
        self.assertEqual(shen["verified_position_mismatches"], ((16, "刑", "哭"),))
        self.assertTrue(shen["scan_and_transcription_equal"])
        mao = hour_row_diagnostic(3, diagram="B")
        self.assertTrue(mao["full_candidate_match"])
        self.assertFalse(mao["scan_and_transcription_equal"])

    def test_short_and_uncertain_rows_do_not_impute(self):
        chou = hour_row_diagnostic(1, diagram="B")
        self.assertEqual(len(chou["row"].scan_flat), 15)
        self.assertFalse(chou["equal_length"])
        self.assertFalse(chou["full_candidate_match"])
        self.assertIsNone(chou["verified_position_mismatches"])
        mao = hour_row_diagnostic(3, diagram="A")
        self.assertIn(15, mao["unresolved_scan_positions"])
        self.assertFalse(mao["full_candidate_match"])
        self.assertEqual(mao["rotation_candidate"][14], "貫")

    def test_source_polarity_and_element_conflicts_preserved(self):
        self.assertEqual(YANG_ELEMENTS[NINE_YANG.index("姚")], "木")
        self.assertEqual(DIAGRAM_A_MAO_YAO_ELEMENT, "水")
        conflicts = [(d, BRANCHES[h]) for d in ("A", "B") for h in range(12)
                     if hour_row_diagnostic(h, diagram=d)["printed_vs_prose_polarity_conflict"]]
        self.assertEqual(conflicts, [("B", "巳")])

    def test_strict_validation(self):
        for hour in (False, -1, 12, "子", 1.0):
            with self.assertRaises(ValueError):
                hour_rotation_candidate(hour, diagram="A")
        with self.assertRaises(ValueError):
            hour_row_diagnostic(0, diagram="unknown")


if __name__ == "__main__":
    unittest.main()
