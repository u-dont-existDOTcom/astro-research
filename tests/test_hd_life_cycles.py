import unittest
import numpy as np
from tools.timing_tests import hd_life_cycles as h


class LifeCycleTests(unittest.TestCase):
    def test_categories_no_repeated_gates(self):
        pairs=[(1,2),(3,4),(5,6),(7,8),(8,9)]
        x=h.overlay({1,3,7,8},{2,3,4,5,6,8,10},{2,10},pairs)
        self.assertEqual(x,(1,1,1,2,1,1))
        self.assertEqual(h.overlay({1,2},{1,2},set(),pairs),(0,0,0,0,0,0))
        self.assertEqual(len(set(h.roster())),34)

    def test_design_is_arc(self):
        self.assertAlmostEqual(h.design_root(0.,lambda t:(t*.9+5)%360),-88/.9)
        self.assertAlmostEqual(h.design_root(0.,lambda t:(t*1.04+180)%360),-88/1.04)

    def test_retrograde_passes_and_sampling(self):
        def pos(t):
            return (350+t+5*np.sin((t-180)*np.pi/10+np.pi))%360,1-0.5*np.pi*np.cos((t-180)*np.pi/10)
        x=h.first_cycle_passes(0,180.,h.station_grid(-1,395,pos,4),pos)
        y=h.first_cycle_passes(0,180.,h.station_grid(-1,395,pos,1),pos)
        np.testing.assert_allclose(x,[175.,180.,185.],atol=1e-6)
        np.testing.assert_allclose(x,y,atol=1e-6)
        self.assertEqual(len(h.first_cycle_passes(0,360.,h.station_grid(-1,395,pos),pos)),3)

    def test_half_open_passes_and_no_coverage(self):
        e=np.array([0,1,2,3,4])
        self.assertEqual(h.pass_days([1.,3.,4.],e,"any").tolist(),[0,1,0,1])
        self.assertIsNone(h.pass_days([1.,3.,4.],e,"latest"))
        self.assertIsNone(h.pass_days([],e,"earliest"))

    def test_prior_design_and_personality(self):
        times=np.array([1.,250.,300.,365.25,390.])
        def sun(j):return (j/365.25*360)%360
        def gates(j):
            return ({1} if j<=1 else {2} if j<350 else {3},set())
        v=h.annual(0.,times,sun,gates,{1},[(1,2),(2,3)])
        self.assertEqual(v['hd_return/design_lead'].tolist(),[0,0,1,0,0])
        self.assertEqual(v['hd_return/asynchronous/personal'].tolist(),[0,0,1,1,1])
        self.assertEqual(v['hd_return/paired_solar/personal'].tolist(),[0,0,0,1,1])
