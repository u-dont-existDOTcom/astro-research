from fractions import Fraction as F
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from phaladeepika_kalachakra import (assigned_sign,pada_order_periods,time_fraction,
                                    angular_fraction,FORWARD,REVERSE)
from bphs_kalachakra_source import ROWS,SIGN_YEARS


class PhaladeepikaTests(unittest.TestCase):
    def test_two_source_triads_and_full_zodiac(self):
        all_signs=[assigned_sign(n,p) for n in range(1,28) for p in range(1,5)]
        self.assertEqual(len(all_signs),108)
        self.assertEqual(all_signs,(list(FORWARD)+list(REVERSE))*4+list(FORWARD))
        self.assertEqual(assigned_sign(4,1),"Sc")
        self.assertEqual(assigned_sign(5,4),"Ar")
        self.assertEqual(assigned_sign(6,4),"Sg")

    def test_v10_is_not_bphs_row_balance(self):
        result=pada_order_periods(1,1,elapsed_fraction=F(1,2),count=4,wrap_policy="repeat_pada_cycle")
        self.assertEqual([p.sign for p in result],["Ar","Ta","Ge","Cn"])
        self.assertEqual(result[0].full_start,F(-7,2))
        self.assertEqual(result[0].visible_end,F(7,2))
        self.assertEqual([p.visible_end-p.visible_start for p in result],[F(7,2),F(16),F(9),F(21)])
        # BPHS would allocate half of the nine-sign 100-year row to elapsed age.
        self.assertEqual(sum(SIGN_YEARS[s] for s in ROWS["S1/1"]),100)
        self.assertNotEqual(result[0].full_start,F(-50))

    def test_reverse_triad_pada_order(self):
        result=pada_order_periods(4,3,elapsed_fraction=0,count=4,wrap_policy="repeat_pada_cycle")
        self.assertEqual([p.sign for p in result],["Vi","Le","Cn","Ge"])
        self.assertTrue(all(a.full_end==b.full_start for a,b in zip(result,result[1:])))

    def test_explicit_wrap_and_nonwrap(self):
        args=dict(elapsed_fraction=F(1,4),count=4)
        a=pada_order_periods(27,4,wrap_policy="stop_at_zodiac_end",**args)
        b=pada_order_periods(27,4,wrap_policy="repeat_pada_cycle",**args)
        self.assertEqual(len(a),1)
        self.assertEqual([p.sign for p in b],["Pi","Ar","Ta","Ge"])
        self.assertEqual([p.zodiac_wrap for p in b],[0,1,1,1])

    def test_all_108_seeds_and_exact_time_balance(self):
        for n in range(1,28):
            for p in range(1,5):
                f=time_fraction(F(2),F(5))
                r=pada_order_periods(n,p,elapsed_fraction=f,count=108,wrap_policy="repeat_pada_cycle")
                self.assertEqual(len(r),108)
                self.assertEqual(r[0].visible_end,F(3,5)*SIGN_YEARS[r[0].sign])
                self.assertTrue(all(x.visible_start<x.visible_end for x in r))
                self.assertTrue(all(a.visible_end==b.visible_start for a,b in zip(r,r[1:])))

    def test_angular_boundaries(self):
        for i in range(108):
            n,p,f=angular_fraction(F(10*i,3))
            self.assertEqual((n,p,f),(i//4+1,i%4+1,F(0)))
        self.assertEqual(angular_fraction(F(5,3)),(1,1,F(1,2)))

    def test_invalid_input(self):
        for a,b in ((-1,4),(4,4),(0,0)):
            with self.assertRaises(ValueError):time_fraction(a,b)
        with self.assertRaises(ValueError):angular_fraction(360)
        with self.assertRaises(ValueError):pada_order_periods(1,1,elapsed_fraction=1,count=2,wrap_policy="repeat_pada_cycle")


if __name__=="__main__":unittest.main()
