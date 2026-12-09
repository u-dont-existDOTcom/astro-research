"""Invented-coordinate regression tests for Phaladeepika source layers."""
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from phaladeepika_yoga import (
    PLANETS,MIN_RUPAS,DEEP_EXALTATION,relationship,relation_matrix,yoga_rules,
    yoga_pair_48,yoga_phases_54,rahu_association_39,
    strength_category,bhava_strength,combustion,navamsa_sign,dignity_arc,dignity_56_57,full_aspect_matrix,
)
from phaladeepika_gochara import (
    FAVOURABLE,VEDHA,EXEMPT,THIRD,relative_to_moon,favourable_house,
    vedha,decan_gate,topic_row,modifier_flags,latta_star,latta_hits,assess,
)
from phaladeepika_house_lords import Qualities
from phaladeepika_nakshatra_nisarga import VIM_ORDER,Balance,shifted_periods

SIGNS=dict(zip(VIM_ORDER,(0,1,2,3,4,5,6,7,8)))
ALL_FALSE={frozenset(p):False for p in combinations(VIM_ORDER,2)}
BASE=dict(dual_owner_note=True,conjunction_policy="cooccupation",
          trine_policy="five_nine",node53_reading="connected_sastri",
          node_relation_universe="seven_classical",pair49_reading="kapoor_good",
          natures={p:"benefic" for p in VIM_ORDER})
NEUTRAL=Qualities(False,False,False,False,False,False,False)


class StrengthTests(unittest.TestCase):
    def test_strength_exact_threshold_units_and_jupiter_witness(self):
        for witness,values in MIN_RUPAS.items():
            for p,m in values.items():
                self.assertEqual(strength_category(p,m,unit="rupa",witness=witness),"full")
                self.assertEqual(strength_category(p,m*60-1,unit="virupa",witness=witness),"weak")
                self.assertEqual(strength_category(p,m*60,unit="virupa",witness=witness),"full")
        self.assertEqual(strength_category("Jupiter",7,unit="rupa",witness="sastri_equal_to_sun"),"full")
        self.assertEqual(strength_category("Jupiter",7,unit="rupa",witness="kapoor_printed"),"weak")
        self.assertEqual(strength_category("Rahu",7,unit="rupa",witness="sastri_equal_to_sun"),"unknown")
        with self.assertRaises(ValueError):strength_category("Sun",7,unit="implicit",witness="kapoor_printed")
        self.assertEqual(bhava_strength(F(13,2),F(1,2),F(-1,4)),F(31,4))
        self.assertIsNone(bhava_strength(1,None,2))

    def test_combustion_wrap_motion_and_unknown(self):
        def c(p,l,s,r):return combustion(p,l,s,retrograde=r,convention="kapoor_note_inclusive")
        self.assertTrue(c("Mars",2,355,None))
        self.assertTrue(c("Mercury",13,0,False))
        self.assertFalse(c("Mercury",13,0,True))
        self.assertIsNone(c("Mercury",13,0,None))
        self.assertTrue(c("Venus",8,0,True))
        self.assertIsNone(c("Sun",0,0,False))
        self.assertIsNone(c("Ketu",1,0,False))

    def test_all_d9_boundaries_and_deep_dignity_arcs(self):
        for i in range(108):
            self.assertEqual(navamsa_sign(F(10*i,3)),i%12)
        for p,ex in DEEP_EXALTATION.items():
            for delta,label in ((0,"deep_exaltation"),(1,"descending"),(179,"descending"),
                                (180,"deep_debilitation"),(181,"ascending"),(359,"ascending")):
                self.assertEqual(dignity_arc(p,(ex+delta)%360),label)
        self.assertEqual(dignity_arc("Rahu",0),"unknown")
        r=dignity_56_57("Sun",200,rasi=Qualities(enemy=True),d9=Qualities(friendly=True),
                         auspicious_house=False,auspicious_d9=True,full_start=-2,full_end=8,middling_reading='kapoor_commentary_d9')
        self.assertEqual(r["arc"],"ascending")
        self.assertEqual(r["mixed"],"active")
        self.assertEqual(r["worst"],"active")
        self.assertEqual(r["middling"],"active")
        self.assertEqual(r["late_half"],(F(3),F(8)))


class YogaTests(unittest.TestCase):
    def test_five_relations_independent_and_symmetric(self):
        r=relationship("Mars","Venus",{"Mars":1,"Venus":0},mutual_aspect=False,angular_policy="whole_sign")
        self.assertTrue(r.exchange)
        self.assertFalse(r.cooccupation)
        self.assertTrue(r.related)
        r2=relationship("Venus","Mars",{"Mars":1,"Venus":0},mutual_aspect=False,angular_policy="whole_sign")
        self.assertEqual(r,r2)
        r=relationship("Mars","Venus",{"Mars":0,"Venus":1},mutual_aspect=None,angular_policy="whole_sign")
        self.assertIsNone(r.related)
        for a,b in product(range(12),repeat=2):
            r=relationship("Sun","Moon",{"Sun":a,"Moon":b},mutual_aspect=False,angular_policy="whole_sign")
            self.assertEqual(r.mutual_kendra,(a-b)%12 in (0,3,6,9))
            self.assertEqual(r.mutual_trikona,(a-b)%12 in (4,8))
        self.assertEqual(len(relation_matrix(SIGNS,aspects=ALL_FALSE,angular_policy="whole_sign")),36)

    def test_45_and_46_relationship_and_strength_are_separate(self):
        signs={**SIGNS,"Saturn":0,"Jupiter":0}
        r=relation_matrix(signs,aspects=ALL_FALSE,angular_policy="whole_sign")
        flags=yoga_rules(0,signs,{"Saturn":"unknown"},r,**BASE)
        pair=[x for x in flags if set(x.planets)=={"Saturn","Jupiter"}]
        self.assertTrue(any(x.verse=="20.45" and x.status=="active" for x in pair))
        self.assertTrue(any(x.verse=="20.46" and x.status=="unresolved" for x in pair))
        self.assertTrue(any(x.verse=="20.49" and x.status=="active" for x in pair))
        self.assertTrue(any(x.verse=="20.46" and x.status=="active" for x in
                            yoga_rules(0,signs,{"Saturn":"full"},r,**BASE) if set(x.planets)=={"Saturn","Jupiter"}))

    def test_aspect_arm_and_node_uncertainty(self):
        s={**SIGNS,"Mars":0,"Saturn":3,"Rahu":6,"Ketu":0}
        a=full_aspect_matrix(s,aspect_policy="seventh_only")
        b=full_aspect_matrix(s,aspect_policy="classical_special")
        # Mars->4th and Saturn->10th give mutual special aspects.
        self.assertFalse(a[frozenset(("Mars","Saturn"))])
        self.assertTrue(b[frozenset(("Mars","Saturn"))])
        self.assertIsNone(a[frozenset(("Rahu","Ketu"))])

    def test_49_unrelated_no_harm_not_positive(self):
        signs={**SIGNS,"Saturn":0,"Jupiter":1}
        r=relation_matrix(signs,aspects=ALL_FALSE,angular_policy="whole_sign")
        a=yoga_rules(0,signs,{},r,**dict(BASE,pair49_reading="sastri_no_harm"))
        pair=[x for x in a if set(x.planets)=={"Saturn","Jupiter"}]
        self.assertTrue(any(x.verse=="20.49.unrelated" and x.status=="active" and x.direction=="neutral" for x in pair))
        self.assertFalse(any(x.verse=="20.49.related" and x.status=="active" for x in pair))

    def test_47_dual_owner_is_commentary_not_self_relation(self):
        r=relation_matrix(SIGNS,aspects=ALL_FALSE,angular_policy="whole_sign")
        a=yoga_rules(1,SIGNS,{},r,**BASE)
        self.assertTrue(any(x.verse=="20.47.note" and x.planets==("Saturn",) for x in a))
        b=yoga_rules(1,SIGNS,{},r,**dict(BASE,dual_owner_note=False))
        self.assertFalse(any(x.verse=="20.47.note" for x in b))

    def test_53_connected_unconnected_universe(self):
        # Rahu in Venus-owned Taurus; all seven classical planets in
        # adjacent Aries, no exchange, square, trine or mutual aspect.
        signs={p:0 for p in PLANETS}|{"Rahu":1,"Ketu":7}
        r=relation_matrix(signs,aspects=ALL_FALSE,angular_policy="whole_sign")
        a=yoga_rules(1,signs,{},r,**dict(BASE,node53_reading="unconnected_kapoor"))
        self.assertEqual(next(x.status for x in a if x.verse=="20.53.unconnected" and x.planets==("Rahu",)),"active")
        b=yoga_rules(1,signs,{},r,**dict(BASE,node53_reading="unconnected_kapoor",node_relation_universe="all_nine"))
        self.assertEqual(next(x.status for x in b if x.verse=="20.53.unconnected" and x.planets==("Rahu",)),"inactive")
        signs["Mars"]=1
        r=relation_matrix(signs,aspects=ALL_FALSE,angular_policy="whole_sign")
        a=yoga_rules(1,signs,{},r,**BASE)
        self.assertTrue(any(x.verse=="20.53.connected" and x.planets==("Mars","Rahu") and x.status=="active" for x in a))
        self.assertEqual(yoga_pair_48("Jupiter","Saturn",parent_yogakaraka=True,child_malefic=True,related=None).status,"unresolved")

    def test_54_sequence_before_birth_not_restarted(self):
        parent=shifted_periods(0,"janma",Balance("angular_fraction",F(1,5)),count=1)[0]
        # Ketu is opening child; Venus next. Both may occur before age zero.
        k={p:False for p in VIM_ORDER};k["Ketu"]=True
        n={p:"malefic" for p in VIM_ORDER}
        rows=yoga_phases_54(parent,yogakaraka=True,natures=n,karaka_facts=k,
                            reading="base_karaka_then_malefic")
        self.assertIsNone(rows[0][1])
        self.assertEqual(rows[0][3],"active")
        self.assertTrue(all(x[4]=="active" for x in rows[1:]))
        self.assertEqual(rahu_association_39("Mars",{"Mars":1,"Rahu":1},association_policy="same_sign").status,"active")


class GocharaTests(unittest.TestCase):
    def test_complete_house_table_and_source_rows(self):
        for p in VIM_ORDER:
            for a,b in product(range(12),repeat=2):
                h=relative_to_moon(a,b)
                self.assertEqual(h,(b-a)%12+1)
                self.assertEqual(favourable_house(p,h),h in FAVOURABLE[p])
            if p not in ("Rahu","Ketu"):
                self.assertEqual(set(VEDHA[p]),FAVOURABLE[p])
            for h in range(1,13):
                r=topic_row(p,h,ketu_policy="unmapped")
                self.assertEqual((r.lord,r.house),(p,h))
        self.assertEqual(topic_row("Ketu",3,ketu_policy="unmapped").source,"unmapped")
        self.assertEqual(topic_row("Ketu",3,ketu_policy="rahu_analogy").topics,
                         topic_row("Rahu",3,ketu_policy="unmapped").topics)

    def test_all_vedha_pairs_block_exempt_and_unknown(self):
        args=dict(natal_moon_sign=0,table_policy="sastri_complete",
                  blocker_policy="seven_classical",node_policy="unmapped")
        for p,table in VEDHA.items():
            for h,v in table.items():
                signs={q:(v+1)%12 for q in PLANETS};signs[p]=h-1
                self.assertEqual(vedha(p,signs=signs,**args).status,"unblocked")
                for q in PLANETS:
                    if q==p:continue
                    a={**signs,q:v-1}
                    r=vedha(p,signs=a,**args)
                    self.assertEqual(r.status,"unblocked" if q in EXEMPT.get(p,set()) else "blocked")
                    if q not in EXEMPT.get(p,set()):
                        self.assertEqual(r.blockers,(q,))
                        self.assertEqual(vedha(p,signs={**a,q:None},**args).status,"unresolved")
        self.assertEqual(vedha("Rahu",signs={"Rahu":2},**args).source,"node_vedha_not_explicit")

    def test_omitted_printed_tables_and_node_blockers(self):
        args=dict(natal_moon_sign=0,table_policy="kapoor_literal_incomplete",
                  blocker_policy="seven_classical",node_policy="unmapped")
        for p in ("Venus","Mercury"):
            for h in FAVOURABLE[p]:
                self.assertEqual(vedha(p,signs={p:h-1},**args).source,"incomplete_printed_mapping")
        signs={p:0 for p in PLANETS}|{"Sun":2,"Rahu":8,"Ketu":2}
        args["table_policy"]="sastri_complete"
        self.assertEqual(vedha("Sun",signs=signs,**args).status,"unblocked")
        self.assertEqual(vedha("Sun",signs=signs,**dict(args,blocker_policy="all_nine")).blockers,("Rahu",))

    def test_thirds_no_motion_reversal_or_implicit_ketu(self):
        for p,wanted in THIRD.items():
            for i in range(36):
                lon=10*i
                self.assertEqual(decan_gate(p,lon,policy="26.25_third",ketu_policy="unmapped"),
                                 wanted is None or i%3==wanted)
        self.assertIsNone(decan_gate("Ketu",0,policy="26.25_third",ketu_policy="unmapped"))
        self.assertTrue(decan_gate("Ketu",0,policy="26.25_third",ketu_policy="rahu_analogy"))

    def test_30_32_conflicts_and_adverse_not_automatically_inverse(self):
        q=Qualities(own=True,combust=True)
        r=modifier_flags("Sun",3,q,benefic_aspect=False,malefic_aspect=True,enemy_aspect=False)
        self.assertEqual(r["26.30.cancel_favourable"],"active")
        self.assertEqual(r["26.31.full_favourable"],"active")
        self.assertEqual(r["26.32.cancel_favourable"],"active")
        self.assertEqual(r["26.32.aggravated_adverse"],"inactive")

    def test_latta_worked_examples_and_rahu_difference(self):
        for w in ("sastri_sanskrit_9","kapoor_printed_8"):
            self.assertEqual(latta_star("Sun",18,witness=w),2) # Mula -> Krittika
            self.assertEqual(latta_star("Venus",21,witness=w),17) # Shravana -> Jyeshtha
            self.assertIsNone(latta_star("Ketu",0,witness=w))
        self.assertEqual(latta_star("Rahu",8,witness="sastri_sanskrit_9"),0)
        self.assertEqual(latta_star("Rahu",8,witness="kapoor_printed_8"),1)
        self.assertEqual(latta_hits(2,{"Sun":18,"Venus":6,"Ketu":2},witness="sastri_sanskrit_9"),
                         {"Sun":True,"Venus":True,"Ketu":None})

    def test_integrated_positive_state_has_separate_components(self):
        args=dict(natal_moon_sign=0,table_policy="sastri_complete",blocker_policy="seven_classical",
                  node_policy="unmapped",phase_policy="26.25_third",ketu_policy="unmapped")
        l={p:0 for p in PLANETS}|{"Sun":65}
        a=assess("Sun",longitudes=l,**args)
        self.assertTrue(a.admitted_favourable)
        self.assertTrue(a.basic_favourable)
        self.assertFalse(assess("Sun",longitudes={**l,"Sun":75},**args).admitted_favourable)
        b=assess("Sun",longitudes={**l,"Mars":245},**args)
        self.assertEqual(b.obstruction.status,"blocked")
        self.assertFalse(b.admitted_favourable)


if __name__=="__main__":unittest.main()
