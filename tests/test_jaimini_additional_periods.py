"""Invented-input geometry and exact occurrence regressions."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from jaimini_additional_periods import (
    Order,TimedOrder,LagnadiSeed,NAVAMSA_DIRECTIONS,DRIG_DIRECTIONS,DRIG_GROUPS,
    navamsa_seed,navamsa_order,navamsa_nine_parts,drig_group,drig_order,
    kendradi_groups,kendradi_directions,kendradi_orders,kendradi_seeds,
    timed_order,lagnadi_seed,lagnadi_periods,lagnadi_seeds_from_crossings,
)
from jaimini_sign_periods import (
    BODIES,Period,Rules,STHIRA_YEARS,rasi_aspects,chara_schedules,project_days,
)

P=dict(zip(BODIES,(4,1,9,5,8,6,10,0,6)))
BASE=Rules("odd_footed","odd_footed","exclusive","dual_strongest",
           "exaltation_first","none","classical_only","fixed_twelve")


class AdditionalPeriodsTests(unittest.TestCase):
    def test_navamsa_source_seed_all_signs(self):
        self.assertEqual([navamsa_seed(s) for s in range(12)],
                         [0,6,2,10,4,11,6,0,8,4,10,5])
        for s,reading in product(range(12),NAVAMSA_DIRECTIONS):
            o=navamsa_order(s,progression=reading)
            self.assertEqual(o.seed,navamsa_seed(s))
            self.assertEqual(set(o.signs),set(range(12)))
            t=timed_order(o,duration_reading="nine_years")
            self.assertEqual(t.periods[-1].end,108)
            self.assertTrue(all(p.years==9 for p in t.periods))
            parts=navamsa_nine_parts(t.periods[5])
            self.assertEqual(parts[0],((5,0),45,46))
            self.assertEqual(parts[-1],((5,8),53,54))

    def test_navamsa_direction_ambiguity_not_hidden(self):
        # Cancer's eighth sign is Aquarius. Lagna parity and seed
        # parity disagree, so both declared sensitivities matter.
        a=navamsa_order(3,progression="lagna_ordinal_sensitivity")
        b=navamsa_order(3,progression="seed_ordinal_sensitivity")
        self.assertEqual(a.signs[:3],(10,9,8))
        self.assertEqual(b.signs[:3],(10,11,0))

    def test_drig_groups_and_worked_sequence(self):
        for seed,reading in product(range(12),DRIG_DIRECTIONS):
            o=drig_group(seed,direction_reading=reading)
            self.assertEqual(len(o),4)
            self.assertEqual(o[0],seed)
            self.assertEqual(set(o[1:]),{s for s in range(12) if rasi_aspects(seed,s)})
        a=drig_order(6,direction_reading="rao_textbook_odd_footed",group_reading="literal_9_10_11")
        self.assertEqual(a.signs,(2,5,8,11,3,1,10,7,4,0,9,6))
        self.assertEqual(drig_group(4,direction_reading="bphs187_ordinal"),(4,6,9,0))
        self.assertEqual(drig_group(5,direction_reading="rao2005_reversed_dual"),(5,8,11,2))
        self.assertEqual(drig_group(5,direction_reading="bphs187_ordinal"),(5,2,11,8))

    def test_drig_all_dual_ascendants_repeat_two_signs(self):
        for s,d in product(range(12),DRIG_DIRECTIONS):
            a=drig_order(s,direction_reading=d,group_reading="literal_9_10_11")
            b=drig_order(s,direction_reading=d,group_reading="rath_dual_repair")
            self.assertEqual(len(set(a.signs)),10 if s%3==2 else 12)
            self.assertEqual(len(set(b.signs)),12)
            self.assertEqual(len(a.repeated),2 if s%3==2 else 0)
            self.assertEqual(len(a.omitted),2 if s%3==2 else 0)
            self.assertEqual(a.signs[:4],b.signs[:4])
            self.assertEqual(a==b,False)  # explicit identity retains group arm
            if s%3!=2:self.assertEqual(a.signs,b.signs)

    def test_drig_repeat_occurrences_not_lost_in_timing(self):
        for lagna in range(12):
            sch=next(chara_schedules(lagna,P,BASE))
            for d,g in product(DRIG_DIRECTIONS,DRIG_GROUPS):
                order=drig_order(lagna,direction_reading=d,group_reading=g)
                for dur in ("sthira_like","chara_like"):
                    t=timed_order(order,duration_reading=dur,chara=sch)
                    self.assertEqual(tuple(p.sign for p in t.periods),order.signs)
                    self.assertEqual([p.path for p in t.periods],[(i,) for i in range(12)])
                    self.assertEqual(t.periods[0].start,0)
                    self.assertTrue(all(a.end==b.start for a,b in zip(t.periods,t.periods[1:])))
                    if dur=="sthira_like":
                        self.assertEqual(t.periods[-1].end,sum(STHIRA_YEARS[s%3] for s in order.signs))
                    else:self.assertEqual(t.periods[-1].end,sum(sch.durations[s].years for s in order.signs))

    def test_kendradi_source_group_examples(self):
        self.assertEqual(kendradi_groups(2,traversal=1),
                         ((2,5,8,11),(3,6,9,0),(4,7,10,1)))
        self.assertEqual(kendradi_groups(1,traversal=-1),
                         ((1,10,7,4),(0,9,6,3),(11,8,5,2)))
        for s,d in product(range(12),(-1,1)):
            g=kendradi_groups(s,traversal=d)
            self.assertEqual(set(sum(g,())),set(range(12)))

    def test_kendradi_exceptions_and_strength_ties(self):
        p={**P,"Saturn":1,"Rahu":7,"Ketu":1}
        self.assertEqual(kendradi_directions(1,1,p,exception_policy="rao_exceptions"),
                         (("saturn",1),("ketu",1)))
        p={**p,"Saturn":2,"Rahu":7,"Ketu":1}
        self.assertEqual(kendradi_directions(1,1,p,exception_policy="rao_exceptions"),(("ketu",1),))
        self.assertEqual(kendradi_directions(1,1,p,exception_policy="normal_only"),(("normal",-1),))
        ranks={s:s for s in range(12)}
        kw=dict(seed=0,reference="lagna",ordering="strength_order_seed_first",
                exception_policy="normal_only")
        a=list(kendradi_orders(0,P,strength_ranks=ranks,**kw))
        self.assertEqual(len(a),1)
        self.assertEqual(a[0].signs,(0,9,6,3,10,7,4,1,11,8,5,2))
        ranks.update({3:7,6:7,9:8})
        b=list(kendradi_orders(0,P,strength_ranks=ranks,**kw))
        self.assertEqual(len(b),2)
        self.assertEqual({o.signs[:4] for o in b},{(0,9,3,6),(0,9,6,3)})
        self.assertTrue(set(kendradi_seeds(0,P,modality_order="dual_strongest",strength_policy="occupancy_modality"))<={0,6})

    def test_kendradi_atmakaraka_reference_and_partition(self):
        sch=next(chara_schedules(0,P,BASE))
        o=next(kendradi_orders(0,P,seed=P["Jupiter"],reference="atmakaraka",atmakaraka="Jupiter",
                  ordering="house_order",exception_policy="normal_only"))
        self.assertEqual(o.signs[:4],(8,11,2,5))
        t=timed_order(o,duration_reading="chara_like",chara=sch)
        self.assertEqual(t.periods[-1].end,sch.periods[-1].end)
        with self.assertRaises(ValueError):
            list(kendradi_orders(0,P,seed=2,reference="lagna",ordering="house_order",exception_policy="normal_only"))
        with self.assertRaises(ValueError):
            timed_order(o,duration_reading="nine_years")

    def test_lagnadi_measured_vs_angular_crossing_bridge(self):
        from bphs_kalachakra_time_balance import MoonCrossings
        c=MoonCrossings(F(1,3),F(4),F(0),F(1),F(1,4),F(1,2))
        a,b=lagnadi_seeds_from_crossings(5,c)
        self.assertEqual(a.longitude,125)
        self.assertEqual(b.longitude,113)
        self.assertEqual(a.progress_basis,"measured_mansion_time")
        self.assertEqual(b.progress_basis,"angular_proxy")
        with self.assertRaises(ValueError):
            lagnadi_seeds_from_crossings(5,MoonCrossings(3,4,0,1,0,F(1,2)))

    def test_lagnadi_exact_wrap_and_partial_first_period(self):
        a=lagnadi_seed(350,F(1,24),progress_basis="measured_mansion_time")
        self.assertEqual((a.longitude,a.sign,a.elapsed_fraction),(5,0,F(1,6)))
        b=lagnadi_seed(25,F(1,24),progress_basis="angular_proxy")
        self.assertEqual((b.longitude,b.sign,b.elapsed_fraction),(40,1,F(1,3)))
        p=lagnadi_periods(b,{s:6 for s in range(12)})
        self.assertEqual((p[0].sign,p[0].start,p[0].end),(1,-2,4))
        self.assertEqual(p[1].sign,0)
        self.assertEqual(p[-1].end,70)
        self.assertEqual(project_days(p,clock="savana_360")[0][2:],(-720,1440))
        with self.assertRaises(ValueError):lagnadi_seed(0,1,progress_basis="angular_proxy")
        with self.assertRaises(ValueError):LagnadiSeed(F(29),1,F(0),"angular_proxy")
        with self.assertRaises(ValueError):lagnadi_periods(b,{s:0 for s in range(12)})


if __name__=="__main__":unittest.main()
