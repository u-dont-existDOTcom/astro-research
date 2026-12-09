"""Generic invented-data regressions for the new source-indexed family."""
import unittest
from fractions import Fraction
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/timing_tests"))

from phaladeepika_nakshatra_nisarga import (
    SEED_OFFSETS, VIM_ORDER, VIM_YEARS, Balance, shifted_periods, vim_children,
)
from phaladeepika_outcome_topics import (
    MAJOR_LISTS, SCHOOLS_41, SOURCE_VARIANTS, RAHU_15, BIRTH_LEXICAL,
    pair_rows, pair_for_verse, major_rows, condition_state,
    bind_periods, topic_intervals, cycle_exposure,
)
from phaladeepika_placement import (
    lunar_strength_tithi, relative_house, relative_placement,
    dignity_magnitude, vargottama_flag, dusthana_pair_flag,
)

CONFIG = dict(major_reading=MAJOR_LISTS[1], school_41=SCHOOLS_41[0],
              source_variant=SOURCE_VARIANTS[0], rahu_15=RAHU_15[0], facts={})


class TopicRegistryTests(unittest.TestCase):
    def test_complete_ordered_pairs_and_separate_branch(self):
        expected = set(product(VIM_ORDER, repeat=2))
        for school, variant in product(SCHOOLS_41, SOURCE_VARIANTS):
            rows = pair_rows(school_41=school, source_variant=variant)
            self.assertEqual(len(rows), 82)
            self.assertEqual(len({r.identifier for r in rows}), 82)
            self.assertEqual({r.verse for r in rows}, set(range(3, 84)))
            self.assertEqual({(r.parent, r.child) for r in rows}, expected)
            for r in rows:
                self.assertEqual((r.parent, r.child), pair_for_verse(r.verse))

    def test_three_printed_labels_resolved(self):
        self.assertEqual(pair_for_verse(50), ("Saturn", "Ketu"))
        self.assertEqual(pair_for_verse(67), ("Ketu", "Venus"))
        self.assertEqual(pair_for_verse(74), ("Ketu", "Mercury"))
        self.assertEqual(pair_for_verse(41), ("Jupiter", "Mercury"))

    def test_explicit_schools_not_unioned(self):
        a, b = [next(r for r in pair_rows(school_41=s, source_variant=SOURCE_VARIANTS[0])
                     if r.verse == 41) for s in SCHOOLS_41]
        self.assertNotEqual(a.identifier, b.identifier)
        self.assertEqual({t.direction for t in a.topics}, {"adverse"})
        self.assertEqual({t.direction for t in b.topics}, {"favourable"})

    def test_spot_variants_change_only_documented_positions(self):
        a, b = [pair_rows(school_41=SCHOOLS_41[0], source_variant=v) for v in SOURCE_VARIANTS]
        changed = {r.identifier for r, s in zip(a, b) if r != s}
        self.assertEqual(changed, {"21.4b","21.9","21.10","21.13","21.58",
                                   "21.63","21.68","21.70","21.81","21.82"})

    def test_major_lists_not_pooled(self):
        a,b = (major_rows(m) for m in MAJOR_LISTS)
        self.assertEqual({r.verse for r in a}, set(range(5,18))-{8})
        self.assertEqual({r.verse for r in b}, set(range(18,27)))
        self.assertTrue(all(r.condition is None for r in b))

    def test_lexical_birth_qualifiers_and_parent_ambiguity(self):
        rows=pair_rows(school_41=SCHOOLS_41[0], source_variant=SOURCE_VARIANTS[0])
        self.assertEqual({r.verse:r.lexical_candidate for r in rows if r.lexical_candidate},
                         BIRTH_LEXICAL)
        self.assertEqual(len(BIRTH_LEXICAL),5)
        self.assertTrue(all(r.note for r in rows if r.verse in (3,8,68)))
        self.assertFalse(any(t.domain in ("father_death", "birth/child", "life-risk")
                             for r in rows for t in r.topics))

    def test_rahu_and_or_tristate(self):
        row=next(r for r in major_rows(MAJOR_LISTS[0]) if r.verse==15)
        for a,b in product((True,False,None),repeat=2):
            f={"rahu_benefic_association":a,"rahu_good_house":b}
            expected_and=("inactive" if False in (a,b) else
                          "active" if (a,b)==(True,True) else "unresolved")
            expected_or=("active" if True in (a,b) else
                         "inactive" if (a,b)==(False,False) else "unresolved")
            self.assertEqual(condition_state(row,f,rahu_15=RAHU_15[0]),expected_and)
            self.assertEqual(condition_state(row,f,rahu_15=RAHU_15[1]),expected_or)

    def test_moon_conditional_branch(self):
        rows=pair_rows(school_41=SCHOOLS_41[0],source_variant=SOURCE_VARIANTS[0])
        a,b=[r for r in rows if r.verse==4]
        self.assertEqual(a.identifier,"21.4a")
        self.assertEqual(b.identifier,"21.4b")
        for value,state in ((None,"unresolved"),(True,"active"),(False,"inactive")):
            self.assertEqual(condition_state(b,{"moon_adverse":value},rahu_15=RAHU_15[0]),state)
            self.assertEqual(condition_state(a,{},rahu_15=RAHU_15[0]),"active")

    def test_complete_cycle_exact_partitions(self):
        for system in SEED_OFFSETS:
            for star in (0,7,26):
                p=shifted_periods(star,system,Balance("full_first_period",Fraction(1)),count=9)
                b=bind_periods(p,family="pair",**CONFIG)
                self.assertEqual(len(b),81)
                self.assertEqual(b[0].start,0)
                self.assertEqual(b[-1].end,120)
                self.assertTrue(all(x.end==y.start for x,y in zip(b,b[1:])))
                for parent in p:
                    children=[q for q in b if q.path[:-1]==parent.path]
                    self.assertEqual(len(children),9)
                    self.assertEqual(children[0].start,parent.full_start)
                    self.assertEqual(children[-1].end,parent.full_end)

    def test_birth_clipping_does_not_restart_child_sequence(self):
        p=shifted_periods(0,"janma",Balance("angular_fraction",Fraction(1,5)),count=2)
        b=bind_periods(p,family="pair",**CONFIG)
        expected=[q for parent in p for q in vim_children(parent) if q.visible_end is not None]
        self.assertEqual(b[0].start,0)
        self.assertGreater(b[0].path[-1],0)
        self.assertEqual([(q.path,q.start,q.end) for q in b],
                         [(q.path,q.visible_start,q.visible_end) for q in expected])

    def test_cycle_exposure_matches_independent_duration_sum(self):
        rows=pair_rows(school_41=SCHOOLS_41[0],source_variant=SOURCE_VARIANTS[0])
        for domain in ("family/parent","family/children","relationship/spouse","conflict/enemies"):
            pairs={(r.parent,r.child) for r in rows if r.condition is None
                   and any(t.domain==domain for t in r.topics)}
            expected=sum(Fraction(VIM_YEARS[p]*VIM_YEARS[c],120*120) for p,c in pairs)
            low,high=cycle_exposure(domain,family="pair",**CONFIG)
            self.assertEqual(low,expected)
            self.assertLessEqual(low,high)
            self.assertLessEqual(high,1)

    def test_unknown_conditions_make_bounds_not_assertions(self):
        conf=dict(CONFIG,major_reading=MAJOR_LISTS[0])
        p=shifted_periods(0,"janma",Balance("full_first_period",Fraction(1)),count=9)
        b=bind_periods(p,family="major",**conf)
        rahu=next(q for q in b if any(r.parent=="Rahu" for r in q.active))
        self.assertEqual({r.identifier for r in rahu.unresolved},{"19.15","19.16"})
        self.assertEqual({r.identifier for r in rahu.active},{"19.14"})
        low,high=cycle_exposure("wealth/gain",family="major",**conf)
        self.assertLess(low,high)
        self.assertFalse(topic_intervals(b,"family/parent",direction="favourable"))

    def test_reject_bad_inputs(self):
        with self.assertRaises(ValueError):pair_for_verse(84)
        with self.assertRaises(ValueError):pair_rows(school_41="union",source_variant=SOURCE_VARIANTS[0])
        p=shifted_periods(0,"janma",Balance("full_first_period",Fraction(1)),count=3)
        with self.assertRaises(ValueError):bind_periods((p[0],p[2]),family="pair",**CONFIG)
        with self.assertRaises(ValueError):bind_periods(p,family="pair",**dict(CONFIG,facts={"moon_adverse":1}))


class PlacementTests(unittest.TestCase):
    def test_lunar_tithi_bands(self):
        self.assertEqual([lunar_strength_tithi(i) for i in range(1,31)],
                         ["medium"]*10+["full"]*10+["weak"]*10)
        for i in (0,31,True,1.0):
            with self.assertRaises(ValueError):lunar_strength_tithi(i)

    def test_all_relative_signs(self):
        for p,c in product(range(12),repeat=2):
            house=(c-p)%12+1
            self.assertEqual(relative_house(p,c),house)
            self.assertEqual(relative_placement(p,c),
                             "adverse" if house in (6,8,12) else "favourable")
        self.assertEqual(relative_placement(0,11),"adverse")
        self.assertEqual(relative_placement(11,0),"favourable")

    def test_dignity_scale_and_reverse(self):
        for dignity,v in (("exaltation",Fraction(1)),("moolatrikona",Fraction(3,4)),
                          ("own",Fraction(1,2)),("friend",Fraction(1,4))):
            self.assertEqual(dignity_magnitude(dignity,direction="favourable",
                                              combustion=False,witness="sastri").exact,v)
        self.assertEqual(dignity_magnitude("debilitation",direction="adverse",
                                          combustion=False,witness="sastri").exact,1)
        self.assertEqual(dignity_magnitude("exaltation",direction="adverse",
                                          combustion=False,witness="sastri").exact,0)
        self.assertIsNone(dignity_magnitude("exaltation",direction="adverse",
                                           combustion=False,witness="kapoor").exact)
        self.assertIsNone(dignity_magnitude("enemy",direction="favourable",
                                           combustion=False,witness="sastri").exact)

    def test_dusthana_pair_preserves_reading_difference(self):
        mixed=dict(parent_owns=True,child_owns=False,
                   parent_occupies=False,child_occupies=True)
        self.assertEqual(dusthana_pair_flag(**mixed,reading="kapoor_common_type"),"inactive")
        self.assertEqual(dusthana_pair_flag(**mixed,reading="sastri_distributive"),"adverse")
        for reading in ("kapoor_common_type","sastri_distributive"):
            self.assertEqual(dusthana_pair_flag(parent_owns=True,child_owns=True,
                parent_occupies=None,child_occupies=None,reading=reading),"adverse")
            self.assertEqual(dusthana_pair_flag(parent_owns=False,child_owns=None,
                parent_occupies=False,child_occupies=None,reading=reading),"inactive")
            self.assertEqual(dusthana_pair_flag(parent_owns=True,child_owns=None,
                parent_occupies=False,child_occupies=False,reading=reading),"unresolved")

    def test_combustion_and_vargottama(self):
        self.assertEqual(dignity_magnitude("own",direction="favourable",
                                          combustion=True,witness="sastri").exact,0)
        self.assertEqual(dignity_magnitude("own",direction="favourable",
                                          combustion=None,witness="sastri").label,"unresolved_combustion")
        self.assertEqual(vargottama_flag(2,2,combustion=False,debilitation=False),"favourable")
        self.assertEqual(vargottama_flag(2,2,combustion=True,debilitation=None),"mixed")
        self.assertEqual(vargottama_flag(2,2,combustion=None,debilitation=False),"unresolved")
        self.assertEqual(vargottama_flag(2,3,combustion=True,debilitation=True),"not_applicable")


if __name__=="__main__":unittest.main()
