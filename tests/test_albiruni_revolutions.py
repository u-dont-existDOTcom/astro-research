import unittest
from fractions import Fraction as F
from tools.timing_tests.albiruni_revolutions import *

class TestAlbiruniRevolutions(unittest.TestCase):
    def test_printed_residual(self):
        self.assertEqual(YEAR_FROM_PRINTED_MONTH,F(365)+F(3,1440))
        self.assertEqual(MONTH_PRINTED-13*SUB_PRINTED,F(1,1440))
        ms=months(5,0,"printed_last_sub_reconciled")
        ps=subperiods(ms[0],"printed_last_sub_reconciled")
        self.assertEqual(ps[-1].end-ps[-1].start,SUB_PRINTED+F(1,1440))
        self.assertEqual(ps[0].sign,ps[-1].sign)
    def test_distinct_sphere_and_sign_lords(self):
        # Aries -> Mars in first year, Sun in second sphere year;
        # second sign Taurus has Venus as its own sign ruler.
        c=coordinates(0,F(365),"egyptian_365_equal",origin="week_sign",direction="backward",birth_hour_lord="Moon")
        self.assertEqual(c["asc_sphere_year_lord"],"Sun")
        self.assertEqual(c["year"].lord,"Venus")
        self.assertEqual(c["hour_sphere_year_lord"],"Saturn")
    def test_nested_contiguity_and_first_last(self):
        for clock in CLOCKS:
            r=(0,F(366),F(731)) if clock=="external_return_equal" else None
            for n in (0,1):
                y=annual_sign(11,n,clock,r);ms=months(11,n,clock,r)
                self.assertEqual((ms[0].start,ms[-1].end),(y.start,y.end))
                self.assertEqual(ms[0].sign,ms[-1].sign)
                self.assertTrue(all(a.end==b.start for a,b in zip(ms,ms[1:])))
                for m in ms:
                    ps=subperiods(m,clock)
                    self.assertEqual((ps[0].start,ps[-1].end),(m.start,m.end))
                    self.assertTrue(all(a.end==b.start for a,b in zip(ps,ps[1:])))
    def test_daily_direction_and_origin(self):
        self.assertEqual(week_day(0,9,origin="week_sign",direction="backward"),(1,11))
        self.assertEqual(week_day(0,9,origin="week_sign",direction="forward"),(1,3))
        self.assertEqual(week_day(0,9,origin="radix",direction="backward"),(1,10))
        self.assertEqual(week_day(0,9,origin="radix",direction="forward"),(1,2))
        self.assertEqual(week_day(11,F(14),origin="week_sign",direction="backward"),(1,1))
    def test_boundary_and_missing_hour(self):
        m=months(4,0,"julian_36525_equal")[1]
        c=coordinates(4,m.start,"julian_36525_equal",origin="radix",direction="forward")
        self.assertEqual(c["month"],m)
        self.assertIsNone(c["hour_sphere_year_lord"])
        self.assertEqual(c["subperiod"].start,m.start)
        with self.assertRaises(ValueError):
            coordinates(4,10,"external_return_equal",origin="radix",direction="forward",returns=(0,10))
        with self.assertRaises(ValueError):
            coordinates(4,10,"external_return_equal",origin="radix",direction="forward",returns=(0,20,18))

    def test_return_roots_and_sampled_parity(self):
        import numpy as np
        # Synthetic uniform Sun, 365.25-day orbit.
        rr=solar_return_offsets(1000.,900.,lambda j:((j-1000.)*360/365.25+23)%360)
        self.assertEqual(len(rr),4)
        np.testing.assert_allclose([float(x) for x in rr],[0,365.25,730.5,1095.75],rtol=0,atol=1e-8)
        t=[F(1,3),F(9,2),F(27,2),F(159,5),F(367,2),F(401),F(801)]
        curves=sampled_curves(25,[float(x) for x in t],returns=rr)
        self.assertEqual(len(curves),42)
        self.assertEqual(set(curves),set(sampled_roster()))
        for clock in CLOCKS:
            for j,x in enumerate(t):
                c=coordinates(0,x,clock,origin="radix",direction="forward",
                              returns=rr if clock=="external_return_equal" else None)
                actors=[c["asc_sphere_year_lord"],c["year"].lord,c["month"].lord,c["subperiod"].lord]
                for layer,actor in zip(LAYERS,actors):
                    for which,members in CLASSES.items():
                        self.assertEqual(curves[f"albiruni/{clock}/{layer}/{which}"][j],actor in members)
        missing=sampled_curves(25,[1,2],returns=None)
        self.assertEqual(sum(v is None for v in missing.values()),8)
        with self.assertRaises(ValueError):
            solar_return_offsets(1000,900,lambda j:23.)
