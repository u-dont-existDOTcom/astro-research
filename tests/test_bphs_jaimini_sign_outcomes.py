"""Invented-chart regressions, not tests of actual life predictions."""
import sys
import unittest
from dataclasses import replace
from fractions import Fraction as F
from itertools import product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from bphs_jaimini_sign_outcomes import *
from bphs_jaimini_sign_outcomes import _flag
from jaimini_sign_periods import Rules,chara_schedules,subperiods

# Fully invented sign positions; Rahu/Ketu always opposite.
P=dict(zip(BODIES,(4,1,0,5,8,6,10,2,8)))
N={p:("benefic" if p in ("Moon","Mercury","Jupiter","Venus") else "malefic") for p in BODIES}
C=Chart(0,P,N,dict(enumerate(SIGN_LORDS)),{},"dual_ownership",{})
MAIN=dict(witness="grouped_english",quantifier="any_house",coordinate_reading="rao_alias",aspect_policy="rasi")
AD=dict(witness="grouped_english",reference="parent_sign",aspect_policy="rasi",topic_basis="raw_bav_majority_sensitivity")
JUS=dict(influence_policy="occupation",jupiter_policy="same_sign",aspect_policy="rasi")
RULES=Rules("odd_footed","odd_footed","exclusive","dual_strongest","exaltation_first","none","classical_only","fixed_twelve")


def byid(flags):
    return {f.rule:f for f in flags}


class OutcomeTests(unittest.TestCase):
    def test_reflection_coordinates_and_pada_exceptions(self):
        # Rao example: Sagittarius Lagna, Aries active -> Leo outside.
        c=replace(C,lagna=8,positions={**P,"Mars":1})
        a=coordinates(c,0,reading="rao_alias")
        self.assertEqual((a.dwara,a.bahya,a.paka,a.bhoga),(0,4,0,4))
        b=coordinates(c,0,reading="lord_raw_pada")
        self.assertEqual((b.dwara,b.bahya,b.paka,b.bhoga),(0,4,1,2))
        for s,ls in product(range(12),repeat=2):
            raw=pada(s,ls,reading="raw");adj=pada(s,ls,reading="bphs29_exceptions")
            self.assertEqual(raw,(2*ls-s)%12)
            self.assertNotIn(adj,(s,(s+6)%12))
            expected=(s+9)%12 if raw==s else (s+3)%12 if raw==(s+6)%12 else raw
            self.assertEqual(adj,expected)
        self.assertEqual(pada(0,3,reading="bphs29_exceptions"),3)
        self.assertEqual(pada(0,6,reading="bphs29_exceptions"),9)

    def test_v5_witness_disagreement_and_house_quantifier(self):
        p={**P,"Mars":2,"Rahu":0,"Ketu":6,"Mercury":11}
        c=replace(C,positions=p)
        a=byid(main_flags(c,0,**MAIN));b=byid(main_flags(c,0,**dict(MAIN,witness="els_literal_translation")))
        self.assertEqual(a["BPHS.50.5a"].status,"active")
        self.assertEqual(b["BPHS.50.5a"].status,"active")
        self.assertIn(Topic("conflict/enemies","favourable"),a["BPHS.50.5a"].topics)
        self.assertIn(Topic("wellbeing/distress","adverse"),b["BPHS.50.5a"].topics)
        all_=byid(main_flags(c,0,**dict(MAIN,quantifier="all_houses")))
        self.assertEqual(all_["BPHS.50.5a"].status,"inactive")

    def test_v6_mixed_nature_vs_either(self):
        c=replace(C,positions={**P,"Moon":10,"Saturn":9})
        a=byid(main_flags(c,0,**MAIN));b=byid(main_flags(c,0,**dict(MAIN,witness="els_literal_translation")))
        self.assertEqual(a["BPHS.50.6a"].status,"active")
        self.assertEqual(b["BPHS.50.6a"].status,"inactive")

    def test_paka_bhoga_specific_father_and_spouse_topics(self):
        # Active Aries, Mars in Taurus, raw Paka/Bhoga Taurus/Gemini.
        # Malefic in seventh from Aries (Libra) is not in seventh
        # from either Taurus or Gemini.
        p={**P,"Mars":1,"Sun":6,"Saturn":4,"Rahu":0,"Ketu":6}
        c=replace(C,positions=p)
        a=byid(main_flags(c,0,**MAIN))
        b=byid(main_flags(c,0,**dict(MAIN,coordinate_reading="lord_raw_pada")))
        self.assertEqual(a["BPHS.50.14.h7"].status,"active")
        self.assertEqual(b["BPHS.50.14.h7"].status,"inactive")
        self.assertIn(Topic("family/parent","adverse"),a["BPHS.50.15.h9"].topics)

    def test_jaimini_own_sign_and_jupiter_exemption(self):
        # Dwara Aries? with lagna Sagittarius outside Leo.
        # Mars in Aries is own, Sun in Leo is own. Raw both afflicted,
        # residual cleared. Then put non-own Saturn in Aries, Mars in Leo.
        c=replace(C,lagna=8,positions={**P,"Rahu":3,"Ketu":9})
        a=byid(jaimini_flags(c,0,**JUS))
        self.assertEqual(a["JUS.2.4.4.raw"].status,"active")
        self.assertEqual(a["JUS.2.4.5.exemption"].status,"active")
        self.assertEqual(a["JUS.2.4.4-5.residual"].status,"inactive")
        p={**c.positions,"Mars":4,"Saturn":0,"Jupiter":11}
        c=replace(c,positions=p)
        a=byid(jaimini_flags(c,0,**JUS))
        self.assertEqual(a["JUS.2.4.4-5.residual"].status,"active")
        c=replace(c,positions={**p,"Jupiter":0})
        a=byid(jaimini_flags(c,0,**JUS))
        self.assertEqual(a["JUS.2.4.4-5.residual"].status,"inactive")

    def test_missing_nature_strength_and_node_geometry(self):
        c=replace(C,natures={})
        self.assertIsNone(has_nature(c,0,"malefic"))
        self.assertFalse(has_nature(c,3,"malefic"))
        self.assertEqual(strength_modifier(c,0,witness=WITNESSES[0]),"unresolved")
        c=replace(c,strengths={"Mars":"weak"})
        self.assertEqual(strength_modifier(c,0,witness=WITNESSES[0]),"attenuated_unspecified")
        self.assertEqual(strength_modifier(c,0,witness=WITNESSES[1]),"reverse")
        for s in range(12):
            a=byid(main_flags(c,s,**dict(MAIN,witness=WITNESSES[1])))
            self.assertEqual(a["BPHS.50.60"].status,"inactive")
            self.assertTrue(a["BPHS.50.60"].diagnostic_only)

    def test_v65_target_set_changes(self):
        # Aries active, Jupiter only benefic in sixth (Virgo),
        # Mercury in its own sign Virgo supplies literal dignity arm.
        p={**P,"Moon":1,"Mercury":5,"Jupiter":5,"Venus":1,"Rahu":3,"Ketu":9}
        c=replace(C,positions=p)
        a=byid(main_flags(c,0,**MAIN));b=byid(main_flags(c,0,**dict(MAIN,witness=WITNESSES[1])))
        self.assertEqual(a["BPHS.50.65-66a"].status,"inactive")
        self.assertEqual(b["BPHS.50.65-66a"].status,"active")

    def test_antar_basis_and_unknown_bav(self):
        a=byid(antar_flags(C,0,6,**AD))
        self.assertEqual(a["BPHS.50.94.good"].status,"unresolved")
        self.assertEqual(a["BPHS.50.94.bad"].status,"unresolved")
        b=byid(antar_flags(C,0,6,**AD,bav_count=5))
        self.assertEqual(b["BPHS.50.94.good"].status,"active")
        self.assertEqual(b["BPHS.50.94.bad"].status,"inactive")
        self.assertIn(Topic("relationship/spouse","favourable"),b["BPHS.50.94.good"].topics)
        eq=byid(antar_flags(C,0,6,**AD,bav_count=4))
        self.assertEqual(eq["BPHS.50.94.good"].status,"inactive")
        self.assertEqual(eq["BPHS.50.94.bad"].status,"inactive")
        c=replace(C,positions={**P,"Mars":3})
        x=byid(antar_flags(c,0,6,**dict(AD,reference="parent_lord_sign"),bav_count=5))
        self.assertIn(Topic("property/land","favourable"),x["BPHS.50.94.good"].topics)

    def test_phase_binding_and_true_union(self):
        p=Period((0,),0,F(1,3),F(4,3),F(1),"Mars")
        f=(_flag("a",True,(0,),"W+",phase="early"),
           _flag("b",True,(0,),"W+",phase="early"),
           _flag("c",None,(0,),"W+",phase="late"),
           _flag("d",True,(0,),"W+",phase="entry"),
           _flag("e",True,(0,),"W+",diagnostic_only=True))
        a=bind_period(p,f,phase_policy="unbound")
        self.assertEqual(len(a),1)
        self.assertFalse(a[0].definite)
        self.assertEqual({x.rule for x in a[0].phase_unbound},{"a","b","c","d"})
        b=bind_period(p,f,phase_policy="equal_halves_sensitivity")
        self.assertEqual(len(b),2)
        self.assertEqual(b[0].end,F(5,6))
        self.assertEqual(exact_topic_exposure(b,"wealth/gain"),(F(1,2),F(1),F(1)))
        self.assertEqual({x.rule for x in b[1].phase_unbound},{"d"})
        self.assertEqual(bind_period(Period((0,),0,F(0),F(0),F(0)),f,phase_policy="unbound"),())

    def test_all_main_and_ad_arms(self):
        for s,w,q,r,a in product(range(12),WITNESSES,QUANTIFIERS,COORDINATES,ASPECT_POLICIES):
            f=main_flags(C,s,witness=w,quantifier=q,coordinate_reading=r,aspect_policy=a)
            self.assertEqual(len(f),len({x.rule for x in f}))
            self.assertTrue(all(x.status in ("active","inactive","unresolved") for x in f))
            self.assertFalse(any(t.domain.startswith(("health/","body/")) for x in f for t in x.topics))
        for p,s in product(range(12),repeat=2):
            f=antar_flags(C,p,s,**AD)
            self.assertEqual(len(f),len({x.rule for x in f}))

    def test_realization_binding_and_no_double_count(self):
        for sch in chara_schedules(0,P,RULES):
            c=replace(C,lords=lords_from_schedule(sch))
            for family,kwargs in (("bphs50",MAIN),("jaimini_dwara",JUS),("jaimini_general",{"reading":"lord_dignity"})):
                b=bind_cycle(sch,c,family=family,phase_policy="equal_halves_sensitivity",**kwargs)
                self.assertEqual(b[0].start,0)
                self.assertEqual(b[-1].end,sch.periods[-1].end)
                lo,hi,total=exact_topic_exposure(b,"wealth/gain")
                self.assertTrue(0<=lo<=hi<=total)
                self.assertTrue(all(set(x.definite)<=set(x.possible) for x in b))

    def test_general_and_boundary_not_full_period(self):
        a=jaimini_general_flags(C,0,reading="lord_dignity")
        self.assertEqual(a[0].status,"active")
        self.assertEqual(a[1].status,"inactive")
        p={**P,"Moon":1,"Venus":1}
        c=replace(C,positions=p)
        f=byid(boundary_flags(c,0,epoch="entry"))
        self.assertEqual(f["BPHS.50.52"].status,"active")
        b=bind_period(Period((0,),0,F(0),F(2),F(2)),f.values(),phase_policy="equal_halves_sensitivity")
        self.assertFalse(any(x.definite for x in b))
        self.assertTrue(any(x.phase_unbound for x in b))


if __name__=="__main__":unittest.main()
