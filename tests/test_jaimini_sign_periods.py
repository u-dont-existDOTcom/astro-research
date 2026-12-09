"""Source-indexed sign-period tests using invented coordinates."""
import sys
import unittest
from dataclasses import replace
from fractions import Fraction as F
from itertools import product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from jaimini_sign_periods import *

BASE=Rules("odd_footed","odd_footed","exclusive","dual_strongest",
           "exaltation_first","none","classical_only","fixed_twelve")
P=dict(zip(BODIES,(4,1,9,5,8,6,10,0,6)))


class SignPeriodTests(unittest.TestCase):
    def test_two_direction_functions_and_counts(self):
        for parity,s,t in product(PARITIES,range(12),range(12)):
            d=1 if (s in {0,1,2,6,7,8} if parity=="odd_footed" else s%2==0) else -1
            x=(t-s)*d%12
            self.assertEqual(count_years(s,t,parity=parity,reading="exclusive"),x or 12)
            self.assertEqual(count_years(s,t,parity=parity,reading="inclusive"),x+1 if x else 12)
        self.assertEqual(chara_sequence(0,parity="odd_footed"),tuple(range(12)))
        self.assertEqual(chara_sequence(1,parity="odd_footed"),tuple((1-i)%12 for i in range(12)))
        self.assertNotEqual(direction(1,"odd_footed"),direction(1,"ordinal_odd"))

    def test_shapes_and_rasi_aspects(self):
        for s,d,shape in product(range(12),(-1,1),SUBPERIOD_SHAPES):
            self.assertEqual(set(sign_sequence(s,direction_=d,shape=shape)),set(range(12)))
        self.assertEqual(sign_sequence(1,direction_=1,shape="modality")[:4],(1,6,11,4))
        self.assertEqual(sign_sequence(2,direction_=1,shape="modality")[:5],(2,5,8,11,6))
        for a,b in product(range(12),repeat=2):
            self.assertEqual(rasi_aspects(a,b),rasi_aspects(b,a))
        self.assertTrue(rasi_aspects(0,4))
        self.assertFalse(rasi_aspects(0,1))
        self.assertTrue(rasi_aspects(2,5))

    def test_dual_home_external_and_colocated(self):
        for s,a,b in ((7,"Mars","Ketu"),(10,"Saturn","Rahu")):
            for sa,sb,decision,expected in (
                (s,s,"both_home",{a,b}),(s,2,"other_lord_outside",{b}),
                (2,s,"other_lord_outside",{a}),(2,2,"both_same_external_sign",{a,b})):
                p={**P,a:sa,b:sb}
                if b=="Ketu":p["Rahu"]=(sb+6)%12
                else:p["Ketu"]=(sb+6)%12
                v=duration_options(s,p,BASE)
                self.assertEqual({x.lord for x in v},expected)
                self.assertEqual({x.decision for x in v},{decision})
                if sa==sb==s:self.assertEqual({x.years for x in v},{12})

    def test_exaltation_order_changes_co_lord(self):
        p={**P,"Mars":9,"Ketu":2,"Rahu":8,"Sun":2,"Moon":2}
        a=duration_options(7,p,BASE)
        b=duration_options(7,p,replace(BASE,co_lord_order="exaltation_after_strength"))
        self.assertEqual({x.lord for x in a},{"Mars"})
        self.assertEqual({x.lord for x in b},{"Ketu"})

    def test_modality_comparator_changes_tie(self):
        p=dict(zip(BODIES,(0,1,2,4,5,6,10,7,1)))
        # Mars in dual, Ketu in fixed with one companion (Moon).
        p["Sun"]=2
        a=duration_options(7,p,replace(BASE,co_lord_order="no_exaltation_test"))
        b=duration_options(7,p,replace(BASE,co_lord_order="no_exaltation_test",modality_order="movable_strongest"))
        self.assertEqual({x.lord for x in a},{"Mars"})
        self.assertEqual({x.lord for x in b},{"Ketu"})

    def test_adjustments_and_zero_retained(self):
        # Exalted Sun occupying Aries affects the timed-sign arm but
        # not the Mars-lord arm.
        p={**P,"Sun":0,"Mars":1}
        a=duration_options(0,p,replace(BASE,adjustment="literal"))[0]
        b=duration_options(0,p,replace(BASE,adjustment="literal",adjustment_basis="timed_sign_occupants"))[0]
        self.assertEqual((a.years,b.years),(1,2))
        p={**P,"Venus":5}
        r=replace(BASE,adjustment="literal")
        self.assertEqual(duration_options(1,p,r)[0].years,3)
        self.assertEqual(duration_options(6,p,r)[0].years,10)
        # Unresolved node dignity is an uncertainty arm, not a claimed
        # exaltation/debilitation placement. One-step count can reach zero.
        p={**P,"Mars":7,"Ketu":8,"Rahu":2}
        r=replace(BASE,adjustment="literal",node_dignity="nodes_unresolved")
        self.assertEqual({d.years for d in duration_options(7,p,r)},{0,1,2})
        self.assertEqual({d.years for d in duration_options(7,p,replace(r,adjustment="clamp_1_12"))},{1,2})
        parent=Period((0,),0,F(0),F(0),F(0))
        self.assertTrue(all(x.zero_duration for x in subperiods(parent,range(12),[1]*12,policy="equal_twelfths")))
        # Verify literal/clamp across all classical timed signs and destinations.
        for s in range(12):
            for t in range(12):
                lord=SIGN_LORDS[s]
                q={**P,lord:t}
                r=replace(BASE,lordship="classical_only",adjustment="literal",same_sign_policy="adjust_chosen_lord",count_reading="inclusive")
                v=duration_options(s,q,r)[0]
                c=duration_options(s,q,replace(r,adjustment="clamp_1_12"))[0]
                self.assertEqual(c.years,min(12,max(1,v.years)))

    def test_narayana_distinct_dual_progression_examples_and_exceptions(self):
        p={**P,"Saturn":0,"Ketu":1,"Rahu":7}
        self.assertEqual(narayana_sequence(7,p,exception_policy="normal_only")[0][1],
                         (7,2,9,4,11,6,1,8,3,10,5,0))
        self.assertEqual(narayana_sequence(11,p,exception_policy="normal_only")[0][1],
                         (11,3,7,8,0,4,5,9,1,2,6,10))
        p={**p,"Saturn":11,"Ketu":11,"Rahu":5}
        seq=dict(narayana_sequence(11,p,exception_policy="rao_exceptions"))
        self.assertEqual(set(seq),{"saturn","ketu"})
        self.assertEqual(seq["saturn"][:3],(11,0,1))
        self.assertEqual(seq["ketu"][:3],(11,7,3))

    def test_strength_ties_and_owner_override(self):
        p={**P,"Mars":0,"Venus":6,"Moon":6,"Mercury":6}
        self.assertEqual(strongest_signs((0,6),p,modality_order="dual_strongest"),(6,))
        p["Venus"]=1
        self.assertEqual(strongest_signs((0,6),p,modality_order="dual_strongest",policy="venkatesha_classical_owner_override"),(0,))

    def test_all_exact_partitions_and_family_seeds(self):
        for s in range(12):
            for sch in chara_schedules(s,P,BASE):
                self.assertEqual(sch.periods[0].sign,s)
                self.assertEqual(sum(x.years for x in sch.periods),sch.periods[-1].end)
                w=[d.years for d in sch.durations]
                for parent in sch.periods:
                    for policy in ("equal_twelfths","normalized_proportional"):
                        c=subperiods(parent,rao_antar_order(s,parent.sign,origin="parent",orientation="odd_forward"),w,policy=policy)
                        self.assertEqual(c[0].start,parent.start)
                        self.assertEqual(c[-1].end,parent.end)
                        self.assertEqual(sum(x.years for x in c),parent.years)
                a=sign_family_periods("sthira",s,seed=s,parity="ordinal_odd",brahma_sign=s)
                self.assertEqual(a[-1].end,96)
                b=sign_family_periods("yogardha",s,seed=s,parity="ordinal_odd",durations=w)
                self.assertEqual(b[-1].end,(sum(w)+96)/2)
                c=sign_family_periods("trikona",s,seed=(s+4)%12,parity="ordinal_odd",durations=w)
                self.assertEqual(c[-1].end,sum(w))

    def test_rao_antar_seed_lord_and_complement(self):
        p={**P,"Moon":1,"Saturn":4,"Ketu":3,"Rahu":9}
        choices=narayana_antar_orders(9,p,BASE,selected_seed=3,exception_policy="normal_only")
        self.assertEqual(choices,(("Moon","normal",tuple((1-i)%12 for i in range(12))),))
        choices=narayana_antar_orders(9,p,BASE,selected_seed=3,exception_policy="rao_exceptions")
        self.assertEqual(choices,(("Moon","ketu",tuple((1+i)%12 for i in range(12))),))
        for _,sch in narayana_schedules(0,p,BASE,seed=0,exception_policy="rao_exceptions"):
            second=narayana_second_cycle(sch)
            self.assertEqual(second[0].start,sch.periods[-1].end)
            self.assertEqual(second[-1].end,144)
            for x,y in zip(sch.periods,second):
                self.assertEqual(x.sign,y.sign)
                self.assertEqual(x.years+y.years,12)

    def test_144_diagnostic_not_silently_normalized(self):
        w=range(1,13)
        self.assertEqual(sum(proportional_weights(10,w,policy="normalized_proportional")),10)
        self.assertEqual(sum(proportional_weights(10,w,policy="fixed_144_diagnostic")),F(65,12))
        self.assertEqual(sum(proportional_weights(10,[12]*12,policy="fixed_144_diagnostic")),10)
        with self.assertRaises(ValueError):
            subperiods(Period((0,),0,F(0),F(10),F(10)),range(12),w,policy="fixed_144_diagnostic")

    def test_subperiod_antipode_ties_and_exact_days(self):
        p={**P,"Sun":0,"Mars":6,"Venus":3,"Jupiter":4,"Ketu":3,"Rahu":9}
        # explicit selection may tie: do not drop candidates
        choices=list(bphs_antar_orders(2,p,strength_modality="dual_strongest",parity="ordinal_odd",reference="parent_sign",shape="modality"))
        self.assertEqual({s for s,_ in choices},{2,8})
        a=Period((0,),2,F(1,3),F(2,3),F(1,3))
        self.assertEqual(project_days([a],clock="savana_360")[0][2:],(120,240))
        with self.assertRaises(ValueError):duration_options(7,{**P,"Ketu":5},BASE)


if __name__=="__main__":unittest.main()
