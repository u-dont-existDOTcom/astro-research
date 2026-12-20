from fractions import Fraction as F
import numpy as np
import unittest
from tools.timing_tests.persian_firdaria import *

class TestFirdaria(unittest.TestCase):
    def test_major_orders_and_nodal_placement(self):
        day=("Sun","Venus","Mercury","Moon","Saturn","Jupiter","Mars","NN","SN")
        assert major_order(True,"nodes_last")==major_order(True,"nodes_after_mars")==day
        assert major_order(False,"nodes_last")==("Moon","Saturn","Jupiter","Mars","Sun","Venus","Mercury","NN","SN")
        assert major_order(False,"nodes_after_mars")==("Moon","Saturn","Jupiter","Mars","NN","SN","Sun","Venus","Mercury")

    def test_exact_period_partitions(self):
        for day in (True,False):
            for order in ORDERS:
                for clock in CLOCKS:
                    p=cycle(day,order,clock);y=CLOCKS[clock]
                    assert len(p)==51 and p[0].start==0 and p[-1].end==75*y
                    assert all(a.end==b.start for a,b in zip(p,p[1:]))
                    assert sum(a.major_entry for a in p)==9
                    assert all(a.end-a.start==YEARS[a.major]*y/7 for a in p if a.sub is not None)
                    assert all(a.major==a.sub for a in p if a.major_entry and a.sub is not None)
                    assert [a.end-a.start for a in p if a.sub is None]==[3*y,2*y]
                    assert cycle(day,order,clock,1)[0].start==p[-1].end
                    assert list(periods(day,order,clock,p[-1].end,p[-1].end+1))==[cycle(day,order,clock,1)[0]]

    def test_suborder_and_legacy_clock(self):
        y=CLOCKS["legacy_tropical_36524219"]
        p=cycle(True,"nodes_last","legacy_tropical_36524219")
        assert [a.sub for a in p[:7]]==["Sun","Venus","Mercury","Moon","Saturn","Jupiter","Mars"]
        assert p[1].start==10*y/7 and p[7].start==10*y
        assert p[-2].start==70*y and p[-1].start==73*y

    def test_nodal_boundaries_and_irregular_bin_integration(self):
        y=365
        e=np.array([39*y-0.5,39*y,39*y+0.5,39*y+2,42*y,44*y,44*y+1])
        r=chart_curves({},None,False,e)
        p="firdaria/nodes_after_mars/egyptian_365/"
        assert r[p+"node_fraction"].tolist()==[0,1,1,1,1,0]
        assert r[p+"all_state_entry"].tolist()==[0,1,0,0,1,1]
        assert r[p+"planetary_subperiod_entry"].tolist()==[0,0,0,0,0,1]
        assert r[p+"major_angular_occupation_fraction"] is None

    def test_geometry_support_and_day_duplicates(self):
        positions=dict(zip(SPHERES,[0,90,180,270,30,60,120]))
        e=np.array([0.,0.75,1.,1.25,10*365.25])
        r=chart_curves(positions,0.,True,e)
        assert list(r)==roster() and len(r)==84
        for clock in CLOCKS:
            for f in FEATURES:
                a=r[f"firdaria/nodes_last/{clock}/{f}"]
                b=r[f"firdaria/nodes_after_mars/{clock}/{f}"]
                assert np.array_equal(a,b)
        p="firdaria/nodes_last/julian_mean_36525/"
        assert r[p+"major_angular_occupation_fraction"][0]==1
        assert r[p+"major_angular_domicile_ruler_fraction"][0]==0
        assert r[p+"all_state_entry"][0]==0
        assert all(v is None for v in chart_curves(positions,0.,True,[-1.,0.,1.]).values())

    def test_legacy_schedule_parity(self):
        # Independent float replay of the unchanged techniques.firdaria loop.
        for day in (True,False):
            seq=major_order(day,"nodes_last")
            t=0.;expected=[]
            for _ in range(2):
                for lord in seq:
                    yrs=YEARS[lord]
                    if lord in SPHERES:
                        j=SPHERES.index(lord)
                        expected.extend((t+k*yrs*365.24219/7,lord,SPHERES[(j+k)%7]) for k in range(7))
                    else:
                        expected.append((t,lord,lord))
                    t+=yrs*365.24219
            actual=[(float(p.start),p.major,p.sub or p.major) for n in range(2)
                    for p in cycle(day,"nodes_last","legacy_tropical_36524219",n)]
            assert [(a,b) for _,a,b in actual]==[(a,b) for _,a,b in expected]
            np.testing.assert_allclose([x[0] for x in actual],[x[0] for x in expected],rtol=0,atol=1e-9)
