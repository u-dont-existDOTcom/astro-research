import unittest
from itertools import product

from tools.timing_tests.ziwei_classical_cycles import PALACE_NAMES, minor_start_and_direction, decade_start_and_direction
from tools.timing_tests.ziwei_quanshu_emperor_context import (
    ruler_actor_diagnostics, functional_strength, gold_lock_ordinal_candidate,
)


class EmperorContextTests(unittest.TestCase):
    def test_life_and_body_actor_lists_use_different_anchors(self):
        for life, year in product(range(12), repeat=2):
            result = ruler_actor_diagnostics(life_branch=life, birth_year_branch=year)
            expected_life = {0: "Tan Lang", 6: "Po Jun",
                             1: "Ju Men", 11: "Ju Men",
                             2: "Lu Cun", 10: "Lu Cun",
                             3: "Wen Qu", 9: "Wen Qu",
                             4: "Lian Zhen", 8: "Lian Zhen",
                             5: "Wu Qu", 7: "Wu Qu"}
            expected_body = {
                0: ("Huo Xing", "Ling Xing"), 1: ("Tian Xiang",),
                2: ("Tian Liang",), 3: ("Tian Tong",),
                4: ("Wen Chang",), 5: ("Tian Ji",),
            }
            self.assertEqual(result["life_ruler_actor"], expected_life[life])
            self.assertEqual(result["body_ruler_actors"], expected_body[year % 6])
            self.assertIsNone(result["emperor_reverse_numbers"])
            self.assertIsNone(result["moving_ruler_rule"])

    def test_marginal_minor_direction_confirms_existing_kernel_not_major(self):
        group_by_branch = ((0, 4, 8), (1, 5, 9), (2, 6, 10), (3, 7, 11))
        for group, target in zip(group_by_branch, (10, 7, 4, 1)):
            for year in group:
                self.assertEqual(minor_start_and_direction(year, "male"), (target, 1))
                self.assertEqual(minor_start_and_direction(year, "female"), (target, -1))
        self.assertEqual(decade_start_and_direction("male", "yin"), (1, -1))
        self.assertEqual(decade_start_and_direction("female", "yin"), (11, 1))

    def test_male_strength_not_exhaustive_female_strength_exhaustive(self):
        male = {p: functional_strength(gender="male", palace=p) for p in PALACE_NAMES}
        female = {p: functional_strength(gender="female", palace=p) for p in PALACE_NAMES}
        self.assertEqual({p for p, v in male.items() if v == "strong"},
                         {"Wealth", "Career", "Fortune", "Travel", "Property"})
        self.assertEqual({p for p, v in male.items() if v == "weak"},
                         {"Children", "Servants", "Siblings", "Parents"})
        self.assertEqual({p for p, v in male.items() if v is None}, {"Life", "Spouse", "Health"})
        self.assertEqual({p for p, v in female.items() if v == "strong"},
                         {"Spouse", "Children", "Wealth", "Property", "Fortune"})
        self.assertEqual(sum(v == "weak" for v in female.values()), 7)

    def test_gold_lock_all_ordinal_inputs_against_stepwise_reference(self):
        def walk(anchor, n, delta):
            for _ in range(n):
                anchor = (anchor + delta) % 12
            return anchor

        for year, month, day, hour in product(range(12), range(1, 13), range(1, 31), range(12)):
            result = gold_lock_ordinal_candidate(year_branch=year, month_ordinal=month,
                                                  day_ordinal=day, hour_branch=hour)
            a = walk(10, year, 1)
            b = walk(a, month - 1, -1)
            c = walk(b, day - 1, 1)
            d = walk(c, hour, -1)
            self.assertEqual(tuple(result[k] for k in ("year_anchor", "month_anchor",
                                                       "day_anchor", "hour_anchor")), (a, b, c, d))
            expected = "ox_goat" if d in (1, 7) else "dragon_dog" if d in (4, 10) else None
            self.assertEqual(result["source_terminal_group"], expected)
            self.assertIsNone(result["event_outcome"])
            self.assertFalse(result["is_bamboo_algorithm"])

    def test_source_zero_motion_and_explicit_calendar_limit(self):
        result = gold_lock_ordinal_candidate(year_branch=0, month_ordinal=1,
                                              day_ordinal=1, hour_branch=0)
        self.assertEqual((result["year_anchor"], result["month_anchor"],
                          result["day_anchor"], result["hour_anchor"]), (10,) * 4)
        self.assertIsNone(result["calendar_policy"])
        self.assertIsNone(result["score"])

    def test_invalid_labels_rejected(self):
        args = dict(year_branch=0, month_ordinal=1, day_ordinal=1, hour_branch=0)
        for key, val in (("year_branch", -1), ("year_branch", True),
                         ("month_ordinal", 0), ("month_ordinal", 13),
                         ("day_ordinal", 31), ("day_ordinal", 0),
                         ("hour_branch", 12), ("hour_branch", 1.0)):
            with self.assertRaises(ValueError):
                gold_lock_ordinal_candidate(**{**args, key: val})
        with self.assertRaises(ValueError):
            ruler_actor_diagnostics(life_branch=12, birth_year_branch=0)
        with self.assertRaises(ValueError):
            ruler_actor_diagnostics(life_branch=0, birth_year_branch=False)
        with self.assertRaises(ValueError):
            functional_strength(gender="male", palace="Body")
        with self.assertRaises(ValueError):
            functional_strength(gender="unspecified", palace="Life")


if __name__ == "__main__":
    unittest.main()
