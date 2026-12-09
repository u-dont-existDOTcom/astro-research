"""Synthetic tests of directed BPHS friendship and conditional nature."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "timing_tests"))
from bphs_planetary_friendship import (PLANETS, natural_relation, temporary_relation,
                                     compound_relation, planetary_nature)


class PlanetaryFriendshipTests(unittest.TestCase):
    def test_all_directed_pairs(self):
        friends = (
            {"Moon", "Mars", "Jupiter"}, {"Sun", "Mercury"},
            {"Sun", "Moon", "Jupiter"}, {"Sun", "Venus"},
            {"Sun", "Moon", "Mars"}, {"Mercury", "Saturn"},
            {"Mercury", "Venus"},
        )
        enemies = (
            {"Venus", "Saturn"}, set(), {"Mercury"}, {"Moon"},
            {"Mercury", "Venus"}, {"Sun", "Moon"}, {"Sun", "Moon", "Mars"},
        )
        for planet, f, e in zip(PLANETS, friends, enemies):
            for other in PLANETS:
                expected = ("self" if planet == other else "friend" if other in f
                            else "enemy" if other in e else "neutral")
                self.assertEqual(natural_relation(planet, other), expected,
                                 (planet, other))

    def test_temporary_all_sign_pairs(self):
        for a in range(12):
            for b in range(12):
                expected = "friend" if (b-a) % 12 in {1,2,3,9,10,11} else "enemy"
                self.assertEqual(temporary_relation(a,b), expected)
                self.assertEqual(temporary_relation(a,b), temporary_relation(b,a))

    def test_compound_five_grades_and_self(self):
        cases = [
            ("Sun","Moon",0,1,"great_friend"), ("Sun","Mercury",0,1,"friend"),
            ("Sun","Venus",0,1,"neutral"), ("Sun","Moon",0,0,"neutral"),
            ("Sun","Mercury",0,0,"enemy"), ("Sun","Venus",0,0,"great_enemy"),
            ("Moon","Moon",1,1,"self"),
        ]
        for a,b,x,y,z in cases:
            self.assertEqual(compound_relation(a,b,x,y),z)

    def test_conditional_nature(self):
        for p in ("Sun","Mars","Saturn","Rahu","Ketu"):
            self.assertEqual(planetary_nature(p),"malefic")
        for p in ("Jupiter","Venus"):
            self.assertEqual(planetary_nature(p),"benefic")
        self.assertEqual(planetary_nature("Moon"),"unknown")
        self.assertEqual(planetary_nature("Moon",moon_phase="waxing"),"benefic")
        self.assertEqual(planetary_nature("Moon",moon_phase="waning"),"malefic")
        self.assertEqual(planetary_nature("Mercury"),"unknown")
        self.assertEqual(planetary_nature("Mercury",mercury_conjoined_malefic=False),"benefic")
        self.assertEqual(planetary_nature("Mercury",mercury_conjoined_malefic=True),"malefic")

    def test_bad_inputs(self):
        for args in ((-1,1),(0,12),(True,1),(0,1.5)):
            with self.assertRaises(ValueError):
                temporary_relation(*args)
        with self.assertRaises(ValueError):
            natural_relation("Rahu","Sun")
        with self.assertRaises(ValueError):
            compound_relation("Moon","Moon",0,1)
        with self.assertRaises(ValueError):
            planetary_nature("Moon",moon_phase="new")
        with self.assertRaises(ValueError):
            planetary_nature("Mercury",mercury_conjoined_malefic=1)
