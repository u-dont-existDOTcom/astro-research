import unittest,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from tools.timing_tests.vedic_period_comparison import *
from bphs_kalachakra_time_balance import MoonCrossings
class TestVedicPeriodComparison(unittest.TestCase):
    def test_declared_roster_and_support(self):
        c=MoonCrossings(F(1),F(90),F(2,15),F(4,3),F(9,10),F(11,10))
        r=sampled_curves(F(90),c,[1.,33.,365.,730.],eligibility=dict(zip(ASHTO_GATES,[True,False,True])))
        self.assertEqual(len(r),316)
        self.assertEqual(set(r),set(roster()))
        self.assertTrue(all(v is None for k,v in r.items() if "/rahu_clause/" in k))
        self.assertTrue(all(v is not None for k,v in r.items() if "/day_paksha_clause/" in k))
        self.assertTrue(all(v is not None for k,v in r.items() if k.startswith("vedic_yogini/")))
        self.assertTrue(all(v is None for v in sampled_curves(F(90),c,[-1.,1.],eligibility={}).values()))
    def test_eligibility_keeps_independent_clauses(self):
        p={"ASC":0.,"Mars":0.,"North Node":120.,"Moon":90.,"Sun":50.}
        e=ashtottari_gates(p,False)
        self.assertTrue(e["rahu_clause"])
        self.assertFalse(e["day_paksha_clause"])
    def test_yogini_angular_known_seed(self):
        c=MoonCrossings(0.,1.,-0.075,0.925,-0.075,0.175)
        r=sampled_curves(1.,c,[0.,1.,2.],eligibility={"ungated_sequence_diagnostic":True})
        # Ashwini +3, first ruler Mars: shared malefic active.
        np.testing.assert_array_equal(r["vedic_yogini/angular_fraction/savana_360/malefic"],[1.,1.,1.])
