import unittest
from tools.timing_tests.ziwei_quanshu_limit_outcomes import (
    transformation_limit_diagnostic, hua_ji_named_exception_atoms, dou_jun_palace_diagnostic,
)


class QuanshuLimitOutcomeTests(unittest.TestCase):
    def trans(self, **kw):
        args = dict(witness="wikisource_vol2", layer="natal", geometry="same_palace_hypothesis",
                    hua_lu_branch=0, hua_ji_branch=6, major_branch=6, minor_branch=0, tai_sui_branch=6)
        args.update(kw)
        return transformation_limit_diagnostic(**args)

    def dou(self, **kw):
        args = dict(witness="wikisource_vol2", palace="wealth", coordinate_basis="monthly_cursor_hypothesis",
                    dou_jun_branch=3, palace_branch=3, favorable_contact=True, adverse_contact=None,
                    layer="natal", contact_hypothesis="same_palace_hypothesis")
        args.update(kw)
        return dou_jun_palace_diagnostic(**args)

    def test_lu_witness_and_temporal_scope(self):
        a,b=self.trans(),self.trans(witness="shidian_vol3")
        self.assertEqual(a["rows"][0]["source_claims"],("official_advancement",))
        self.assertIn("financial_gain",b["rows"][0]["source_claims"])
        self.assertTrue(a["rows"][0]["condition_candidate"])
        self.assertFalse(a["rows"][1]["condition_candidate"])
        self.assertEqual(a["rows"][1]["scope"],"major_limit_decade")

    def test_ji_geometry_scope_and_literal_palace(self):
        a=self.trans(geometry="same_trine_opposition_hypothesis")
        self.assertTrue(a["rows"][4]["condition_candidate"])
        self.assertFalse(a["rows"][5]["condition_candidate"])
        self.assertEqual(a["rows"][5]["geometry"],"literal_in_palace")
        self.assertIsNone(a["event_outcome"])
        self.assertFalse(a["exceptions_resolved"])

    def test_unknown_and_false_not_conflated(self):
        a=self.trans(minor_branch=None)
        self.assertIsNone(a["rows"][0]["condition_candidate"])
        self.assertIsNone(a["rows"][4]["condition_candidate"])
        b=self.trans(minor_branch=None, tai_sui_branch=1)
        self.assertFalse(b["rows"][4]["condition_candidate"])
        self.assertIsNone(b["rows"][5]["condition_candidate"])

    def test_exception_atoms(self):
        a=hua_ji_named_exception_atoms(transformed_star="天同",star_branch=10,birth_stem="丁",water_person=None)
        self.assertTrue(a["atoms"]["tian_tong_dog_ding"])
        self.assertFalse(a["atoms"]["lian_zhen_pig_water_person"])
        b=hua_ji_named_exception_atoms(transformed_star="廉貞",star_branch=11,birth_stem=None,water_person=None)
        self.assertIsNone(b["atoms"]["lian_zhen_pig_water_person"])
        self.assertIsNone(b["overriding_effect"])

    def test_month_wealth_arms_independent(self):
        a=self.dou(adverse_contact=True)
        self.assertTrue(a["favorable_condition_candidate"])
        self.assertTrue(a["adverse_condition_candidate"])
        self.assertIsNone(a["score"])
        b=self.dou(dou_jun_branch=4,adverse_contact=None)
        self.assertFalse(b["adverse_condition_candidate"])
        self.assertFalse(b["favorable_condition_candidate"])

    def test_annual_property_distinct_from_monthly_cursor(self):
        a=self.dou(palace="property",witness="shidian_vol3")
        self.assertEqual(a["source_outcome_scope"],"year")
        self.assertFalse(a["scope_arm_compatible"])
        self.assertIsNone(a["favorable_condition_candidate"])
        b=self.dou(palace="property",coordinate_basis="first_month_seed_hypothesis",witness="shidian_vol3")
        self.assertTrue(b["favorable_condition_candidate"])
        self.assertIn("1jvzop13hz7yh",b["source_url"])
        self.assertIsNone(b["event_outcome"])

    def test_validation(self):
        for kw in ({"witness":"auto"},{"geometry":"auto"},{"layer":"auto"},{"major_branch":True}):
            with self.assertRaises(ValueError):
                self.trans(**kw)
        for kw in ({"coordinate_basis":"auto"},{"palace_branch":-1},{"favorable_contact":1},{"palace":"spouse"}):
            with self.assertRaises(ValueError):
                self.dou(**kw)
