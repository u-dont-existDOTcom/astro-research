import sys
import unittest
from dataclasses import replace
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"/"timing_tests"))
from ziwei_classical_cycles import ZiWeiCycleInput, calculate_cycles
from ziwei_jielan_timing import (jielan_ordinal_subperiods,jielan_annual_wen_chang,
                               jielan_natal_tai_sui_positions,jielan_childhood_placement)
from ziwei_transit_stars import FLOW_CHANG
from ziwei_quanshu_source_diagnostics import (named_natal_house_geometry,natal_jie_kong_coordinates,
                                              jie_kong_literal_fixture_reachability)

class SourceGeometryTests(unittest.TestCase):
    def test_jielan_major_start_all_anchors_and_bureaus(self):
        for life in range(12):
            for bureau in range(2,7):
                for gender,pol,direction in (("male","yang",1),("female","yin",1),("male","yin",-1),("female","yang",-1)):
                    d=ZiWeiCycleInput(tuple((life-i)%12 for i in range(12)),
                       gender,pol,bureau,2,bureau,9,"jielan_edited_life_start")
                    for age,expected in ((bureau-1,None),(bureau,life),(bureau+9,life),
                                         (bureau+10,(life+direction)%12),(bureau+120,life)):
                        r=calculate_cycles(replace(d,current_nominal_age=age))
                        self.assertEqual(r.decade_palace_branch,expected)
                        self.assertEqual(r.decade_start_variant,"jielan_edited_life_start")
                    q=calculate_cycles(replace(d,decade_start_variant="classical_adjacent_palace"))
                    self.assertEqual(q.decade_palace_branch,(life+direction)%12)
        with self.assertRaises(ValueError):
            calculate_cycles(replace(d,decade_progression="legacy_palace_index"))

    def test_full_doujun_ordinals(self):
        for year in range(12):
            for month in range(1,13):
                for hour in range(12):
                    r=jielan_ordinal_subperiods(annual_branch=year,birth_month=month,
                        birth_hour_branch=hour,effective_target_month=12,lunar_day=13,hour_branch=11)
                    g=r["geometry"]
                    self.assertEqual(g.dou_jun,(year-month+1+hour)%12)
                    self.assertEqual(g.month_life_branch,(g.dou_jun+11)%12)
                    self.assertEqual(g.day_life_branch,g.month_life_branch)
                    self.assertEqual(g.hour_life_branch,(g.day_life_branch+11)%12)
                    self.assertIsNone(r["calendar_or_leap_policy"])
        r=jielan_ordinal_subperiods(annual_branch=0,birth_month=1,birth_hour_branch=0,
                 effective_target_month=1,lunar_day=1,hour_branch=0)
        self.assertEqual(tuple(vars(r["geometry"]).values()),(0,0,0,0))
        for field,bad in (("birth_month",0),("effective_target_month",13),("lunar_day",31),("hour_branch",True)):
            args=dict(annual_branch=0,birth_month=1,birth_hour_branch=0,
                 effective_target_month=1,lunar_day=1,hour_branch=0);args[field]=bad
            with self.assertRaises(ValueError):jielan_ordinal_subperiods(**args)

    def test_wen_chang_current_not_natal(self):
        expected=(5,6,8,9,8,9,11,0,2,3)
        self.assertEqual(tuple(jielan_annual_wen_chang(s)["wen_chang_branch"] for s in range(10)),expected)
        self.assertEqual(tuple(FLOW_CHANG),expected)
        self.assertTrue(all(jielan_annual_wen_chang(s)["wen_qu_branch"] is None for s in range(10)))
        with self.assertRaises(ValueError):jielan_annual_wen_chang(True)

    def test_natal_sui_not_annual(self):
        for year in range(12):
            r=jielan_natal_tai_sui_positions(year)
            self.assertEqual(tuple(r["natal_positions"].values()),tuple((year+i)%12 for i in range(12)))
            self.assertIsNone(r["annual_positions"])
        for bad in (True,"","子午",12):
            with self.assertRaises(ValueError):jielan_natal_tai_sui_positions(bad)

    def test_childhood_literal_and_candidate_distinct(self):
        rows=[jielan_childhood_placement(i) for i in range(1,11)]
        self.assertEqual([r["literal_named_house_index"] for r in rows],[0,4,5,2,10,8,None,None,None,None])
        self.assertEqual([r["forward_branch_candidate_house_index"] for r in rows],[0,4,5,2,10,8,7,6,5,None])
        self.assertTrue(all(r["actual_age_boundary"] is None and r["score"] is None for r in rows))

    def test_named_role_geometry(self):
        for life in range(12):
            r=named_natal_house_geometry(life)
            self.assertEqual(set(r["life_named_three"]),{(life+4)%12,(life+6)%12,(life+8)%12})
            self.assertEqual(set(r["life_named_arch_pair"]),{(life+4)%12,(life+8)%12})
            self.assertEqual(r["midpoint_movement"],(life+6)%12)
            self.assertEqual(r["natal_tian_shang"],(life+5)%12)
            self.assertEqual(r["natal_tian_shi"],(life+7)%12)
            self.assertEqual((r["role_branches"]["fortune"]-r["role_branches"]["wealth"])%12,6)
            self.assertIsNone(r["generic_contact_rule"])
        self.assertEqual((named_natal_house_geometry(7)["natal_tian_shang"],
                          named_natal_house_geometry(7)["natal_tian_shi"]),(0,2))

    def test_jie_kong_anomaly_not_natal_pair(self):
        self.assertEqual(natal_jie_kong_coordinates(0),(11,11))
        self.assertEqual(natal_jie_kong_coordinates(1),(0,10))
        r=jie_kong_literal_fixture_reachability()
        self.assertEqual(r["literal_natal_hours"],())
        self.assertEqual(r["secondary_natal_hours"],(1,))
        self.assertFalse(r["secondary_is_source_correction"])
        self.assertEqual(set(r["possible_natal_clamps"]),{(11,1),(11,11),(5,5),(5,7)})
        self.assertIsNone(r["actual_source_star_layer"])

if __name__=="__main__":unittest.main()
