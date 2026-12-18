import unittest
from tools.timing_tests import lilly_revolution_conditions as lp


class LillyRevolutionConditionsTests(unittest.TestCase):
    def lord(self, **changes):
        fields = ('natal_powerful return_powerful profected_powerful natal_weak return_weak '
                  'natal_unfortunate natal_impeded return_well_disposed profected_impeded '
                  'return_impeded natal_well_disposed no_benevolent_configuration '
                  'natal_unfortunate_cadent return_unfortunate_cadent benevolent_aspect '
                  'natal_impeded_by_infortunes return_impeded_by_infortunes '
                  'natal_malevolent_square_or_opposition').split()
        args = dict.fromkeys(fields)
        args.update(changes)
        return lp.year_lord_condition_atoms(**args)

    def moon(self, **changes):
        args = dict.fromkeys(('ascendant_agreement ascendant_lord_well_dignified '
                              'ascendant_lord_combust moon_powerful moon_domicile '
                              'moon_essential_dignity moon_weak moon_unfortunate '
                              'nocturnal_nativity').split())
        args.update(changes)
        return lp.ascendant_moon_atoms(**args)

    def test_independent_scope_and_states(self):
        rows = self.lord(natal_powerful=True, return_powerful=False,
                         profected_powerful=True, return_weak=True)
        self.assertTrue(rows['natal_powerful_return_weak'])
        self.assertTrue(rows['at_least_two_of_three_figures_powerful_candidate'])
        self.assertFalse(rows['both_named_figures_powerful'])
        self.assertIsNone(rows['selected_scope'])
        self.assertIsNone(rows['score'])
        self.assertIsNone(self.lord(natal_powerful=True)
                          ['at_least_two_of_three_figures_powerful_candidate'])

    def test_impediment_scope_and_other_conditions(self):
        rows = self.lord(natal_impeded=True, return_impeded=True,
                         profected_impeded=False, natal_unfortunate=True,
                         return_well_disposed=True, return_powerful=True,
                         natal_well_disposed=True, no_benevolent_configuration=True)
        self.assertTrue(rows['radix_and_return_impeded'])
        self.assertFalse(rows['radix_profection_and_return_impeded_candidate'])
        self.assertTrue(rows['natal_unfortunate_impeded_return_well_disposed_powerful'])
        self.assertTrue(rows['both_well_disposed_no_benevolent_configuration'])
        self.assertIsNone(rows['event_outcome'])

    def test_moon_qualifiers_no_invented_precedence(self):
        rows = self.moon(ascendant_agreement=True, ascendant_lord_well_dignified=True,
                         ascendant_lord_combust=True, moon_domicile=True,
                         nocturnal_nativity=True, moon_weak=True, moon_unfortunate=True)
        self.assertTrue(rows['ascendant_agreement_and_lord_well_dignified'])
        self.assertTrue(rows['combust_and_lunar_mitigation_candidate'])
        self.assertTrue(rows['combust_and_lunar_mitigation_nocturnal_emphasis'])
        self.assertTrue(rows['combust_and_moon_both_weak_unfortunate'])
        self.assertIsNone(rows['event_outcome'])
        self.assertIsNone(self.moon(ascendant_lord_combust=True)
                          ['combust_and_lunar_mitigation_candidate'])
        with self.assertRaises(ValueError):
            self.moon(moon_powerful=1)

    def test_exact_vs_sign_geometry(self):
        rows = lp.ascendant_geometry(1, 1799)
        self.assertTrue(rows['same_sign'])
        self.assertFalse(rows['same_longitude'])
        rows = lp.ascendant_geometry(1, 5402)
        self.assertTrue(rows['sign_square_or_opposition'])
        self.assertFalse(rows['exact_square_or_opposition'])
        self.assertTrue(lp.ascendant_geometry(21599, 5399)['exact_square_or_opposition'])
        self.assertIsNone(rows['selected_geometry'])
        with self.assertRaises(ValueError):
            lp.ascendant_geometry(True, 0)



    def test_house_sign_identity_repeated_and_missing(self):
        r = lp.annual_house_sign_atoms(natal_cusp_signs={6: 3, 7: 3, 12: 9},
            return_asc_sign=3, natal_house_unfortunate={6: False, 7: True})
        self.assertTrue(r["matches"][6])
        self.assertTrue(r["matches"][7])
        self.assertIsNone(r["matches"][8])
        self.assertTrue(r["named_house_unfortunate_emphasis"])
        self.assertTrue(r["seventh_marriage_clause"])
        self.assertTrue(r["seventh_conflict_clause"])
        self.assertIsNone(r["score"])

    def test_wealth_routes_do_not_collapse_duplicates_or_scope(self):
        r = lp.annual_wealth_house_routes(natal_second_lord_return_house=5,
            return_second_lord_return_house_candidate=8, fortune_return_house=5,
            jupiter_return_house=None)
        self.assertEqual(r["source_routes"]["fortune_return_house"], 5)
        self.assertEqual(r["source_routes"]["natal_second_lord_return_house"], 5)
        self.assertIsNone(r["selected_second_lord_scope"])
        with self.assertRaises(ValueError):
            lp.annual_wealth_house_routes(natal_second_lord_return_house=0,
                return_second_lord_return_house_candidate=8, fortune_return_house=5,
                jupiter_return_house=None)

    def test_adverse_actor_binding_no_cross_planet_leak(self):
        no = dict.fromkeys(lp._CLASSICAL, False)
        a = lp.annual_adverse_contact_atoms(natal_asc_hostile=dict(no, saturn=True),
            revolution_asc_hostile=no, year_lord_body_contact=dict(no, mars=True))
        self.assertFalse(a["any_same_actor"])
        b = lp.annual_adverse_contact_atoms(natal_asc_hostile=dict(no, saturn=True),
            revolution_asc_hostile=dict(no, mars=True),
            year_lord_body_contact=dict(no, mars=True))
        self.assertTrue(b["any_same_actor"])
        self.assertTrue(b["rows"]["mars"]["return_layer"])
        self.assertFalse(b["rows"]["mars"]["natal_layer"])
        self.assertIsNone(b["selected_timing_method"])

    def test_pattern_all_not_majority_and_unknown(self):
        yes = dict.fromkeys(lp._CLASSICAL, True)
        r = lp.annual_pattern_reversal_atoms(natal_below_horizon=yes,
            revolution_above_horizon=dict(yes, moon=False),
            natal_cadent_from_own_house=yes, revolution_in_own_proper_house={})
        self.assertFalse(r["all_below_to_all_above"])
        self.assertIsNone(r["all_cadent_to_all_own_house"])
        r = lp.annual_pattern_reversal_atoms(natal_below_horizon=yes,
            revolution_above_horizon=yes, natal_cadent_from_own_house=yes,
            revolution_in_own_proper_house=yes)
        self.assertTrue(r["all_below_to_all_above"])
        self.assertTrue(r["all_cadent_to_all_own_house"])

if __name__ == "__main__":
    unittest.main()
