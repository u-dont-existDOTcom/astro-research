import unittest
from itertools import product

from tools.timing_tests.ziwei_life_trajectory_atoms import (
    APPENDIX_PROVENANCE, QUANSHU_WITNESSES, composite_decade_half_atoms,
    jielan_trajectory_atoms, quanshu_trajectory_atoms,
)


def q(witness="wikisource_vol3", **changes):
    conditions = dict(
        natal_middle_classification=True,
        subsequent_limits_supportive=True,
        subsequent_good_dignified_stars=True,
        later_three_period_conflict_contact=True,
        later_adverse_star_presence=True,
        later_limit_adverse=False,
    )
    conditions.update(changes)
    return quanshu_trajectory_atoms(witness=witness, **conditions)


def j(**changes):
    conditions = dict(
        natal_life_body_principal_good_star=True,
        natal_principal_good_star_in_temple=True,
        early_limit_unfavorable=False,
        early_limit_fallen=True,
        early_limit_adverse_star_contact=False,
        midlife_limit_good=True,
        early_limit_good=False,
        early_favorable_transformed_star_contact=True,
        subsequent_limit_waning=True,
    )
    conditions.update(changes)
    return jielan_trajectory_atoms(**conditions)


class TestTrajectoryAtoms(unittest.TestCase):
    def test_quanshu_shared_and_witness_specific(self):
        for witness in QUANSHU_WITNESSES:
            result = q(witness)
            self.assertIs(result["rise_chart_atoms_conjunction"], True)
            self.assertIs(result["decline_shared_chart_atoms_conjunction"], True)
            self.assertIsNone(result["decline_shared_scenario_conjunction"])
            self.assertIsNone(result["rise_scenario_conjunction"])
            self.assertIsNone(result["outcome"])
            self.assertIsNone(result["score"])
            self.assertIsNone(result["selected_age_boundary"])
        self.assertIsNone(q()["decline_explicit_adverse_limit_additional_conjunction"])
        for witness in ("shidian_vol5", "nanyang_section49"):
            self.assertIs(q(witness)["decline_explicit_adverse_limit_additional_conjunction"], False)
            self.assertIs(q(witness, later_limit_adverse=True)["decline_explicit_adverse_limit_additional_conjunction"], True)
            self.assertIsNone(q(witness, later_limit_adverse=None)["decline_explicit_adverse_limit_additional_conjunction"])

    def test_scenario_flags_independent_from_chart_atoms(self):
        r = q(earlier_modest_scenario=True, earlier_prosperous_scenario=False)
        self.assertIs(r["rise_scenario_conjunction"], True)
        self.assertIs(r["decline_shared_scenario_conjunction"], False)
        self.assertIs(r["decline_shared_chart_atoms_conjunction"], True)
        r = q(earlier_modest_scenario=True, subsequent_good_dignified_stars=None)
        self.assertIsNone(r["rise_scenario_conjunction"])
        self.assertIs(q(subsequent_limits_supportive=False, subsequent_good_dignified_stars=None)["rise_chart_atoms_conjunction"], False)

    def test_jielan_distinct_natal_root_requirements(self):
        self.assertIs(j()["rise_chart_atoms_conjunction"], True)
        self.assertIs(j()["decline_chart_atoms_conjunction"], False)
        self.assertIs(j(natal_principal_good_star_in_temple=False)["decline_chart_atoms_conjunction"], True)
        r = j(natal_life_body_principal_good_star=False, natal_principal_good_star_in_temple=True)
        self.assertIs(r["principal_absent_but_temple_declared"], True)
        self.assertIs(r["rise_chart_atoms_conjunction"], False)
        self.assertIs(r["decline_chart_atoms_conjunction"], True)
        self.assertIsNone(r["selected_root_strength"])

    def test_jielan_missing_data_and_or_alternative(self):
        self.assertIsNone(j(early_limit_unfavorable=None, early_limit_fallen=False)["rise_chart_atoms_conjunction"])
        self.assertIs(j(early_limit_unfavorable=None, early_limit_fallen=False, early_limit_adverse_star_contact=True)["rise_chart_atoms_conjunction"], True)
        self.assertIsNone(j(natal_life_body_principal_good_star=None)["decline_chart_atoms_conjunction"])
        self.assertIsNone(j()["selected_age_boundary"])

    def test_composite_ordinal_boundaries_and_competing_atoms(self):
        for age in range(1, 11):
            r = composite_decade_half_atoms(major_year_ordinal=age,
                abundant_favorable=True, abundant_adverse=True)
            atoms = r["supplied_abundance_clause_atoms"]
            for label in ("favorable", "adverse"):
                self.assertIs(atoms[f"{label}_abundance_first_five_clause"], age <= 5)
                self.assertIs(atoms[f"{label}_abundance_second_five_clause"], age >= 6)
            self.assertEqual(r["source"]["provenance"], APPENDIX_PROVENANCE)
            self.assertIsNone(r["outcome"])
            self.assertIsNone(r["score"])
        r = composite_decade_half_atoms(major_year_ordinal=None,
            abundant_favorable=True, abundant_adverse=False)
        self.assertIsNone(r["supplied_abundance_clause_atoms"]["favorable_abundance_first_five_clause"])
        self.assertIs(r["supplied_abundance_clause_atoms"]["adverse_abundance_second_five_clause"], False)

    def test_count_grid_is_relative_not_star_classification(self):
        for f, a in product(range(8), repeat=2):
            r = composite_decade_half_atoms(major_year_ordinal=5,
                abundant_favorable=None, abundant_adverse=None,
                favorable_count=f, adverse_count=a)
            counts = r["relative_count_hypothesis"]
            self.assertIs(counts["favorable_outnumbers_adverse"], f > a)
            self.assertIs(counts["adverse_outnumbers_favorable"], a > f)
            self.assertIsNone(r["supplied_abundance_clause_atoms"]["favorable_abundance_first_five_clause"])
            self.assertIsNone(r["selected_abundance_interpretation"])
        r = composite_decade_half_atoms(major_year_ordinal=6,
            abundant_favorable=True, abundant_adverse=False,
            favorable_count=1, adverse_count=7)
        self.assertIs(r["supplied_abundance_clause_atoms"]["favorable_abundance_second_five_clause"], True)
        self.assertIs(r["relative_count_hypothesis"]["clause_atoms"]["adverse_abundance_second_five_clause"], True)

    def test_fail_closed(self):
        for bad in (0, 11, True, 2.0, "3"):
            with self.assertRaises(ValueError):
                composite_decade_half_atoms(major_year_ordinal=bad,
                    abundant_favorable=True, abundant_adverse=False)
        with self.assertRaises(ValueError):
            composite_decade_half_atoms(major_year_ordinal=4,
                abundant_favorable=True, abundant_adverse=False, favorable_count=-1)
        with self.assertRaises(ValueError):
            j(midlife_limit_good=1)
        with self.assertRaises(ValueError):
            q(witness="unknown")
        with self.assertRaises(ValueError):
            q(later_adverse_star_presence="true")
