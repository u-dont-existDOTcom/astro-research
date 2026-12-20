import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from fractions import Fraction as F
import unittest
import numpy as np

from tools.timing_tests import conditional_periods as d
from tools.timing_tests.bphs_kalachakra_time_balance import MoonCrossings


class ConditionalPeriods(unittest.TestCase):
    def test_divisions(self):
        self.assertEqual(d.divisions(0.),(0,"Sun",0,0))
        self.assertEqual(d.divisions(15.),(0,"Moon",4,6))
        self.assertEqual(d.divisions(30.),(1,"Moon",9,1))
        self.assertEqual(d.divisions(60.),(2,"Sun",6,2))
        for sign in range(12):
            for part in range(9):
                self.assertEqual(d.divisions(30*sign+(part+.5)*30/9)[2],(9*sign+part)%12)
        with self.assertRaises(ValueError):
            d.divisions(360.)

    def test_applicability_variants(self):
        def applicable(one,seven):
            c=d.ChartContext(lagna_sign=1,lagna_lord_sign=one,seventh_lord_sign=seven)
            return [v for k,v in d.gates(c).items() if k.startswith("Dwisaptati-sama/")]
        self.assertEqual(applicable(1,3),[False,True])
        self.assertEqual(applicable(4,1),[True,False])
        self.assertEqual(applicable(7,3),[True,True])
        self.assertEqual(applicable(4,3),[False,False])

    def test_sequences_and_remainder(self):
        self.assertEqual(len(set(d.roster())),100)
        self.assertEqual(len(d.gates(d.ChartContext())),9)
        for system in d.SYSTEMS:
            for star in range(27):
                seq=d.build_sequence(system,star)
                self.assertEqual(d.ends(seq,F(1))[-1],seq.total_years)
                self.assertEqual(d.ends(seq,F(3,4))[-1],seq.total_years-F(seq.periods[0].years,4))

    def test_vimshottari_elapsed_time(self):
        c=d.ChartContext(lagna_sign=1,lagna_lord_sign=7,seventh_lord_sign=0)
        cross=MoonCrossings(101,245,100,104,101,102)
        # Mula. Sun has 6.75 years remaining, then Moon for nine years.
        x=np.array([0.,15.75*360-1,15.75*360,24.75*360])
        y,g=d.evaluate(c,245,cross,x)
        key=next(k for k in y if "Dwisaptati-sama/sanskrit_" in k and
                 k.endswith("actual_nakshatra_time/savana_360/malefic"))
        self.assertEqual(y[key].tolist(),[False,False,True,False])
        self.assertNotIn(key.replace("actual_nakshatra_time","full_first_period"),y)
        self.assertIsNone(d.evaluate(c,245,cross,[0,72*365.25])[0][key])
        self.assertTrue(all(x is None for x in d.evaluate(d.ChartContext(),245,cross,[0,1])[0].values()))

    def test_phase_and_house_inputs(self):
        sid=dict(ASC=32.,Sun=0.,Moon=180.,Venus=211.,Mars=30.,Saturn=302.)
        c=d.context(sid,False)
        self.assertIsNone(c.birth_paksha)
        self.assertEqual((c.lagna_lord_sign,c.seventh_lord_sign,c.tenth_lord_sign),(7,1,10))
        sid["Moon"]=181.
        self.assertEqual(d.context(sid,True).birth_paksha,"krishna")
