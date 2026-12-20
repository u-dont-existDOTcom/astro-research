import unittest
from fractions import Fraction as F
import numpy as np
from tools.timing_tests import twilight as t


class Twilight(unittest.TestCase):
    equinox = (0, F(1,2), 1)

    def test_commentary_example(self):
        for scale in t.SCALES:
            tag, x = t.phase(F(9,240), self.equinox, scale)
            self.assertEqual((tag,x), ("khanda", F(29,4)))
            cycle = t.build_kaala_dasha(tag,float(x))
            self.assertAlmostEqual(cycle.periods[0].years*360, 696)
            self.assertAlmostEqual(cycle.total_years,87)

    def test_twilight_edges_include_left_only(self):
        for n,name,x in [(0,"khanda",5),(5,"purna",0),(25,"sudha",0),
                         (30,"sudha",5),(35,"mugdha",0),(55,"khanda",0),(59,"khanda",4)]:
            self.assertEqual(t.phase(F(n,60), self.equinox,"fixed_24min"),(name,x))
        with self.assertRaises(ValueError):
            t.phase(1,self.equinox,"seasonal_half")

    def test_long_short_days(self):
        b = (0, F(2,3), 1)
        self.assertEqual(t.phase(F(6,60),b,"seasonal_half"),("khanda",F(19,2)))
        self.assertEqual(t.phase(F(6,60),b,"fixed_24min"),("purna",1))
        self.assertIsNone(t.phase(F(1,12),(0,F(1,10),1),"fixed_24min"))
        self.assertEqual(t.phase(F(1,12),(0,F(1,10),1),"seasonal_half"),("sudha",0))

    def test_chakra_and_partial_support(self):
        brackets = dict.fromkeys(t.HORIZONS,(0,F(2,3),1))
        a,notes = t.evaluate(F(31,60),[0.,3600.,5000.],dict(ASC=0.,Mars=300.),brackets)
        self.assertEqual(len(a),72)
        self.assertEqual(set(a),set(t.roster()))
        self.assertEqual(notes["geometric_center/fixed_24min"]["kaala"],"beyond_printed_span")
        self.assertIsNone(a["twilight/kaala/geometric_center/fixed_24min/savana_360/benefic"])
        self.assertEqual(a["twilight/chakra_forward/geometric_center/fixed_24min/savana_360/malefic"].tolist(),[True,False,False])
        self.assertEqual(a["twilight/chakra_reverse/geometric_center/fixed_24min/savana_360/malefic"].tolist(),[True,True,True])
        self.assertEqual(notes["geometric_center/fixed_24min"]["first_sign"],10)

    def test_no_repetition_and_missing_horizon(self):
        for birth in (F(1,60), F(5,60)):
            b=dict.fromkeys(t.HORIZONS,self.equinox)
            b["apparent_center"]=None
            a,_=t.evaluate(birth,[0.,50000.],dict(ASC=2., Mars=62.),b)
            self.assertTrue(all(x is None for x in a.values()))
            y,_=t.evaluate(birth,[0.,1.],dict(ASC=2., Mars=62.),b)
            self.assertTrue(all(v is None for k,v in y.items() if "/apparent_center/" in k))
            self.assertTrue(any(v is not None for v in y.values()))

    def test_sun_center_between_two_other_crossings(self):
        # On an ordinary equatorial day, the refracted solar center rises
        # after the upper limb but before the geometric center.
        b=t.brackets(2451545.,0.,0.)
        self.assertLess(b["apparent_upper_limb"][0],b["apparent_center"][0])
        self.assertLess(b["apparent_center"][0],b["geometric_center"][0])
        self.assertGreater(b["apparent_upper_limb"][1],b["apparent_center"][1])
        self.assertGreater(b["apparent_center"][1],b["geometric_center"][1])
