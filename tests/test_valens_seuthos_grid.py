import unittest
import numpy as np
from tools.timing_tests.valens_seuthos_grid import *

class SeuthosGridTests(unittest.TestCase):
    def test_anchors_are_distinct(self):
        x=chart_anchor_readings(day_birth=True,sun=100,moon=150,asc=10,mc=270,fortune=190)
        self.assertEqual(x["broad_angular_four_places"],3)
        self.assertEqual(x["narrow_asc_mc"],0)
        y=chart_anchor_readings(day_birth=False,sun=100,moon=80,asc=65,mc=270,fortune=190)
        self.assertEqual(y["narrow_asc_mc"],2)
        self.assertEqual(y["night_waxing_gate"],2)
        z=chart_anchor_readings(day_birth=False,sun=100,moon=80,asc=10,mc=80,fortune=190)
        self.assertEqual(z["narrow_asc_mc"],2)
        self.assertEqual(z["night_waxing_gate"],0)
    def test_all_coordinate_variants_match_scalar(self):
        from itertools import product
        from fractions import Fraction as F
        from tools.timing_tests.valens_critodemus_seuthos import annual_sign,month_positions,day_positions
        age=[0,364.75,365,365.25,1000.5,1461.5]
        cur=[15,44,45,345,11,123]
        for yr,mo,dc,ic,fl in product(YEAR_DAYS,MONTHS,DAY_COUNT,INTERCALARY,FLOORS):
            r=sampled_coordinates(age,cur,anchor_sign=3,natal_luminary=15,
                                year_clock=yr,month_direction=mo,day_count=dc,intercalary=ic,floor_mode=fl)
            for i,a in enumerate(age):
                n=int(a//YEAR_DAYS[yr]);y=annual_sign(3,n)
                m=month_positions(y,15,cur[i])[mo]
                d=F(a-n*YEAR_DAYS[yr]) if dc==DAY_COUNT[0] else F(a)
                x=0 if ic==INTERCALARY[0] else n//4 if ic==INTERCALARY[1] else F(n,4)
                self.assertEqual((r["annual_sign"][i],r["monthly_sign"][i],r["daily_sign"][i]),
                                 (y,m,day_positions(m,n,d,intercalary_days=x)[fl]))
    def test_sampled_sign_change_is_not_exact_entry(self):
        x=sampled_sign_signals([0,1,1,8,9])
        np.testing.assert_array_equal(x["sampled_sign_change"],[0,1,0,1,1])
        np.testing.assert_array_equal(x["sampled_benefic_ruler"],[0,1,1,1,0])
        np.testing.assert_array_equal(x["sampled_malefic_ruler"],[1,0,0,0,1])
    def test_phase_offsets_wrap_bounds_and_no_birth_entry(self):
        x=phase_offset_entries([0,5,10,15,20,25,30],[-13, -3, 7,17,27,37,47],
                              birth_day=0,anchor_before=-3,anchor_after=7)
        np.testing.assert_array_equal(x["lag_after_phase"],[0,0,1,0,1,0])
        np.testing.assert_array_equal(x["lead_before_phase"],[0,0,1,0,1,0])
        y=phase_offset_entries([0,5,10,15,20,25,30],[-13,-3,8,22,29,40],
                              birth_day=0,anchor_before=-3,anchor_after=8)
        self.assertNotEqual(y["lag_after_phase"].tolist(),y["lead_before_phase"].tolist())
        with self.assertRaises(ValueError):
            phase_offset_entries([0,5,10],[0,7],birth_day=0,anchor_before=-3,anchor_after=7)
    def test_roster_and_prebirth_abstention(self):
        ages=np.arange(1.,900.)
        kw={"day_birth":True,"sun":100,"moon":150,"asc":10,"mc":270,"fortune":190}
        r=sampled_chart_curves(ages,(100+ages)%360,(150+13*ages)%360,**kw)
        self.assertEqual(len(list(coordinate_roster())),318)
        self.assertEqual(len(r),954)
        self.assertTrue(all(v is not None and len(v)==len(ages) for v in r.values()))
        bad=sampled_chart_curves([-1,1],[10,11],[13,14],**kw)
        self.assertEqual(set(bad),set(r))
        self.assertTrue(all(v is None for v in bad.values()))
        # No chart-specific alias removal; compare actual vector duplicates, not arm count.
        self.assertLess(len({v.tobytes() for v in r.values()}),len(r))

    def test_next_phase_and_sequence(self):
        sky=lambda t:(0.,(10*t)%360.)
        f=next_syzygy(17,sky)
        self.assertAlmostEqual(f[0],18,places=6)
        self.assertEqual(f[1],"full")
        f=next_syzygy(19,sky)
        self.assertAlmostEqual(f[0],36,places=6)
        self.assertEqual(f[1],"new")
        roots=phase_sequence(1,50,sky)
        np.testing.assert_allclose([r[0] for r in roots],[0,18,36,54],atol=1e-7)
        self.assertEqual([r[1] for r in roots],["new","full","new","full"])

    def test_invalid_horizon(self):
        with self.assertRaises(ValueError):
            sampled_coordinates([-1,0],[0,1],anchor_sign=0,natal_luminary=0,
              year_clock="egyptian_365",month_direction=MONTHS[0],day_count=DAY_COUNT[0],
              intercalary=INTERCALARY[0],floor_mode=FLOORS[0])

if __name__=="__main__":unittest.main()
