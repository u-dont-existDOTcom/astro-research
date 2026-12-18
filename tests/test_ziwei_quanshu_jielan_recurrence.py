from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"/"timing_tests"))

from ziwei_quanshu_jielan_recurrence import (
    GEOMETRIES, NATAL_POLICIES, overlap_stem_grid_counts,
    recurrence_overlap_atoms, recurrence_contact_candidates,
)


class RecurrenceDiagnosticsTests(unittest.TestCase):
    def overlap(self,n=6,a=6,l=3,p="general_plus_minus_verse"):
        return recurrence_overlap_atoms(natal_stem=n,annual_stem=a,life_branch=l,natal_policy=p)

    def contacts(self,**kwargs):
        return recurrence_contact_candidates(**{
            "life_branch":3,"natal_qi_sha_branch":7,"annual_stem":6,"annual_branch":2,
            "flow_geometry":"same_trine_opposition_hypothesis","flow_target":"natal_life",
            "qi_sha_geometry":"same_palace_hypothesis",**kwargs})

    def test_quanshu_geng_fixture_and_contradictory_editor_note(self):
        general=self.overlap()
        self.assertEqual(general["natal_positions"],{"lu":8,"yang":9,"tuo":7})
        self.assertEqual(general["natal_positions"],general["annual_positions"])
        self.assertTrue(general["quanshu_geng_literal_fixture"])
        self.assertTrue(general["jielan_geng_natal_conventional_parse_candidate"])
        self.assertFalse(general["jielan_geng_natal_editor_candidate"])
        self.assertFalse(self.overlap(l=4)["quanshu_geng_literal_fixture"])
        editor=self.overlap(p="jielan_editor_geng_only")
        self.assertEqual(editor["natal_positions"],{"lu":8,"yang":7,"tuo":9})
        self.assertEqual(editor["annual_positions"],general["annual_positions"])
        self.assertFalse(editor["quanshu_geng_literal_fixture"])
        self.assertTrue(editor["jielan_geng_natal_editor_candidate"])
        self.assertTrue(editor["cross_role_any_candidate"])
        self.assertFalse(editor["same_role_pair_candidate"])
        self.assertIsNone(editor["jielan_geng_ambiguous_binding"])

    def test_jielan_exact_jia_fixtures_not_same_condition(self):
        row=self.overlap(0,9,None)
        self.assertTrue(row["jielan_jia_gui_literal_fixture"])
        self.assertTrue(row["same_palace_overlap_atoms"]["natal_tuo_annual_yang"])
        self.assertFalse(row["same_role_pair_candidate"])
        self.assertFalse(row["jielan_jia_jia_literal_fixture"])
        row=self.overlap(0,0,None)
        self.assertTrue(row["jielan_jia_jia_literal_fixture"])
        self.assertTrue(row["same_role_pair_candidate"])
        self.assertFalse(row["jielan_jia_gui_literal_fixture"])

    def test_geng_ding_ji_and_geng_annual_arms(self):
        for a in range(10):
            r=self.overlap(a=a)
            self.assertEqual(r["jielan_geng_ding_ji_annual_arm"],a in (3,5))
            self.assertEqual(r["jielan_geng_geng_annual_arm"],a==6)
        self.assertFalse(self.overlap(a=3,l=4)["jielan_geng_ding_ji_annual_arm"])

    def test_grid_and_duplicate_lu_stems(self):
        self.assertEqual(overlap_stem_grid_counts(natal_policy="general_plus_minus_verse"),
                         {"pairs":100,"same_role_pair":14,"cross_role_any":12,"either_candidate":26})
        self.assertEqual(overlap_stem_grid_counts(natal_policy="jielan_editor_geng_only"),
                         {"pairs":100,"same_role_pair":13,"cross_role_any":11,"either_candidate":24})
        self.assertTrue(self.overlap(n=2,a=4)["same_role_pair_candidate"])
        for n in range(10):
            for a in range(10):
                for p in NATAL_POLICIES:
                    row=self.overlap(n=n,a=a,p=p)
                    self.assertIsNone(row["event_outcome"])
                    self.assertIsNone(row["score"])

    def test_independent_quanshu_and_jielan_recurrences(self):
        a=self.contacts()
        self.assertTrue(a["quanshu_both_flow_candidate"])
        self.assertFalse(a["jielan_qi_sha_any_candidate"])
        b=self.contacts(annual_stem=0,annual_branch=8,flow_target="natal_qi_sha",
                        flow_geometry="same_palace_hypothesis")
        self.assertFalse(b["quanshu_any_flow_candidate"])
        self.assertTrue(b["jielan_qi_sha_any_candidate"])
        self.assertFalse(b["jielan_qi_sha_all_candidate"])
        c=self.contacts(natal_qi_sha_branch=6)
        self.assertFalse(c["natal_same_or_trine_candidate"])
        self.assertFalse(c["quanshu_any_flow_candidate"])

    def test_every_annual_group_and_geometry(self):
        expected={0:(5,6,7),1:(2,3,4),2:(11,0,1),3:(8,9,10),
                  4:(5,6,7),5:(2,3,4),6:(11,0,1),7:(8,9,10),
                  8:(5,6,7),9:(2,3,4),10:(11,0,1),11:(8,9,10)}
        counts={}
        for key,delta in GEOMETRIES.items():
            count=0
            for y,group in expected.items():
                for target in range(12):
                    row=self.contacts(annual_branch=y,natal_qi_sha_branch=target,qi_sha_geometry=key)
                    self.assertEqual(row["jielan_annual_qi_sha_group"],group)
                    truth=[(a-target)%12 in delta for a in group]
                    self.assertEqual(row["jielan_annual_qi_sha_matches_natal_any"],any(truth))
                    self.assertEqual(row["jielan_annual_qi_sha_matches_natal_all"],all(truth))
                    count+=any(truth)
            counts[key]=count
        self.assertEqual(counts,{"same_palace_hypothesis":36,"same_trine_hypothesis":108,
                                 "same_trine_opposition_hypothesis":120})

    def test_literal_life_pair_and_independent_rescue(self):
        row=self.contacts(annual_stem=0,annual_branch=1,major_branch=3,minor_branch=4,
                          natal_qi_sha_in_temple=True,favorable_rescue_contact=True)
        self.assertTrue(row["jielan_geng_second_arm_group_contains_life"])
        self.assertFalse(row["jielan_geng_second_arm_group_all_at_life"])
        self.assertTrue(row["jielan_geng_second_arm_yang_at_life"])
        self.assertTrue(row["jielan_life_contact_pair_possible"])
        self.assertTrue(row["major_at_life_atom"])
        self.assertFalse(row["minor_at_life_atom"])
        self.assertTrue(row["natal_qi_sha_in_temple_atom"])
        self.assertTrue(row["favorable_rescue_contact_atom"])
        for k in ("exception_override","selected_geometry","selected_group_binding","event_outcome","score"):
            self.assertIsNone(row[k])

    def test_unknowns_and_validation(self):
        r=self.overlap(n=None,a=None,l=None)
        self.assertIsNone(r["quanshu_geng_literal_fixture"])
        self.assertIsNone(r["same_role_pair_candidate"])
        r=self.contacts(annual_stem=None,annual_branch=None,natal_qi_sha_branch=None)
        self.assertIsNone(r["quanshu_any_flow_candidate"])
        self.assertIsNone(r["jielan_qi_sha_any_candidate"])
        self.assertIsNone(r["jielan_annual_qi_sha_group"])
        for kwargs in ({"annual_stem":True},{"annual_branch":12},{"natal_qi_sha_branch":-1},
                       {"flow_geometry":"implicit"},{"qi_sha_geometry":None},{"flow_target":"unspecified"},
                       {"natal_qi_sha_in_temple":1},{"major_branch":False}):
            with self.subTest(kwargs=kwargs),self.assertRaises(ValueError):
                self.contacts(**kwargs)
        for kwargs in ({"n":False},{"a":10},{"p":None},{"l":12}):
            with self.subTest(kwargs=kwargs),self.assertRaises(ValueError):
                self.overlap(**kwargs)
