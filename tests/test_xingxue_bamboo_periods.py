import unittest

from tools.timing_tests.xingxue_bamboo_periods import (
    ACTOR_NUMBERS, BRANCHES, EARLIER_ROSTER_WITNESSES, EARLIER_SATURN_ANCHORS,
    PRINTED_PAUSE_AGES, period_coordinate, worked_example,
)


class TestXingxueBambooPeriods(unittest.TestCase):
    def test_printed_sun_anchors_and_remainder(self):
        expected = {2: "午", 12: "辰", **dict(zip(range(22, 30), "寅卯辰巳午未申酉"))}
        for age, branch in expected.items():
            self.assertEqual(worked_example(age)["branch"], branch)
        self.assertEqual(worked_example(11)["branch"], "午")
        self.assertEqual(worked_example(21)["branch"], "辰")

    def test_printed_jupiter_anchors_and_blocks(self):
        for age, branch in [(33, "亥"), (42, "亥"), (43, "申"), (52, "申"), (53, "巳"), (62, "巳")]:
            row = worked_example(age)
            self.assertEqual(row["branch"], branch)
            self.assertEqual(row["phase"], "reverse_decade_block")

    def test_printed_saturn_example_and_remainder(self):
        expected = {65: "丑", 75: "申", **dict(zip(range(85, 91), "卯辰巳午未申"))}
        for age, branch in expected.items():
            self.assertEqual(worked_example(age)["branch"], branch)

    def test_printed_gap_not_extended_and_one_cycle_only(self):
        self.assertEqual(PRINTED_PAUSE_AGES, frozenset({30, 31, 32, 63, 64}))
        for age in PRINTED_PAUSE_AGES:
            row = worked_example(age)
            self.assertIsNone(row["branch"])
            self.assertEqual(row["phase"], "printed_pause")
        for age in (1, 91, 1000):
            self.assertEqual(worked_example(age)["phase"], "outside_worked_example")
            self.assertIsNone(worked_example(age)["actor"])

    def test_printed_numeric_table_and_rotational_invariants(self):
        self.assertEqual(dict(ACTOR_NUMBERS), {
            "Sun": (2, 2, 28), "Mars": (2, 2, 28),
            "Moon": (1, 1, 24), "Mercury": (1, 1, 24),
            "Jupiter": (3, 3, 30), "Venus": (4, 4, 26), "Saturn": (5, 5, 26),
        })
        for actor, (_, step, duration) in ACTOR_NUMBERS.items():
            for i, start_branch in enumerate(BRANCHES):
                def branch(age):
                    return period_coordinate(actor=actor, start_age=40, start_branch=start_branch, age=age)["branch"]
                self.assertEqual(branch(40), start_branch)
                self.assertEqual(branch(50), BRANCHES[(i - step) % 12])
                self.assertEqual(branch(60), BRANCHES[(i - 2 * step) % 12])
                self.assertEqual(branch(61), BRANCHES[(i - 2 * step + (actor != "Jupiter")) % 12])
                self.assertIsNone(branch(39))
                self.assertIsNone(branch(40 + duration))

    def test_unworked_actor_analogy_is_visible_and_no_outcome(self):
        for actor in ACTOR_NUMBERS:
            row = period_coordinate(actor=actor, start_age=8, start_branch="酉", age=30)
            expected = "worked_actor" if actor in ("Sun", "Jupiter", "Saturn") else "printed_table_plus_analogy"
            self.assertEqual(row["mechanics_evidence"], expected)
            self.assertIsNone(row["ziwei_equivalence"])
            self.assertIsNone(row["outcome"])

    def test_earlier_internal_variants_do_not_get_overwritten(self):
        self.assertEqual(EARLIER_ROSTER_WITNESSES["opening_table_pp50_51"]["寅午戌"][0],
                         ("Sun", "Mercury", "Saturn"))
        self.assertEqual(EARLIER_ROSTER_WITNESSES["verse_p53"]["寅午戌"][0],
                         ("Sun", "Jupiter", "Saturn"))
        for age, printed in EARLIER_SATURN_ANCHORS.items():
            row = period_coordinate(actor="Saturn", start_age=5, start_branch="巳", age=age)
            if age == 5:
                self.assertEqual(row["branch"], printed)
            else:
                self.assertNotEqual(row["branch"], printed)

    def test_validation(self):
        for patch in ({
            "age": True}, {"age": 0}, {"age": 1.5}, {"start_age": -1},
            {"actor": "Zi Wei"}, {"actor": []}, {"start_branch": 0}, {"start_branch": "子丑"}):
            args = dict(actor="Sun", start_age=2, start_branch="午", age=2)
            args.update(patch)
            with self.assertRaises(ValueError):
                period_coordinate(**args)
        with self.assertRaises(ValueError):
            worked_example(False)


if __name__ == "__main__":
    unittest.main()
