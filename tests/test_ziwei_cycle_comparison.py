import unittest,sys
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from tools.timing_tests.ziwei_cycle_comparison import roster,geometry,target_labels,sampled_curves
from ziwei_natal_core import natal_core

class ZiWeiCycleComparisonTests(unittest.TestCase):
    def test_roster(self):
        self.assertEqual(len(roster()),336)
        self.assertEqual(len(set(roster())),336)
    def test_life_and_premajor_support(self):
        n=natal_core(0,0,1,15,0,leap_policy="same")
        label=1984+n.life_branch
        v=geometry(n,"male",[1984,label],[label,label],1984)
        self.assertTrue(v["tai_sui_life"].all())
        self.assertIsNone(v["classical_adjacent_palace/decade_minor"])
        self.assertIsNotNone(v["minor_life"])
    def test_complete_and_independent_calendar_boundary(self):
        days=[datetime(2020,2,1,12,tzinfo=timezone.utc),datetime(2020,2,6,12,tzinfo=timezone.utc)]
        labels=target_labels(days)
        self.assertEqual(labels["sxtwl","lunar_new_year"].tolist(),[2020,2020])
        self.assertEqual(labels["sxtwl","li_chun"].tolist(),[2019,2020])
        curves=sampled_curves(datetime(1984,6,1,12,tzinfo=timezone.utc),days,labels,"male","Etc/UTC")
        self.assertEqual(set(curves),set(roster()))
        self.assertTrue(all(v is not None and len(v)==2 for v in curves.values()))
        self.assertTrue(all(v is None for v in sampled_curves(datetime(1984,6,1,12,tzinfo=timezone.utc),days,labels,None,"Etc/UTC").values()))
