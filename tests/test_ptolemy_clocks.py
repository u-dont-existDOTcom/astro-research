import unittest
import numpy as np
from tools.timing_tests import ptolemy_clocks as p


class PtolemyClocks(unittest.TestCase):
    chart = dict(asc=355.,mc=258.,pts=dict(Sun=325.,Moon=30.),night=True,fortune=1.)

    def test_fortune_by_night(self):
        self.assertEqual(p.places(self.chart),dict(asc=11,fortune=2,moon=1,sun=10,mc=8))
        self.assertEqual(p.places(self.chart),p.places(dict(self.chart,night=False)))
        self.assertEqual(len(set(p.roster())),435)

    def test_two_ancient_day_readings(self):
        ages=np.array([0.,7/3,2.5,27.9,28.,29.99,30.])
        m,d=p.subdivisions(ages,ages,"nested","28_7thirds")
        self.assertEqual(m.tolist(),[0,0,0,0,1,1,1])
        self.assertEqual(d.tolist(),[0,1,1,11,0,0,0])
        for key,value in (("28_5halves",[0,0,1,11,0,0,0]),
                          ("30_5halves",[0,0,1,11,11,11,0])):
            self.assertEqual(p.subdivisions(ages,ages,"nested",key)[1].tolist(),value)

    def test_anniversary_and_residual(self):
        ages=np.array([336.,364.,365.,365.25,366.])
        y,e=p.years(ages,"mean_julian",None)
        self.assertEqual(y.tolist(),[0,0,0,1,1])
        m,d=p.subdivisions(ages,e,"nested","28_7thirds")
        self.assertEqual(m.tolist(),[12,13,13,0,0])
        m,d=p.subdivisions(ages,e,"birth_count","28_7thirds")
        self.assertEqual(m.tolist(),[12,13,13,13,13])
        self.assertEqual(d[-1],156)
        y,e=p.years(ages,"solar_return",[0,365.2,730])
        self.assertAlmostEqual(e[-1],.8)
        with self.assertRaises(ValueError):
            p.years(ages,"solar_return",[0,365.2])

    def test_tier_not_planet_count(self):
        sky = p.sky_signs({k:[330.,330.,330.] for k in p.MONTHLY} |
                          {"Jupiter":[0.,330.,0.],"Moon":[0.,0.,330.]})
        curves=p.curves(self.chart,[0.,1.,2.],sky,returns=[0,365.2])
        base="ptolemy/asc/mean_julian/nested/"
        self.assertEqual(curves[base+"month_28/occupation"].tolist(),[4,4,4])
        self.assertEqual(curves[base+"28_7thirds/two_scales"].tolist(),[False,True,True])
        self.assertEqual(curves[base+"28_7thirds/benefic"].tolist(),[True]*3)
        self.assertEqual(curves[base+"28_7thirds/moon_present"].tolist(),[False,False,True])
        self.assertTrue(all(v is not None for v in curves.values()))

    def test_support(self):
        sky=p.sky_signs({k:[0.,0.] for k in (*p.MONTHLY,"Moon","Jupiter")})
        self.assertTrue(all(v is None for v in p.curves(self.chart,[-1.,0.],sky).values()))
        out=p.curves(self.chart,[0.,1.],sky)
        self.assertEqual(sum(x is None for x in out.values()),145)
        with self.assertRaises(ValueError):
            p.curves(self.chart,[1.,0.],sky)
