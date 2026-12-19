import unittest
from fractions import Fraction as F
from tools.timing_tests.valens_critodemus_seuthos import *
from tools.timing_tests.valens_time_lords import PLANETS

class AdjacentTimingTests(unittest.TestCase):
    def test_critodemus_printed_example(self):
        self.assertEqual(monomoiria(6,6),"Mars")  # Libra sixth degree
        self.assertEqual([monomoiria(6,k) for k in range(1,7)],
                         ["Venus","Mercury","Moon","Saturn","Jupiter","Mars"])
        self.assertEqual(lunar_seed(185.5),"Mars")
        self.assertIsNone(lunar_seed(186))
        self.assertEqual(sum(CRITO_YEARS.values()),28)

    def test_critodemus_natal_rotation_and_clock(self):
        order=("Mars","Mercury","Moon","Saturn","Jupiter","Venus","Sun")
        for clock,y in YEAR_CLOCKS.items():
            self.assertEqual(critodemus_at(order,"Mars",0,clock=clock).end,5*y)
            self.assertEqual(critodemus_at(order,"Mars",5*y,clock=clock).ruler,"Mercury")
            self.assertEqual(critodemus_at(order,"Mars",28*y,clock=clock).ruler,"Mercury")
            for seed in PLANETS:
                p=list(critodemus_periods(order,seed,0,84*y,clock=clock))
                self.assertEqual(len(p),21)
                self.assertEqual(sum(x.end-x.start for x in p),84*y)
                self.assertTrue(all(a.end==b.start for a,b in zip(p,p[1:])))
        self.assertNotEqual(critodemus_at(order,"Mars",1800,clock="fixed_360").ruler,
                            critodemus_at(order,"Mars",1800,clock="julian_36525").ruler)

    def test_seuthos_anchor_conflicts_and_unknown(self):
        v=year_anchors(day_birth=True,luminary_angular=False,luminary_asc_mc=False,
                fortune_angular=True,moon_waxing=None,node_alone_angular=None)
        self.assertEqual(v["broad_angular_four_places"],"Fortune")
        self.assertEqual(v["narrow_asc_mc"],"ASC")
        v=year_anchors(day_birth=False,luminary_angular=True,luminary_asc_mc=True,
                fortune_angular=False,moon_waxing=False,node_alone_angular=True)
        self.assertEqual(v["narrow_asc_mc"],"Moon")
        self.assertEqual(v["night_waxing_gate"],"ASC")
        self.assertEqual(v["damaged_node_clause_sensitivity"],"Node")
        v=year_anchors(day_birth=False,luminary_angular=None,luminary_asc_mc=None,
                fortune_angular=True,moon_waxing=None,node_alone_angular=None)
        self.assertTrue(all(x is None for x in v.values()))

    def test_seuthos_date_coordinates(self):
        self.assertEqual(annual_sign(10,2),0)
        self.assertEqual(annual_sign(10,12),10)
        m=month_positions(2,29,31)
        self.assertEqual(m,{"current_minus_natal_arc_sign":2,"natal_minus_current_arc_sign":1,
                            "current_minus_natal_sign_count":3,"natal_minus_current_sign_count":1})
        q=day_positions(4,2,3,intercalary_days=0)
        self.assertEqual(q["remainder"],F(3,2))
        self.assertEqual((q["zero_based_floor"],q["inclusive_floor"]),(5,4))
        q=day_positions(4,2,3,intercalary_days=F(1,2))
        self.assertEqual(q["remainder"],2)
        self.assertEqual(hour_sign(10,F(3,2)),10)
        self.assertEqual(hour_sign(10,2),11)
        self.assertEqual(hour_sign(10,24),10)

if __name__=="__main__": unittest.main()
