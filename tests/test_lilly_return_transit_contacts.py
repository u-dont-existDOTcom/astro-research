import unittest
from tools.timing_tests import lilly_return_transit_contacts as l


class LillyReturnTransitContactsTests(unittest.TestCase):
    def test_complete_directional_matrix_with_sun_gap(self):
        self.assertEqual(len(l.RETURN_CLAUSES), 42)
        self.assertEqual(set(l.RETURN_CLAUSES),
                         {(a, t) for a in l.RETURN_ACTORS for t in l.PLANETS})
        self.assertNotIn(("sun", "sun"), l.RETURN_CLAUSES)
        self.assertNotEqual(l.RETURN_CLAUSES["saturn", "jupiter"].domains,
                            l.RETURN_CLAUSES["jupiter", "saturn"].domains)
        self.assertEqual(l.RETURN_CLAUSES["jupiter", "moon"].page, 739)
        self.assertEqual(l.RETURN_CLAUSES["venus", "mercury"].page, 740)
        self.assertEqual(l.RETURN_CLAUSES["moon", "moon"].page, 741)
        self.assertEqual({p: sum(c.page == p for c in l.RETURN_CLAUSES.values())
                          for p in (738, 739, 740, 741)}, {738: 13, 739: 13, 740: 15, 741: 1})

    def test_wrap_sign_and_explicit_orb_separate(self):
        g = l.return_geometry(0, 21599, orb_arcminutes=1)
        self.assertEqual(g, dict(distance=1, exact=False, same_sign=False, explicit_orb=True))
        g = l.return_geometry(0, 1799)
        self.assertTrue(g["same_sign"])
        self.assertFalse(g["exact"])
        self.assertIsNone(g["explicit_orb"])
        self.assertIsNone(l.return_geometry(None, 0)["same_sign"])

    def test_solar_return_anchor_is_geometry_not_sun_clause(self):
        a = l.annual_contact_atoms({"sun": 900, "saturn": 123},
                                   {"sun": 900, "jupiter": 123})
        self.assertTrue(a["sun_anchor"]["exact"])
        self.assertTrue(a["rows"]["jupiter", "saturn"]["geometry"]["exact"])
        self.assertIsNone(a["rows"]["saturn", "jupiter"]["geometry"]["exact"])
        self.assertFalse(any(a == "sun" for a, t in a["rows"]))
        self.assertIsNone(a["score"])
        self.assertIsNone(a["event_outcome"])

    def test_saturn_scope_and_independent_natal_promise(self):
        a = l.annual_contact_atoms({"saturn": 20}, {"saturn": 20, "jupiter": 20},
            condition_facts={"return_saturn_well_affected": False,
                "return_saturn_at_mc": True, "natal_saturn_promised_good": True,
                "natal_saturn_promised_ill": True})
        s = a["rows"]["saturn", "saturn"]["qualified"]["exact"]
        self.assertTrue(s["return_saturn_at_mc"])
        self.assertFalse(s["well_affected_and_at_mc"])
        j = a["rows"]["jupiter", "saturn"]["qualified"]["exact"]
        self.assertTrue(j["natal_saturn_promised_good"])
        self.assertTrue(j["natal_saturn_promised_ill"])

    def test_condition_scope_marriage_and_venus(self):
        a = l.annual_contact_atoms({"moon": 500, "mercury": 500, "sun": 500},
                                   {"jupiter": 500, "venus": 500},
                                   condition_facts={"married": False})
        j = a["rows"]["jupiter", "moon"]
        self.assertTrue(j["geometry"]["exact"])
        self.assertFalse(j["qualified"]["exact"]["married"])
        self.assertIn("patrimony", j["source"].domains)
        self.assertIsNone(a["rows"]["venus", "mercury"]["qualified"]["exact"]
                          ["return_venus_well_affected"])
        self.assertIn("sun_dignified_scope_unspecified",
                      a["rows"]["venus", "sun"]["source"].conditions)

    def test_domain_validation(self):
        for vals in (-1, 21600, True, 1.5):
            with self.assertRaises(ValueError):
                l.return_geometry(vals, 0)
        with self.assertRaises(ValueError):
            l.return_geometry(0, 0, orb_arcminutes=-1)
        with self.assertRaises(ValueError):
            l.annual_contact_atoms({"uranus": 0}, {})
        with self.assertRaises(ValueError):
            l.annual_contact_atoms({}, {}, condition_facts={"married": 1})

    def test_general_transit_own_place_not_any_benefic(self):
        self.assertIn("general_favorable_day",
                      l.transit_clause_tags("sun", "sun", "trine_minus"))
        self.assertNotIn("general_favorable_day",
                         l.transit_clause_tags("sun", "moon", "trine_minus"))
        self.assertIn("general_favorable_day",
                      l.transit_clause_tags("jupiter", "cusp_10", "sextile_plus"))
        self.assertIn("general_adverse_day",
                      l.transit_clause_tags("mars", "south_node", "square_minus"))
        self.assertNotIn("general_adverse_day",
                         l.transit_clause_tags("mars", "north_node", "square_minus"))

    def test_house_specific_vs_analogy_and_mars_duration(self):
        self.assertIn("money_purchase_day", l.transit_clause_tags("venus", "cusp_2", "body"))
        self.assertNotIn("money_purchase_day",
                         l.transit_clause_tags("venus", "cusp_2", "trine_plus"))
        self.assertIn("kin_neighbors_journey_day",
                      l.transit_clause_tags("venus", "cusp_3", "trine_plus"))
        self.assertIn("other_house_analogy_candidate",
                      l.transit_clause_tags("venus", "cusp_4", "trine_plus"))
        self.assertIn("anger_two_or_three_days",
                      l.transit_clause_tags("mars", "cusp_1", "body"))
        self.assertNotIn("anger_two_or_three_days",
                         l.transit_clause_tags("mars", "cusp_1", "trine_plus"))

    def test_transit_ray_direction_and_unknown(self):
        a = l.transit_contact_atoms({"cusp_1": 21000, "cusp_10": 3000},
                                    {"sun": 3000})
        self.assertTrue(a["rows"]["sun", "cusp_1", "sextile_plus"]["exact"])
        self.assertFalse(a["rows"]["sun", "cusp_1", "sextile_minus"]["exact"])
        self.assertIsNone(a["rows"]["jupiter", "cusp_1", "body"]["exact"])
        self.assertIsNone(a["selected_day_window"])
        self.assertIsNone(a["score"])
        self.assertEqual(l.transit_clause_tags("mercury", "fortune", "body"), ("observe_body",))
        self.assertEqual(l.transit_clause_tags("mercury", "fortune", "square_plus"), ())


    def test_linear_passage_wrap_retrograde_and_boundary(self):
        from fractions import Fraction
        self.assertEqual(l.linear_passage_fraction(21590, 20, 0),
                         ("crossing", Fraction(1, 2)))
        self.assertEqual(l.linear_passage_fraction(10, -20, 0),
                         ("crossing", Fraction(1, 2)))
        self.assertEqual(l.linear_passage_fraction(10, -20, 21590),
                         ("no_crossing", None))
        self.assertEqual(l.linear_passage_fraction(21590, -20, 21590),
                         ("crossing", Fraction(0)))
        self.assertEqual(l.linear_passage_fraction(0, 0, 0), ("stationary_contact", None))
        self.assertEqual(l.linear_passage_fraction(0, 0, 1), ("no_crossing", None))
        self.assertEqual(l.linear_passage_fraction(0, None, 1), ("unknown", None))
        with self.assertRaises(ValueError):
            l.linear_passage_fraction(0, 10800, 1)

    def test_linear_contact_rays_and_different_start(self):
        from fractions import Fraction
        a = l.linear_transit_passages({"cusp_1": 21000}, {"sun": 2990}, {"sun": 20})
        self.assertEqual(a["rows"]["sun", "cusp_1", "sextile_plus"]["fraction"], Fraction(1, 2))
        self.assertEqual(a["rows"]["sun", "cusp_1", "sextile_minus"]["status"], "no_crossing")
        self.assertEqual(a["rows"]["mars", "cusp_1", "body"]["status"], "unknown")
        self.assertIsNone(a["selected_day_window"])

    def test_disabled_orb_does_not_activate_qualifier(self):
        a = l.annual_contact_atoms({"saturn": 0}, {"saturn": 0},
                                   condition_facts={"return_saturn_well_affected": False})
        self.assertIsNone(a["rows"]["saturn", "saturn"]["qualified"]["explicit_orb"]
                          ["return_saturn_well_affected"])
