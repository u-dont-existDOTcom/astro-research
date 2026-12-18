from fractions import Fraction as F
from pathlib import Path
import sys,unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from phaladeepika_nakshatra_nisarga import (
    angular_star, shifted_star, balance_options, Balance, BALANCE_POLICIES,
    shifted_periods, vim_children, nisarga_periods, natural_coincidences,
    VIM_YEARS, VIM_ORDER, SEED_OFFSETS, Period,
)
from bphs_kalachakra_time_balance import MoonCrossings, find_moon_crossings
from phaladeepika_solar_year import return_boundaries, project_age


class ShiftedStarTests(unittest.TestCase):
    def test_inclusive_offsets_all_27_stars(self):
        for n in range(27):
            for system,offset in SEED_OFFSETS.items():
                self.assertEqual(shifted_star(n,system),(n+offset)%27)
        self.assertEqual([shifted_star(26,s) for s in ("kshema","utpanna","adhana")],[2,3,6])
        b=Balance("full_first_period",F(1))
        self.assertEqual([shifted_periods(0,s,b,count=1)[0].lord for s in ("janma","kshema","utpanna","adhana")],
                         ["Ketu","Moon","Mars","Saturn"])

    def test_exact_boundaries_and_source_weights(self):
        self.assertEqual(sum(VIM_YEARS.values()),120)
        for n in range(27):
            self.assertEqual(angular_star(F(n*40,3)),(n,F(0)))
        self.assertEqual(angular_star(F(20)),(1,F(1,2)))

    def test_fixed_60_worked_example_and_measured_divisor(self):
        # Invented input with 20 ghatis remaining, 72 total, Punarvasu.
        c=MoonCrossings(F(1),F(90),F(2,15),F(4,3),F(9,10),F(11,10))
        a,b,l,f=balance_options(c)
        self.assertEqual(a.remaining_fraction,F(1,3))
        self.assertEqual(b.remaining_fraction,F(5,18))
        self.assertEqual(l.remaining_fraction,F(1,4))
        self.assertEqual(f.remaining_fraction,F(1))
        self.assertEqual(shifted_periods(6,"janma",a,count=1)[0].full_end,F(16,3))
        self.assertEqual(shifted_periods(6,"janma",b,count=1)[0].full_end,F(40,9))

    def test_fixed_divisor_overflow_is_not_clamped(self):
        c=MoonCrossings(F(0),F(1),F(-1,10),F(11,10),F(-1,10),F(1,4))
        a,b,_,_=balance_options(c)
        self.assertIsNone(a.remaining_fraction)
        self.assertIsNotNone(a.reason)
        self.assertEqual(b.remaining_fraction,F(11,12))
        with self.assertRaises(ValueError):shifted_periods(0,"janma",a,count=1)

    def test_moon_crossing_bridge_uniform(self):
        c=find_moon_crossings(lambda t:(4+float(F(40,3))*t)%360,0.)
        a,b,l,_=balance_options(c)
        self.assertAlmostEqual(float(a.remaining_fraction),float(l.remaining_fraction),places=6)
        self.assertAlmostEqual(float(b.remaining_fraction),float(l.remaining_fraction),places=6)

    def test_full_parent_subdivision_preserves_prebirth(self):
        for n in range(27):
            for sys in SEED_OFFSETS:
                r=shifted_periods(n,sys,Balance("angular_fraction",F(1,3)),count=10)
                self.assertEqual(len(r),10)
                self.assertEqual(r[0].visible_start,F(0))
                self.assertEqual(r[9].full_start-r[0].full_start,120)
                for p in r:
                    children=vim_children(p)
                    self.assertEqual(children[0].lord,p.lord)
                    self.assertEqual(children[0].full_start,p.full_start)
                    self.assertEqual(children[-1].full_end,p.full_end)
                    self.assertTrue(all(a.full_end==b.full_start for a,b in zip(children,children[1:])))
                    self.assertEqual(sum(q.full_end-q.full_start for q in children),p.full_end-p.full_start)
                self.assertTrue(any(q.visible_end is None for q in vim_children(r[0])))
        # 21.2 example: Venus MD/Sun AD = 1 year; Sun PD = 1/20 year.
        v=shifted_periods(1,"janma",Balance("full_first_period",F(1)),count=1)[0]
        ad=next(p for p in vim_children(v) if p.lord=="Sun")
        self.assertEqual(ad.full_end-ad.full_start,F(1))
        pd=vim_children(ad)[0]
        self.assertEqual((pd.full_end-pd.full_start)*360,18)

    def test_invalid_inputs(self):
        for n in (-1,27,True):
            with self.assertRaises(ValueError):shifted_star(n,"janma")
        for f in (F(0),F(2),True):
            with self.assertRaises(ValueError):shifted_periods(0,"janma",Balance("angular_fraction",f),count=2)
        with self.assertRaises(ValueError):shifted_periods(0,"janma",Balance("full_first_period",F(1,2)),count=1)


class NisargaTests(unittest.TestCase):
    def test_natural_period_axis(self):
        p=nisarga_periods()
        self.assertEqual([q.lord for q in p],["Moon","Mars","Mercury","Venus","Jupiter","Sun","Saturn"])
        self.assertEqual([q.full_start for q in p],[0,1,3,12,32,50,70])
        self.assertEqual([q.full_end for q in p],[1,3,12,32,50,70,120])
        with self.assertRaises(ValueError):vim_children(p[0])

    def test_same_lord_overlap_and_no_wrong_level(self):
        p=(Period("janma",(0,),"Moon",F(-1),F(1,2)),
           Period("janma",(1,),"Mars",F(1,2),F(2)),
           Period("janma",(2,),"Mercury",F(2),F(15)))
        self.assertEqual(natural_coincidences(p,level="major"),
                         (((0,),"Moon",F(0),F(1,2)),((1,),"Mars",F(1),F(2)),((2,),"Mercury",F(3),F(12))))
        with self.assertRaises(ValueError):natural_coincidences(p,level="subperiod")
        self.assertEqual(natural_coincidences((Period("janma",(0,),"Saturn",F(120),F(140)),),level="major"),())


class SolarReturnTests(unittest.TestCase):
    def test_uniform_solar_clock_wrap(self):
        t0=2451545.
        b=return_boundaries(lambda t:(355+(t-t0)*360/365.25)%360,t0,count=4)
        for i,v in enumerate(b):self.assertAlmostEqual(v,t0+i*365.25,places=6)
        self.assertAlmostEqual(project_age(F(3,2),b),t0+1.5*365.25,places=6)

    def test_nonuniform_years_are_not_fixed_clock(self):
        # Two invented years of unequal length, continuous forward longitude.
        def sun(t):
            if t<=360:return (10+t)%360
            return (10+360+(t-360)*360/370)%360
        b=return_boundaries(sun,0.,count=2)
        self.assertAlmostEqual(b[1],360,places=6)
        self.assertAlmostEqual(b[2],730,places=6)
        self.assertAlmostEqual(project_age(F(3,2),b),545,places=6)
        self.assertEqual(project_age(2,b),b[-1])

    def test_invalid_clock_fails_closed(self):
        for f in (lambda t:0.,lambda t:(-t)%360,lambda t:float("nan"),lambda t:(t/10)%360):
            with self.assertRaises(ValueError):return_boundaries(f,0.,count=1)
        with self.assertRaises(ValueError):project_age(2,[0,365])
        with self.assertRaises(ValueError):project_age(-1,[0,365])
        with self.assertRaises(ValueError):project_age(1,[0,0])


if __name__=="__main__":unittest.main()
