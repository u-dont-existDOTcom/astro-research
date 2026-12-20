import unittest
from fractions import Fraction as F
from datetime import datetime, timezone
import numpy as np
from tools.timing_tests import mansion as m


class MansionRules(unittest.TestCase):
    def test_mappings(self):
        self.assertEqual(len(set(m.roster())),72)
        self.assertEqual(set(m.NAMES),set(m.MAPS["sharma"]))
        self.assertEqual(set(m.NAMES)-set(m.MAPS["english_list"]),{"Chitra"})
        self.assertIsNone(m.group60("english_list","Chitra",0))
        self.assertEqual(m.group60("sharma","Chitra",0),("Moon",F(1,4)))
        self.assertEqual([m.group60(k,"Punarvasu",0)[0] for k in m.MAPS],["Sun","Jupiter"])
        self.assertEqual(m.group60("english_list","Mrigashira",F(1,2)),("Sun",F(5,8)))
        self.assertEqual(m.group60("sharma","Mrigashira",F(1,2)),("Sun",F(5,8)))

    def test_worked_balances(self):
        spent=F(1155,3992)
        lord,r=m.group60("sharma","Shatabhisha",spent)
        self.assertEqual(lord,"Rahu")
        self.assertEqual(72*r, 54+18*(1-spent))
        self.assertEqual(int(18*spent*30*60), 5*30*60+6*60+14)
        self.assertEqual(int(36*spent*30*60),10*30*60+12*60+28)
        name,e=m.time_unit(20,0,3616,1208,7300)
        self.assertEqual((name,e),("Uttara Ashadha",F(1208,2712)))
        planet,i,n=m.SLOTS[name]
        self.assertEqual((planet,i,n),("Saturn",1,4))
        self.assertEqual(120*m.share(n,i,e),60+30*(1-e))

    def test_boundaries(self):
        self.assertEqual(m.time_unit(20,0,4,3,19),("Abhijit",0))
        self.assertEqual(m.time_unit(21,4,19,4,0),("Abhijit",F(1,2)))
        self.assertEqual(m.time_unit(21,4,19,5,0),("Shravana",0))
        with self.assertRaises(ValueError):
            m.time_unit(21,4,19,5)
        with self.assertRaises(ValueError):
            m.share(3,3,0)

    def test_motion_and_rotation(self):
        for angle in (0.,6.,164.,271.,278.,281.,350.,359.99):
            _,_,cases=m.portions(100.,angle,lambda j:(angle+13*(j-100))%360)
            self.assertEqual(len(set(n for n,_ in cases.values())),1)
            np.testing.assert_allclose([float(x) for _,x in cases.values()],float(cases["arc_split_arc"][1]),atol=1e-11)
        _,_,z=m.portions(100.,276.62,lambda j:(276.62+13*(j-100)+.5*(j-100)**2)%360)
        self.assertEqual(z["time_split"][0],"Abhijit")
        self.assertEqual(z["arc_split_time"][0],"Uttara Ashadha")

    def test_hora_disagreement(self):
        # Monday shortly after sunrise. The first temporal hour belongs to the Moon.
        t=datetime(2001,1,1,6,20,tzinfo=timezone.utc)
        b=dict.fromkeys(m.HORIZONS,(0,F(1,2),1))
        flags=m.hora_flags(t,F(1,72),"Sun",b)
        self.assertTrue(flags["geometric_center/lagna_half"])
        self.assertFalse(flags["geometric_center/temporal_hour"])

    def test_missing_horizon_does_not_disable_other_rules(self):
        t=datetime(2001,1,1,6,20,tzinfo=timezone.utc)
        flags=dict.fromkeys(m.GATES,True)
        out,details=m.evaluate(dict(bdt=t,bj=100.),np.array([100.,200.]),
            dict(ASC=1.,Moon=178.,Sun=3.),lambda j:(178+13*(j-100))%360,
            dict.fromkeys(m.HORIZONS),flags,"Sun")
        self.assertEqual(set(out),set(m.roster()))
        self.assertTrue(details["sun_rising"])
        for k,v in out.items():
            self.assertEqual(v is None, "/thirty_six/" in k or "/english_list/" in k)
