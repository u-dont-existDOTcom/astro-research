import unittest
from fractions import Fraction
from tools.timing_tests.lilly_direction_concurrence import (
    Direction, direction_span, direction_in_force, concurrence_atoms,
    adverse_target_atoms, cusp_atoms, civil_year_label_candidates, date_span_candidates,
)


class LillyDirectionConcurrenceTests(unittest.TestCase):
    def setUp(self):
        self.d = Direction("asc", "venus", "trine", 10)

    def atoms(self, **changes):
        inputs = dict(direction=self.d, active=True, polarity="favorable",
                      significator_favorable=True, promittor_favorable=True,
                      significator_adverse=False, promittor_adverse=False,
                      profections_contradict=False, transits_contradict=False,
                      annual_profections_agree=True, weak_direction=False,
                      revolution_confirms=True, earlier_disagreement=False,
                      earlier_direction=self.d)
        return concurrence_atoms(**(inputs | changes))

    def test_same_significator_different_promittor_span(self):
        schedule = [Direction("mc", "mars", "square", 11),
                    Direction("asc", "venus", "square", 12),
                    Direction("asc", "mars", "square", 14)]
        self.assertEqual(direction_span(self.d, schedule)["next_other_promittor"], 14)
        self.assertTrue(direction_in_force(self.d, schedule, at=Fraction(27, 2), observed_through=14))
        self.assertFalse(direction_in_force(self.d, schedule, at=14, observed_through=14))
        self.assertFalse(direction_in_force(self.d, schedule, at=9))
        self.assertIsNone(direction_in_force(self.d, schedule, at=11))

    def test_missing_horizon_not_infinite_and_simultaneous_unknown(self):
        self.assertTrue(direction_in_force(self.d, [], at=10))
        self.assertIsNone(direction_in_force(self.d, [], at=100))
        self.assertTrue(direction_in_force(self.d, [], at=11, observed_through=11))
        self.assertIsNone(direction_in_force(self.d, [Direction("asc", "mars", "square", 10)], at=10))
        with self.assertRaises(ValueError):
            direction_span(self.d, [Direction("asc", "mars", "square", 14)], observed_through=11)

    def test_both_actors_required(self):
        self.assertTrue(self.atoms()["both_directed_actor_profections_favorable"])
        self.assertFalse(self.atoms(promittor_favorable=False)["both_directed_actor_profections_favorable"])
        self.assertIsNone(self.atoms(promittor_favorable=None)["both_directed_actor_profections_favorable"])
        self.assertTrue(self.atoms(polarity="adverse", significator_adverse=True,
                                   promittor_adverse=True)["both_directed_actor_profections_adverse"])
        self.assertFalse(self.atoms(active=False)["both_directed_actor_profections_favorable"])

    def test_disagreement_distinct_from_weakness(self):
        a = self.atoms(profections_contradict=True, transits_contradict=False,
                       annual_profections_agree=False, weak_direction=True, revolution_confirms=None)
        self.assertFalse(a["profection_and_transit_contradiction"])
        self.assertTrue(a["profection_or_transit_contradiction_candidate"])
        self.assertTrue(a["annual_disagreement_weaker_obscure_or_deferred"])
        self.assertIsNone(a["weak_direction_without_return_confirmation"])
        self.assertTrue(self.atoms(weak_direction=True, revolution_confirms=False)
                        ["weak_direction_without_return_confirmation"])
        self.assertIsNone(a["score"])

    def test_later_confirmation_requires_same_direction(self):
        self.assertTrue(self.atoms(earlier_disagreement=True)["later_concurrence_same_direction_candidate"])
        self.assertFalse(self.atoms(earlier_disagreement=True,
                                    earlier_direction=Direction("asc", "venus", "trine", 9))
                         ["later_concurrence_same_direction_candidate"])
        self.assertFalse(self.atoms(earlier_disagreement=True, active=False)
                         ["later_concurrence_same_direction_candidate"])
        self.assertFalse(self.atoms(earlier_disagreement=True, promittor_favorable=False)
                         ["later_concurrence_same_direction_candidate"])

    def test_house_and_ray_scopes(self):
        for h in range(1, 13):
            self.assertEqual(adverse_target_atoms(natal_cusp_sign_house=h, pernicious_place=False, malefic_sign=False)
                             ["any_named_adverse_target_candidate"], h in (4, 6, 8, 12))
        a = cusp_atoms(profected_cusp_number=1, profected_cusp=3601, natal_asc=0, natal_mc=9001,
                       natal_asc_fortified=True, natal_asc_fortunate=None,
                       natal_mc_fortified=False, natal_mc_fortunate=True)
        self.assertFalse(a[("asc", "exact")]["favorable_ray"])
        self.assertTrue(a[("asc", "sign")]["favorable_ray"])
        self.assertIsNone(a[("asc", "sign")]["favorable_ray_with_natal_qualifiers"])
        self.assertTrue(a[("mc", "exact")]["adverse_ray"])
        b = cusp_atoms(profected_cusp_number=10, profected_cusp=3600, natal_asc=0, natal_mc=0,
                       natal_asc_fortified=True, natal_asc_fortunate=True,
                       natal_mc_fortified=False, natal_mc_fortunate=True)
        self.assertTrue(b[("asc", "exact")]["favorable_ray_with_natal_qualifiers"])
        self.assertFalse(b[("mc", "exact")]["favorable_ray_with_natal_qualifiers"])

    def test_old_english_year_labels_not_calendar_conversion(self):
        for month, day, year, start, end in (
            (3, 13, 1644, (1644, 9, 1), (1645, 9, 1)),
            (1, 19, 1645, (1645, 9, 1), (1646, 9, 1)),
            (1, 21, 1645, (1645, 9, 1), (1646, 9, 1))):
            self.assertEqual(date_span_candidates(year, month, day, calendar="julian",
                                                   start=start, end=end),
                             {"january_1": False, "march_25": True})
        self.assertEqual(civil_year_label_candidates(1644, 3, 25, calendar="julian"),
                         {"january_1": (1644, 3, 25), "march_25": (1644, 3, 25)})
        self.assertEqual(civil_year_label_candidates(1699, 2, 29, calendar="julian"),
                         {"january_1": None, "march_25": (1700, 2, 29)})
        self.assertEqual(civil_year_label_candidates(1699, 2, 29, calendar="gregorian"),
                         {"january_1": None, "march_25": None})

    def test_validation(self):
        with self.assertRaises(ValueError):
            self.atoms(significator_favorable=1)
        with self.assertRaises(ValueError):
            Direction("", "venus", "trine", 10)
        with self.assertRaises(ValueError):
            civil_year_label_candidates(1644, 1, 1, calendar="implicit")


if __name__ == "__main__":
    unittest.main()
