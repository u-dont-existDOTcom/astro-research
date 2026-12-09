"""Source-coordinate, tri-state and time-axis checks with invented inputs."""
from dataclasses import replace
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys,unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from phaladeepika_house_lords import (
    WITNESSES,GATES,Qualities,NatalLord,house_owners,owned_houses,
    placement_gates,house_rules,bind_major_periods,tri_and,tri_or,tri_not,
    functional_lord_flags,manifestation_gate,kendra_trikona_pair_42,
)
from phaladeepika_nakshatra_nisarga import (
    VIM_ORDER,Period,Balance,shifted_periods,
)
from phaladeepika_transit_gates import (
    HOUSE_TOPICS,relative_topic,adverse_pair_23,ordinal_flags_24,
    adverse_pair_28,natal_special_25_27,rising_class,phase_window_33,
    TransitInputs,TransitSegment,transit_flags,gate_interval,sripati_flags_59_62,
)

KNOWN_NEUTRAL=Qualities(False,False,False,False,False,False,False)
OWN=replace(KNOWN_NEUTRAL,own=True)
ENEMY=replace(KNOWN_NEUTRAL,enemy=True)
EXALTED=replace(KNOWN_NEUTRAL,exalted=True)
UNKNOWN=Qualities()
CONFIG=dict(bad35_reading="natal_any_bad",moon_reference="natal_parent",trine_reading="five_nine")


def by_id(rows):
    return {r.identifier:r for r in rows}


def fixture(**kw):
    f=TransitInputs(lagna=0,parent="Mars",child="Venus",
                    parent_natal=NatalLord(0,"full",OWN),
                    parent_transit_sign=4,parent_transit_quality=OWN,
                    child_transit_quality=KNOWN_NEUTRAL,moon_sign=2,
                    moon_relative_parent=KNOWN_NEUTRAL,
                    sun_relative_child=KNOWN_NEUTRAL,jupiter_relative_child=KNOWN_NEUTRAL,
                    child_favourable=False,child_adverse=False)
    return replace(f,**kw)


class HouseLordTests(unittest.TestCase):
    def test_twelve_owners_and_24_rows_for_all_ascendants(self):
        for lagna in range(12):
            owners=house_owners(lagna)
            self.assertEqual(set(owners),set(range(1,13)))
            self.assertEqual(sorted(h for p in VIM_ORDER for h in owned_houses(lagna,p)),list(range(1,13)))
            self.assertEqual(owned_houses(lagna,"Rahu"),())
            self.assertEqual(owned_houses(lagna,"Ketu"),())
            for witness,gate in product(WITNESSES,GATES):
                rows=house_rules(lagna,{}, {},witness=witness,gate=gate)
                self.assertEqual(len(rows),24)
                self.assertEqual(len({r.identifier for r in rows}),24)
                self.assertEqual({r.status for r in rows},{"unresolved"})
                self.assertTrue(all(r.lord==owners[r.house] for r in rows))
                self.assertEqual({r.identifier for r in rows if r.direction=="favourable"},
                                 {f"20.{n}" for n in range(2,14)})

    def test_three_valued_logic_rejects_fake_booleans(self):
        self.assertIsNone(tri_and(True,None))
        self.assertFalse(tri_and(None,False))
        self.assertTrue(tri_or(None,True))
        self.assertIsNone(tri_not(None))
        with self.assertRaises(ValueError):tri_or(True,1)

    def test_placement_gates_are_not_complements(self):
        n=NatalLord(0,"full",replace(OWN,combust=True))
        self.assertEqual(placement_gates(n,0,"sastri_disjunctive"),(True,True))
        self.assertEqual(placement_gates(NatalLord(0,"full",KNOWN_NEUTRAL),0,GATES[0]),(True,False))
        self.assertEqual(placement_gates(NatalLord(0,"full",KNOWN_NEUTRAL),0,GATES[1]),(False,False))
        self.assertEqual(placement_gates(NatalLord(5,"full",OWN),0,GATES[0]),(True,True))
        self.assertEqual(placement_gates(NatalLord(5,"full",OWN),0,GATES[1]),(False,True))

    def test_source_local_strength_and_family_topic_difference(self):
        n={"Mercury":NatalLord(2,"full",OWN),"Moon":NatalLord(3,"full",OWN)}
        a=by_id(house_rules(0,n,{},witness=WITNESSES[0],gate=GATES[0]))
        b=by_id(house_rules(0,n,{},witness=WITNESSES[1],gate=GATES[0]))
        self.assertEqual(a["20.4"].status,"active")
        self.assertEqual(b["20.4"].status,"unresolved")
        self.assertIn("relationship/women",{t.domain for t in a["20.5"].topics})
        self.assertIn("relationship/spouse",{t.domain for t in b["20.5"].topics})
        self.assertNotIn("relationship/spouse",{t.domain for t in a["20.5"].topics})
        self.assertEqual(by_id(house_rules(0,n,{3:"full"},witness=WITNESSES[1],gate=GATES[0]))["20.4"].status,"active")

    def test_binding_retains_two_houses_and_conflicting_rows(self):
        n={"Mars":NatalLord(0,"full",replace(OWN,combust=True))}
        r=house_rules(0,n,{1:"full"},witness=WITNESSES[0],gate=GATES[0])
        p=shifted_periods(4,"janma",Balance("angular_fraction",F(1,2)),count=2)
        self.assertEqual(p[0].lord,"Mars")
        b=bind_major_periods(p,r)
        self.assertEqual(b[0].start,0)
        self.assertEqual(b[0].end,F(7,2))
        self.assertEqual({x.house for x in b[0].active+b[0].inactive+b[0].unresolved},{1,8})
        self.assertEqual({x.identifier for x in b[0].active},
                         {"20.2","20.15a","20.9"})
        self.assertFalse(b[1].active+b[1].inactive+b[1].unresolved) # Rahu

    def test_41_keeps_conflicts_43_44_require_explicit_relations(self):
        f=dict(functional_lord_flags(1,"Saturn",nature="benefic"))
        self.assertEqual(f["20.41.kendra"],"adverse")
        self.assertEqual(f["20.41.trikona"],"favourable")
        self.assertEqual(manifestation_gate("Mars","Mars",related=True,similarly_placed=True),"inactive")
        self.assertEqual(manifestation_gate("Mars","Venus",related=None,similarly_placed=False),"unresolved")
        self.assertEqual(manifestation_gate("Mars","Venus",related=False,similarly_placed=True),"active")

    def test_42_mutual_order_and_placement_ambiguity(self):
        # Taurus: Saturn owns both 9 and 10, Sun owns 4.
        n={"Saturn":NatalLord(1),"Sun":NatalLord(5)}
        for parent,child in (("Saturn","Sun"),("Sun","Saturn")):
            self.assertEqual(kendra_trikona_pair_42(1,parent,child,n,reading="both_placements"),"active")
        n["Sun"]=NatalLord(2)
        self.assertEqual(kendra_trikona_pair_42(1,"Sun","Saturn",n,reading="either_placement"),"active")
        self.assertEqual(kendra_trikona_pair_42(1,"Sun","Saturn",n,reading="both_placements"),"inactive")
        self.assertEqual(kendra_trikona_pair_42(1,"Saturn","Saturn",n,reading="either_placement"),"inactive")


class SourceGateTests(unittest.TestCase):
    def test_relative_topics_distinct_from_lagna_and_bphs(self):
        self.assertIn("family/parent",HOUSE_TOPICS[9])
        self.assertNotIn("family/parent",HOUSE_TOPICS[10])
        for a,b in product(range(12),repeat=2):
            good,bad=relative_topic(a,b)
            h=(b-a)%12+1
            self.assertEqual(good.house,h)
            self.assertEqual(good.topics,HOUSE_TOPICS[h])
            self.assertEqual(bad.status,"active" if h in (6,8,12) else "inactive")
        self.assertEqual(relative_topic(None,0)[0].status,"unresolved")

    def test_23_all_star_offsets_use_janma_not_shifted_seed(self):
        for n in range(27):
            targets={VIM_ORDER[(n+k)%9] for k in (2,4,6)}|{"Mars"} # Aries and Scorpio
            for lord in VIM_ORDER:
                r=adverse_pair_23("Saturn",lord,natal_star=n,moon_sign=0,parent_malefic=True)
                self.assertEqual(r.status,"active" if lord in targets else "inactive")
        self.assertEqual(adverse_pair_23("Saturn","Mars",natal_star=0,moon_sign=0,parent_malefic=None).status,"unresolved")

    def test_24_not_modulo_cycle(self):
        p=shifted_periods(4,"janma",Balance("full_first_period",F(1)),count=15)
        self.assertEqual(p[3].lord,"Saturn")
        self.assertEqual(ordinal_flags_24(p[3],lagna=0,end_of_sign=None)[0].status,"active")
        self.assertEqual(ordinal_flags_24(p[12],lagna=0,end_of_sign=None)[0].status,"inactive")

    def test_28_sixth_occupancy_is_explicit_sensitivity(self):
        x=dict(child_enemy_of_parent=False,child_enemy_of_lagna_lord=False,
               child_enemy_sign=False,child_house=6)
        self.assertEqual(adverse_pair_28(**x,reading="literal_enemy_sign").status,"inactive")
        self.assertEqual(adverse_pair_28(**x,reading="kapoor_includes_sixth").status,"active")
        x["child_enemy_of_parent"]=None
        self.assertEqual(adverse_pair_28(**x,reading="literal_enemy_sign").status,"unresolved")

    def test_25_27_conflicting_special_conditions(self):
        mars=by_id(natal_special_25_27("Mars",0,NatalLord(9,"full",EXALTED),
                                       upward_sign=None,associated_malefic=None))
        self.assertEqual(mars["20.25"].status,"active")
        ven=by_id(natal_special_25_27("Venus",0,NatalLord(11,"full",EXALTED),
                                      upward_sign=None,associated_malefic=False))
        self.assertEqual(ven["20.26"].status,"active")
        self.assertEqual(ven["20.27"].status,"active")

    def test_33_all_sign_classes_on_full_period(self):
        self.assertEqual([rising_class(i) for i in range(12)],
                         ["back","back","both","back","head","head","head","head","back","back","head","both"])
        self.assertEqual(phase_window_33(-3,9,4,convention="equal_thirds_sensitivity"),(F(-3),F(1)))
        self.assertEqual(phase_window_33(-3,9,2,convention="equal_thirds_sensitivity"),(F(1),F(5)))
        self.assertEqual(phase_window_33(-3,9,0,convention="equal_thirds_sensitivity"),(F(5),F(9)))
        with self.assertRaises(ValueError):phase_window_33(0,1,1,convention="implicit")


class TransitTests(unittest.TestCase):
    def test_34_targets_occupied_transit_house(self):
        f=fixture()
        r=by_id(transit_flags(f,**CONFIG))
        self.assertEqual(r["20.34"].status,"active")
        self.assertEqual(r["20.34"].house,5)
        self.assertEqual(r["20.35"].status,"inactive")
        r=by_id(transit_flags(replace(f,parent_transit_sign=None),**CONFIG))
        self.assertEqual(r["20.34"].status,"unresolved")

    def test_35_natal_and_transit_readings_are_separate(self):
        f=fixture(parent_natal=NatalLord(0,"weak",KNOWN_NEUTRAL))
        a=by_id(transit_flags(f,**CONFIG))
        b=by_id(transit_flags(f,**dict(CONFIG,bad35_reading="weak_natal_and_bad_transit")))
        self.assertEqual(a["20.35"].status,"active")
        self.assertEqual(b["20.35"].status,"inactive")

    def test_36_reference_and_trine_readings(self):
        f=fixture(parent_transit_sign=1,moon_sign=2)
        a=by_id(transit_flags(f,**CONFIG))
        b=by_id(transit_flags(f,**dict(CONFIG,moon_reference="transiting_parent")))
        self.assertEqual(a["20.36.good"].status,"active")
        self.assertEqual(b["20.36.other"].status,"active")
        c=fixture(moon_sign=0)
        self.assertEqual(by_id(transit_flags(c,**CONFIG))["20.36.other"].status,"active")
        self.assertEqual(by_id(transit_flags(c,**dict(CONFIG,trine_reading="one_five_nine")))["20.36.good"].status,"active")
        self.assertEqual(by_id(transit_flags(replace(c,moon_sign=None),**CONFIG))["20.36.good"].status,"unresolved")

    def test_37_retains_retrograde_and_debilitation(self):
        f=fixture(child_transit_quality=replace(KNOWN_NEUTRAL,retrograde=True,debilitated=True))
        r=by_id(transit_flags(f,**CONFIG))
        self.assertEqual(r["20.37.good"].status,"active")
        self.assertEqual(r["20.37.bad"].status,"active")

    def test_38_relative_dignities_and_unknown_polarity(self):
        f=fixture(child_favourable=True,child_adverse=True,
                  jupiter_relative_child=EXALTED,sun_relative_child=ENEMY)
        r=by_id(transit_flags(f,**CONFIG))
        self.assertEqual(r["20.38.good"].status,"active")
        self.assertEqual(r["20.38.bad"].status,"active")
        r=by_id(transit_flags(replace(f,child_favourable=None),**CONFIG))
        self.assertEqual(r["20.38.good"].status,"unresolved")

    def test_62_maps_lunar_condition_to_lagna_house_not_relative_house(self):
        f=fixture(lagna=1,moon_sign=2,parent_transit_sign=1)
        args=dict(moon_reference="natal_parent",trine_reading="five_nine",
                  lagna_varga_match=None,friend_or_benefic_at_lagna=None,
                  parent_transit_good_from_moon=None)
        r=by_id(sripati_flags_59_62(f,**args))
        self.assertEqual(r["20.59"].status,"active")
        self.assertEqual(r["20.60.good"].status,"unresolved")
        self.assertEqual(r["20.62.good"].status,"active")
        self.assertEqual(r["20.62.good"].house,2)
        self.assertEqual(r["20.62.good"].topics,HOUSE_TOPICS[2])
        self.assertEqual(r["20.62.bad"].status,"inactive")
        r=by_id(sripati_flags_59_62(f,**dict(args,moon_reference="transiting_parent")))
        self.assertEqual(r["20.62.bad"].status,"active")

    def test_exact_intersection_and_unavailable_gaps(self):
        f=fixture()
        seg=[TransitSegment(F(-1),F(2),f),TransitSegment(F(3),F(5),replace(f,moon_sign=1)),
             TransitSegment(F(8),F(11),f)]
        out=gate_interval(F(0),F(10),seg,parent="Mars",child="Venus",evaluate=lambda x:transit_flags(x,**CONFIG))
        self.assertEqual([(x.start,x.end,x.coverage) for x in out],
                         [(F(0),F(2),"supplied"),(F(2),F(3),"unavailable"),
                          (F(3),F(5),"supplied"),(F(5),F(8),"unavailable"),(F(8),F(10),"supplied")])
        self.assertEqual(sum(x.end-x.start for x in out),10)
        self.assertTrue(all(not x.flags for x in out if x.coverage=="unavailable"))
        with self.assertRaises(ValueError):gate_interval(0,10,[seg[0],TransitSegment(F(1),F(4),f)],parent="Mars",child="Venus",evaluate=lambda x:())
        with self.assertRaises(ValueError):gate_interval(0,10,seg,parent="Mars",child="Sun",evaluate=lambda x:())


class ChartBridgeTests(unittest.TestCase):
    def setUp(self):
        from datetime import datetime, timezone
        from bphs_sudarshana_entry import Snapshot
        self.t=datetime(2000,1,1,12,tzinfo=timezone.utc)
        self.lons={"Sun":10.,"Moon":70.,"Mars":275.,"Mercury":160.,"Jupiter":100.,
                   "Venus":340.,"Saturn":195.,"Rahu":45.,"Ketu":225.}
        self.prov=dict(provider="invented",build_label="fixture",ayanamsa="declared",node_mode="mean")
        self.natal=Snapshot(self.t,self.lons,self.prov,0.)

    def config(self):
        return dict(parent="Mars",child="Venus",natal_strengths={"Mars":"full"},
                    natal_retrogrades={},natal_combustions={},transit_retrogrades={"Venus":True},
                    transit_combustions={},natal_friendship="natural",transit_friendship="compound_transit",
                    direction="lord_to_sign_owner",child_favourable=None,child_adverse=None)

    def test_known_classical_dignities_and_node_unknown(self):
        from phaladeepika_chart_bridge import natal_facts
        l,f=natal_facts(self.natal,strengths={"Mars":"full"},retrogrades={},
                       combustions={},friendship="natural",direction="lord_to_sign_owner")
        self.assertEqual(l,0)
        self.assertTrue(f["Mars"].qualities.exalted)
        self.assertTrue(f["Mercury"].qualities.own)
        self.assertTrue(f["Mercury"].qualities.exalted)
        self.assertIsNone(f["Rahu"].qualities.own)
        self.assertIsNone(f["Rahu"].qualities.exalted)
        self.assertIsNone(f["Venus"].qualities.combust)
        self.assertEqual(f["Moon"].strength,"unknown")

    def test_relative_sign_qualities_are_for_the_lord_not_transiting_body(self):
        from phaladeepika_chart_bridge import transit_inputs
        from bphs_sudarshana_entry import Snapshot
        t=Snapshot(self.t,{**self.lons,"Sun":345.,"Jupiter":20.},self.prov)
        f=transit_inputs(self.natal,t,**self.config())
        self.assertTrue(f.sun_relative_child.exalted) # Venus exaltation Pisces
        self.assertFalse(f.jupiter_relative_child.exalted)
        self.assertTrue(f.child_transit_quality.retrograde)
        self.assertEqual(f.parent_natal.strength,"full")

    def test_friendship_direction_and_epoch_explicit(self):
        from phaladeepika_chart_bridge import sign_qualities
        ns=self.natal.signs()
        args=dict(natal_signs=ns,transit_signs=ns,friendship="natural")
        a=sign_qualities("Moon",2,**args,direction="lord_to_sign_owner")
        b=sign_qualities("Moon",2,**args,direction="sign_owner_to_lord")
        self.assertTrue(a.friendly)
        self.assertTrue(b.enemy)
        with self.assertRaises(ValueError):sign_qualities("Moon",2,**args,direction="implicit")

    def test_inconsistent_frame_refused(self):
        from phaladeepika_chart_bridge import transit_inputs
        from bphs_sudarshana_entry import Snapshot
        for prov in ({**self.prov,"ayanamsa":"different"},{**self.prov,"build_label":""}):
            with self.assertRaises(ValueError):
                transit_inputs(self.natal,Snapshot(self.t,self.lons,prov),**self.config())

    def test_explicit_sampled_cells_preserve_exact_day_axis(self):
        from datetime import timedelta
        from phaladeepika_chart_bridge import transit_inputs,sampled_cells
        from bphs_sudarshana_entry import Snapshot
        edges=[self.t,self.t+timedelta(hours=6),self.t+timedelta(days=1)]
        provider=lambda t:Snapshot(t,self.lons,self.prov)
        make=lambda snap:transit_inputs(self.natal,snap,**self.config())
        r=sampled_cells(edges,origin=self.t,provider=provider,make_inputs=make,
                        convention="left_held_sampled_cells")
        self.assertEqual([(s.start,s.end) for s in r],[(F(0),F(1,4)),(F(1,4),F(1))])
        with self.assertRaises(ValueError):
            sampled_cells(edges,origin=self.t,provider=lambda t:provider(self.t),
                          make_inputs=make,convention="left_held_sampled_cells")


if __name__=="__main__":unittest.main()
