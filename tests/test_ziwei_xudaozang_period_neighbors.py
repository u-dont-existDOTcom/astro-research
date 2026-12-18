import itertools
import unittest

from tools.timing_tests.ziwei_xudaozang_period_neighbors import (
    CONVENTIONAL_BRANCH_ANIMALS, PRINTED_MONTH_ANIMAL_LABELS,
    month_label_evidence, month_label_permutation_diagnostic,
    palace_polarity_evidence, period_neighbor_candidates,
)


class PeriodNeighborEvidenceTest(unittest.TestCase):
    def test_front_back_coordinate_spaces_exhaustively(self):
        for annual, body in itertools.product(range(12), repeat=2):
            out = period_neighbor_candidates(tai_sui_branch=annual, body_branch=body)
            self.assertEqual(out["tai_sui_front_phrase"]["coordinate_candidates"], {
                "front_in_increasing_branch_order": (annual + 1) % 12,
                "front_in_decreasing_branch_order": (annual - 1) % 12,
            })
            self.assertEqual(out["body_back_phrase"]["coordinate_candidates"], {
                "front_in_increasing_branch_order": (body - 1) % 12,
                "front_in_decreasing_branch_order": (body + 1) % 12,
            })
            shen = out["literal_shen_front_phrase"]
            self.assertEqual(shen["coordinate_candidates"], {
                "front_in_increasing_branch_order": 9,
                "front_in_decreasing_branch_order": 7,
            })
            self.assertIsNone(shen["literal_branch_binding_selected"])
            self.assertIsNone(out["common_orientation_selected"])
            self.assertIsNone(out["placement_actor_bindings_selected"])

    def test_unknown_anchors_stay_unknown_independently(self):
        out = period_neighbor_candidates(tai_sui_branch=None, body_branch=0)
        self.assertEqual(set(out["tai_sui_front_phrase"]["coordinate_candidates"].values()), {None})
        self.assertEqual(set(out["body_back_phrase"]["coordinate_candidates"].values()), {1, 11})
        out = period_neighbor_candidates(tai_sui_branch=5, body_branch=None)
        self.assertEqual(set(out["tai_sui_front_phrase"]["coordinate_candidates"].values()), {4, 6})
        self.assertEqual(set(out["body_back_phrase"]["coordinate_candidates"].values()), {None})

    def test_months_retain_original_labels_and_nonpermutation(self):
        expected = tuple("雞蛇馬羊虎兔龍豬犬羊猴鼠")
        self.assertEqual(PRINTED_MONTH_ANIMAL_LABELS, expected)
        for ordinal, label in enumerate(expected, 1):
            out = month_label_evidence(ordinal)
            self.assertEqual(out["printed_label"], label)
            self.assertEqual(out["raw_transcription_label"], "堵" if ordinal == 8 else label)
            coordinate = out["conventional_zodiac_coordinate_candidate"]
            self.assertEqual(CONVENTIONAL_BRANCH_ANIMALS[coordinate], label)
            self.assertIsNone(out["coordinate_rule_selected"])
        self.assertEqual(month_label_evidence(4)["conventional_zodiac_coordinate_candidate"],
                         month_label_evidence(10)["conventional_zodiac_coordinate_candidate"])
        out = month_label_permutation_diagnostic()
        self.assertEqual(out["repeated_label_ordinals"], {"羊": (4, 10)})
        self.assertEqual(out["missing_conventional_zodiac_labels"], ("牛",))
        self.assertEqual(out["distinct_label_count"], 11)
        self.assertIs(out["is_conventional_zodiac_permutation"], False)
        self.assertIsNone(out["repair_selected"])

    def test_all_polarity_states_remain_distinct(self):
        for palace, star, hour in itertools.product(("yin", "yang", None),
                                                   ("yin", "yang", None),
                                                   (*range(12), None)):
            out = palace_polarity_evidence(palace_scope="explicit synthetic scope",
                palace_polarity=palace, star_polarity=star, birth_hour_branch=hour)
            self.assertIs(out["star_palace_de_di_as_polarity_match"],
                None if palace is None or star is None else palace == star)
            prose_hour = None if hour is None else "yang" if 3 <= hour <= 8 else "yin"
            self.assertIs(out["birth_palace_day_night_avoidance_clause"],
                None if palace is None or hour is None else palace != prose_hour)
            self.assertIsNone(out["polarity_as_general_dignity_selected"])
            self.assertIsNone(out["palace_assignment_rule_selected"])
            witness = out["birth_hour_prose_witness"]
            if hour is None:
                self.assertIsNone(witness)
            else:
                self.assertEqual(witness.prose_polarity, prose_hour)
                self.assertEqual(witness.disagreement, hour == 5)

    def test_invalid_inputs_fail_closed(self):
        for invalid in (False, True, -1, 12, 1.0, "申"):
            with self.assertRaises(ValueError):
                period_neighbor_candidates(tai_sui_branch=invalid, body_branch=None)
            with self.assertRaises(ValueError):
                period_neighbor_candidates(tai_sui_branch=None, body_branch=invalid)
            with self.assertRaises(ValueError):
                palace_polarity_evidence(palace_scope="x", palace_polarity=None,
                    star_polarity=None, birth_hour_branch=invalid)
        for invalid in (0, 13, True, 1.0, "8", None):
            with self.assertRaises(ValueError):
                month_label_evidence(invalid)
        for invalid in ("陽", "陰", "unknown", False, 1):
            with self.assertRaises(ValueError):
                palace_polarity_evidence(palace_scope="x", palace_polarity=invalid,
                    star_polarity=None, birth_hour_branch=None)
        with self.assertRaises(ValueError):
            palace_polarity_evidence(palace_scope="", palace_polarity=None,
                star_polarity=None, birth_hour_branch=None)


if __name__ == "__main__":
    unittest.main()
