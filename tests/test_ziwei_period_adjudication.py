import unittest
from itertools import product

from tools.timing_tests.ziwei_period_adjudication import (
    GEOMETRIES,WITNESSES,pair_contact_grid_counts,quanshu_period_adjudication,jielan_priority_atoms,
)


class PeriodAdjudicationTests(unittest.TestCase):
    def row(self,**kwargs):
        return quanshu_period_adjudication(**{
            "witness":"wikisource_vol3",
            "period_branches":{"major":6,"minor":4,"tai_sui":0},
            "solo_judgments":{},"pair_judgments":{},"explicitly_adverse":{},
            "actor_branches":{"yang":6,"tuo":4,"qi_sha":None},
            "actor_layer":"natal","pair_geometry":"same_trine_opposition_hypothesis",
            "natal_life_branch":0,"natal_year_stem":9,**kwargs})

    def priority(self,**kwargs):
        return jielan_priority_atoms(**{
            "major_declining":None,"major_not_fallen":None,"limit_firm":None,
            "annual_affliction":None,"major_weak":None,"minor_favorable":None,**kwargs})

    def test_witness_axes_not_silent_synonyms(self):
        for witness in ("wikisource_vol3","shidian_vol5"):
            row=self.row(witness=witness,solo_judgments={"major":"吉","minor":"凶"})
            self.assertEqual(row["judgment_axis"],"吉凶")
            self.assertEqual(row["label_derived_adversity"],{"major":False,"minor":True,"tai_sui":None})
        self.assertEqual(self.row()["major_annual_pair_wording"],"大限")
        self.assertEqual(self.row(witness="shidian_vol5")["major_annual_pair_wording"],"太限")
        row=self.row(witness="nanyang_section51",solo_judgments={"major":"逆","minor":"順"},
                     pair_judgments={"major_minor":"順"},explicitly_adverse={"major":True})
        self.assertEqual(row["judgment_axis"],"順逆")
        self.assertEqual(row["major_annual_pair_wording"],"太限")
        self.assertEqual(row["label_derived_adversity"],dict.fromkeys(("major","minor","tai_sui")))
        self.assertTrue(row["explicit_adversity"]["major"])
        self.assertEqual(row["pair_diagnostics"]["major_minor"]["independently_supplied_judgment"],"順")

    def test_individual_pair_and_geometry_independent(self):
        row=self.row(solo_judgments={"major":"吉","minor":"吉","tai_sui":"吉"},
                     pair_judgments={"major_minor":"凶","minor_tai_sui":"吉"},
                     explicitly_adverse={"major":True})
        self.assertFalse(row["label_derived_adversity"]["major"])
        self.assertTrue(row["explicit_adversity"]["major"])
        self.assertTrue(row["adversity_disagreements"]["major"])
        self.assertEqual(row["pair_diagnostics"]["major_minor"]["independently_supplied_judgment"],"凶")
        self.assertFalse(row["pair_diagnostics"]["major_minor"]["declared_encounter_candidate"])
        self.assertTrue(row["pair_diagnostics"]["minor_tai_sui"]["declared_encounter_candidate"])
        self.assertIsNone(row["pair_diagnostics"]["major_tai_sui"]["independently_supplied_judgment"])
        self.assertFalse(row["joint_judgment_composed"])

    def test_adversity_scopes_and_unknowns(self):
        for major,minor,tai in product((True,False,None),repeat=3):
            row=self.row(explicitly_adverse={"major":major,"minor":minor,"tai_sui":tai})
            want_all=False if False in (major,minor,tai) else None if None in (major,minor,tai) else True
            any_limit=True if True in (major,minor) else None if None in (major,minor) else False
            want_either=False if False in (tai,any_limit) else None if None in (tai,any_limit) else True
            d=row["explicit_adverse_scope_candidates"]
            self.assertIs(d["all_three_independent_periods_adverse"],want_all)
            self.assertIs(d["tai_sui_and_at_least_one_limit_adverse"],want_either)
            self.assertIsNone(row["selected_adverse_scope"])
        row=self.row(solo_judgments={"major":"凶","minor":"吉","tai_sui":"凶"})
        self.assertFalse(row["label_adverse_scope_candidates"]["all_three_independent_periods_adverse"])
        self.assertTrue(row["label_adverse_scope_candidates"]["tai_sui_and_at_least_one_limit_adverse"])

    def test_pair_geometry_grid_nontransitive_broad(self):
        want={
            "same_palace_hypothesis":{0:1320,1:396,2:0,3:12},
            "same_trine_hypothesis":{0:648,1:972,2:0,3:108},
            "same_trine_opposition_hypothesis":{0:432,1:1008,2:144,3:144},
        }
        for key,hist in want.items():
            got=pair_contact_grid_counts(pair_geometry=key)
            self.assertEqual(got["matching_pair_count_histogram"],hist)
            self.assertEqual(sum(hist.values()),12**3)
            self.assertFalse(got["empirical"])
        row=self.row(period_branches={"major":6,"minor":4,"tai_sui":0})
        self.assertTrue(row["pair_diagnostics"]["major_tai_sui"]["opposition_atom"])
        self.assertTrue(row["pair_diagnostics"]["minor_tai_sui"]["trine_atom"])
        self.assertFalse(row["pair_diagnostics"]["major_minor"]["declared_encounter_candidate"])

    def test_exact_opposition_insensitive_pair_geometry(self):
        for key in GEOMETRIES:
            row=self.row(pair_geometry=key,actor_layer="annual")
            self.assertEqual(row["actor_layer_hypothesis"],"annual")
            self.assertEqual(row["tai_sui_exact_opposition_atoms"],
                             {"major":True,"minor":False,"yang":True,"tuo":False,"qi_sha":None})
            self.assertTrue(row["tai_sui_at_natal_life_intensity_atom"])
            self.assertTrue(row["gui_birth_zi_life_and_zi_annual_fixture"])
            self.assertIsNone(row["event_outcome"])
            self.assertIsNone(row["score"])

    def test_annual_geometry_and_gui_specific_example(self):
        for y in range(12):
            row=self.row(period_branches={"tai_sui":y},natal_life_branch=y,natal_year_stem=9)
            self.assertTrue(row["tai_sui_at_natal_life_intensity_atom"])
            self.assertEqual(row["gui_birth_zi_life_and_zi_annual_fixture"],y==0)
            self.assertEqual(row["annual_trines_opposition_candidate"],tuple((y+d)%12 for d in (4,6,8)))
            self.assertEqual(row["annual_self_trines_opposition_candidate"],tuple((y+d)%12 for d in (0,4,6,8)))
        self.assertFalse(self.row(natal_year_stem=0)["gui_birth_zi_life_and_zi_annual_fixture"])
        self.assertIsNone(self.row(natal_year_stem=None)["gui_birth_zi_life_and_zi_annual_fixture"])
        blank=self.row(period_branches={},natal_life_branch=None)
        self.assertIsNone(blank["annual_trines_opposition_candidate"])
        self.assertIsNone(blank["tai_sui_exact_opposition_atoms"]["yang"])

    def test_jielan_contexts_independent(self):
        r=self.priority(major_declining=True,major_not_fallen=None,limit_firm=True,
                        annual_affliction=True,major_weak=True,minor_favorable=True,
                        natal_foundation_firm=True,unfavorable_limit=True,
                        natal_lacks_favorable=True,natal_adverse_convergence=True,favorable_decade=True)
        for k in ("article_1_firm_limit_and_affliction_mitigation_candidate",
                  "article_6_firm_natal_and_unfavorable_limit_candidate",
                  "article_7_weak_natal_with_favorable_decade_candidate",
                  "article_8_weak_major_favorable_minor_year_candidate",
                  "simultaneous_article_1_decline_article_8_year_candidate"):
            self.assertTrue(r[k])
        self.assertIsNone(r["article_1_major_not_fallen_rhetorical_atom"])
        self.assertTrue(r["article_8_editorial_warning"])
        self.assertEqual(r["article_8_priority_wording"],("minor","major"))
        self.assertIsNone(r["selected_priority"])
        self.assertIsNone(r["exception_override"])
        self.assertIsNone(r["event_outcome"])
        self.assertIsNone(r["score"])
        self.assertIsNone(self.priority(major_declining=True,minor_favorable=True)
                          ["article_8_weak_major_favorable_minor_year_candidate"])
        self.assertFalse(self.priority(major_weak=True,minor_favorable=False)
                         ["article_8_weak_major_favorable_minor_year_candidate"])

    def test_bad_inputs(self):
        for kwargs in (
            {"witness":"unknown"},{"pair_geometry":None},{"actor_layer":"any"},
            {"period_branches":{"major":True}},{"period_branches":{"stranger":1}},
            {"solo_judgments":{"major":"順"}},{"witness":"nanyang_section51","solo_judgments":{"major":"吉"}},
            {"pair_judgments":{"major_minor":4}},{"explicitly_adverse":{"major":1}},
            {"actor_branches":{"yang":12}},{"actor_branches":{"unknown":0}},
            {"natal_year_stem":10},{"natal_life_branch":-1},
        ):
            with self.subTest(kwargs=kwargs),self.assertRaises(ValueError):
                self.row(**kwargs)
        with self.assertRaises(ValueError):
            self.priority(major_weak=1)
