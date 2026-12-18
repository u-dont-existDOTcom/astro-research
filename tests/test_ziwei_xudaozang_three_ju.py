import itertools
import unittest

from tools.timing_tests.ziwei_xudaozang_three_ju import (
    COMPLETENESS_ACTORS, MiddleJuStar, middle_ju_one_star_candidates,
    period_ju_conditions, three_talents_contact_candidates,
)


class ThreeJuDiagnosticsTest(unittest.TestCase):
    def test_middle_actor_binding_kept_separate(self):
        out = middle_ju_one_star_candidates(
            scope_label="synthetic", complete_roster=True,
            actors={"a": MiddleJuStar(True, False), "b": MiddleJuStar(False, True)},
        )
        self.assertIs(out["independent_actor_candidate"], True)
        self.assertIs(out["same_actor_candidate"], False)
        self.assertIsNone(out["selected_rule"])

    def test_middle_unknown_and_incomplete_roster(self):
        for complete, expected in ((True, False), (False, None)):
            out = middle_ju_one_star_candidates(
                scope_label="synthetic", complete_roster=complete,
                actors={"a": MiddleJuStar(False, False)},
            )
            self.assertIs(out["same_actor_candidate"], expected)
        out = middle_ju_one_star_candidates(
            scope_label="synthetic", complete_roster=False,
            actors={"a": MiddleJuStar(True, True)},
        )
        self.assertIs(out["same_actor_candidate"], True)

    def test_middle_all_single_actor_states(self):
        for a, b in itertools.product((True, False, None), repeat=2):
            out = middle_ju_one_star_candidates(
                scope_label="synthetic", complete_roster=True,
                actors={"a": MiddleJuStar(a, b)},
            )
            expected = False if False in (a, b) else None if None in (a, b) else True
            self.assertIs(out["same_actor_candidate"], expected)
            self.assertIs(out["independent_actor_candidate"], expected)

    def test_completeness_full_truth_table(self):
        for values in itertools.product((True, False, None), repeat=4):
            atoms = dict(zip(COMPLETENESS_ACTORS, values))
            out = three_talents_contact_candidates(
                scope_label="synthetic", illumination=atoms, destructive_illumination=atoms)
            self.assertIs(out["complete_no_illumination_candidate"],
                          False if True in values else None if None in values else True)
            self.assertIs(out["incomplete_any_destructive_candidate"],
                          True if True in values else None if None in values else False)
            self.assertIs(out["incomplete_all_destructive_candidate"],
                          False if False in values else None if None in values else True)

    def test_ordinary_and_destructive_are_different_evidence(self):
        out = three_talents_contact_candidates(scope_label="synthetic",
            illumination={actor: False for actor in COMPLETENESS_ACTORS},
            destructive_illumination={})
        self.assertIs(out["complete_no_illumination_candidate"], True)
        self.assertIsNone(out["incomplete_any_destructive_candidate"])
        self.assertIsNone(out["selected_rule"])

    def test_period_polarity_all_combinations(self):
        for palace, star in itertools.product(("陰", "陽", None), repeat=2):
            out = period_ju_conditions(scope_label="synthetic",
                palace_polarity=palace, encountered_star_polarity=star,
                avoided_year=None, crying_star_encountered=True,
                tian_yin_enters_limit=True, tian_yin_high_strong_place=True,
                tian_yin_miao=True, natal_in_ju=None)
            self.assertIs(out["same_polarity_encounter"],
                          None if None in (palace, star) else palace == star)
            self.assertIsNone(out["avoided_year_crying_star_encounter"])

    def test_period_ju_membership_never_gates_placement(self):
        for entered, strong, miao, member in itertools.product((True, False, None), repeat=4):
            out = period_ju_conditions(scope_label="synthetic",
                palace_polarity=None, encountered_star_polarity=None,
                avoided_year=True, crying_star_encountered=True,
                tian_yin_enters_limit=entered, tian_yin_high_strong_place=strong,
                tian_yin_miao=miao, natal_in_ju=member)
            atoms = (entered, strong, miao)
            expected = False if False in atoms else None if None in atoms else True
            self.assertIs(out["tian_yin_enhanced_place_conjunction"], expected)
            alternate = (expected, None if member is None else not member)
            self.assertIs(out["enhanced_place_conjunction_outside_ju"],
                          False if False in alternate else None if None in alternate else True)
            self.assertIs(out["avoided_year_crying_star_encounter"], True)
            self.assertIsNone(out["selected_rule"])

    def test_fail_closed(self):
        with self.assertRaises(ValueError):
            MiddleJuStar(1, True)
        with self.assertRaises(ValueError):
            middle_ju_one_star_candidates(scope_label="", actors={}, complete_roster=True)
        with self.assertRaises(ValueError):
            three_talents_contact_candidates(
                scope_label="synthetic", illumination={"unknown": False},
                destructive_illumination={})
        with self.assertRaises(ValueError):
            period_ju_conditions(scope_label="synthetic",
                palace_polarity="unknown", encountered_star_polarity=None,
                avoided_year=None, crying_star_encountered=None,
                tian_yin_enters_limit=None, tian_yin_high_strong_place=None,
                tian_yin_miao=None, natal_in_ju=None)


if __name__ == "__main__":
    unittest.main()
