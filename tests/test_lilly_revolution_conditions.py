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


if __name__ == "__main__":
    unittest.main()
