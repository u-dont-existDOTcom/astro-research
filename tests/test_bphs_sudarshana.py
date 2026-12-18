"""Invented-chart tests of Sudarshana candidate arithmetic."""
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from bphs_sudarshana import periods_at, entry_house_flags


class SudarshanaTests(unittest.TestCase):
    def calc(self,age,**kw):
        args=dict(lagna=4,moon=7,sun=2,clock="savana_360",sequence_policy="parent_sign")
        args.update(kw)
        return periods_at(age,**args)

    def test_three_rings_same_house_different_signs(self):
        r=self.calc(3*360)
        self.assertTrue(r.applicable_three_rings)
        self.assertEqual([x.periods[0].natal_ring_house for x in r.rings],[4]*3)
        self.assertEqual([x.periods[0].sign for x in r.rings],[7,10,5])

    def test_conjunction_gate_uses_lagna_only(self):
        for args in (dict(moon=4),dict(sun=7),dict(sun=4),dict(moon=4,sun=4)):
            r=self.calc(0,**args)
            self.assertFalse(r.applicable_three_rings)
            self.assertEqual([x.ring for x in r.rings],["lagna"])

    def test_exact_source_durations_and_start(self):
        p=self.calc(0).rings[0].periods
        self.assertEqual([x.end_day-x.start_day for x in p],
                         [F(360),F(30),F(5,2),F(5,24)])
        self.assertEqual([x.sign for x in p],[4]*4)
        self.assertEqual([x.path for x in p],[(0,),(0,0),(0,0,0),(0,0,0,0)])

    def test_twelve_year_repeat_and_running_year(self):
        for i in range(24):
            p=self.calc(i*360).rings[0].periods[0]
            self.assertEqual(p.natal_ring_house,i%12+1)
            self.assertEqual(p.path,(i,))
        self.assertEqual(self.calc(12*360).rings[0].periods[0].sign,4)

    def test_parent_origin_month_and_lower(self):
        # Second year, third month, second 2.5-day interval, fourth Vidasa.
        a=F(360+60)+F(5,2)+3*F(5,24)
        p=self.calc(a).rings[0].periods
        self.assertEqual([x.sign for x in p],[5,7,8,11])
        self.assertEqual(p[-1].path,(1,2,1,3))
        self.assertEqual(p[-1].start_day,a)

    def test_natal_origin_is_separate_legacy_variant(self):
        a=F(360+60)+F(5,2)+3*F(5,24)
        p=self.calc(a,sequence_policy="natal_ring").rings[0].periods
        self.assertEqual([x.sign for x in p],[5,6,5,7])

    def test_lord_placement_is_separate_and_ring_specific(self):
        planets={"Sun":4,"Moon":0,"Mars":3,"Mercury":9,"Jupiter":1,"Venus":2,"Saturn":6}
        p=self.calc(360+60,sequence_policy="natal_lord_placement",natal_planet_signs=planets)
        self.assertEqual([r.periods[1].sign for r in p.rings],[11,3,2])
        with self.assertRaises(ValueError):
            self.calc(0,sequence_policy="natal_lord_placement",natal_planet_signs={"Sun":4})

    def test_every_nested_boundary_owns_new_period(self):
        for clock,year in (("savana_360",F(360)),("julian_365.25_normalized",F(1461,4))):
            width=year/1728
            for i in range(1728):
                age=year+i*width
                p=self.calc(age,clock=clock).rings[0].periods
                self.assertEqual(p[-1].start_day,age)
                self.assertEqual(p[-1].path,(1,i//144,(i//12)%12,i%12))
                self.assertTrue(all(x.start_day<=age<x.end_day for x in p))
                self.assertTrue(all(a.start_day<=b.start_day<b.end_day<=a.end_day for a,b in zip(p,p[1:])))
            self.assertEqual(self.calc(2*year,clock=clock).rings[0].periods[0].path,(2,))

    def test_invalid_inputs(self):
        for age in (-1,True,float("inf"),float("nan"),"1"):
            with self.assertRaises(ValueError): self.calc(age)
        for kwargs in (dict(clock="unknown"),dict(sequence_policy="unknown"),dict(lagna=12)):
            with self.assertRaises(ValueError):self.calc(0,**kwargs)

    def test_conflicting_outcome_witnesses_and_no_net_score(self):
        pos={"Venus":5,"Jupiter":11,"Mars":5,"Rahu":3,"Sun":3,"Ketu":9}
        nature={"Venus":"benefic","Jupiter":"benefic","Mars":"malefic","Rahu":"malefic","Sun":"unclassified","Ketu":"malefic"}
        e=entry_house_flags(0,pos,nature,outcome_reading="english_rendering")
        s=entry_house_flags(0,pos,nature,outcome_reading="els_translation")
        self.assertTrue(e[5].benefic_negative and e[5].malefic_positive)
        self.assertTrue(s[5].benefic_positive and not s[5].benefic_negative)
        self.assertTrue(e[11].benefic_negative and s[11].benefic_positive)
        self.assertFalse(e[3].node_harm)
        self.assertTrue(s[3].node_harm)
        self.assertTrue(e[9].node_harm)
        self.assertFalse(s[9].node_harm)
        self.assertTrue(e[9].malefic_majority_diagnostic)
        self.assertFalse(e[5].malefic_majority_diagnostic)

    def test_explicit_natures_required(self):
        with self.assertRaises(ValueError):entry_house_flags(0,{"Sun":0},{},outcome_reading="english_rendering")
        with self.assertRaises(ValueError):entry_house_flags(0,{"Sun":0},{"Sun":"unknown"},outcome_reading="english_rendering")


if __name__=="__main__":
    unittest.main()
