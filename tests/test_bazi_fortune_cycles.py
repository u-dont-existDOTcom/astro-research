from datetime import datetime, timezone, timedelta
import unittest
from unittest.mock import patch

import numpy as np

from tools.timing_tests import bazi_fortune_cycles as b


class FortuneCycles(unittest.TestCase):
    def test_source_arithmetic(self):
        # Five days and three double hours -> 63 double hours -> 630 days.
        self.assertEqual(b.equivalent_years(5 + 3/12), 1.75)
        self.assertEqual(b.equivalent_years(63/12) * 360, 630)
        self.assertEqual([b.direction(sex, stem) for sex in ("M", "F") for stem in (0, 1)],
                         [1, -1, -1, 1])
        with self.assertRaises(ValueError):
            b.direction("", 0)

    def test_term_crossing_wrap_and_endpoint(self):
        sun = lambda t: (359 + t) % 360
        self.assertAlmostEqual(b.term_distance(0., True, sun), 16.)
        self.assertAlmostEqual(b.term_distance(0., False, sun), 14.)
        self.assertEqual(b.term_distance(16., False, sun), 0.)
        self.assertAlmostEqual(b.term_distance(16., True, sun), 30.)
        with self.assertRaises(ValueError):
            b.term_distance(0., True, lambda t: 0.)

    def test_competing_minor_starts(self):
        a = np.array([0, 1, 60])
        for seed, sex, expected in (("hour", "M", [[1, 2, 1], [1, 2, 1]]),
                                    ("hour", "F", [[9, 8, 9], [11, 10, 11]]),
                                    ("fixed", "M", [[2, 3, 2], [2, 3, 2]]),
                                    ("fixed", "F", [[8, 7, 8], [8, 7, 8]])):
            np.testing.assert_array_equal(b.minor(a, sex, 0, (0, 0), seed), expected)

    def test_first_major_and_premajor(self):
        c = dict(bj=0., bazi=dict(stems=[0, 1, 2, 0], branches=[0, 1, 2, 0], dm=2, db=2))
        t = np.array([9.,10.,11.])
        ann = (np.zeros(3, int), np.zeros(3, int))
        with patch.object(b,"cycle_starts",return_value=[10+np.arange(13)*3600]*4):
            v=b.curves(c,"M",t,ann,None,None)
            self.assertIsNone(v["bazi/da/jie_360/major_only/day_identical"])
            self.assertEqual(v["bazi/da/jie_360/hour_minor_before_major/day_identical"].tolist(),
                             [False,True,True])
            self.assertEqual(len(v),104)
            self.assertEqual(set(v),set(b.roster()))
            u=b.curves(c,None,t,ann,None,None)
            self.assertEqual(sum(x is not None for x in u.values()),4)

    def test_annual_stem_direction(self):
        z = {"dm": 9, "db": 5, "branches":[0,0,5,0]}
        p=b.contacts((9,5),z,(np.array([3,5,9]),np.array([11,11,5])))
        self.assertEqual(p["annual_clash_stem_controls"].tolist(),[True,False,False])
        self.assertEqual(p["annual_clash_stem_controlled"].tolist(),[False,True,False])
        self.assertEqual(p["annual_identical"].tolist(),[False,False,True])

    def test_modern_witness_clock(self):
        base=datetime(2000,6,1,12,0,tzinfo=b.CHINA)
        stamps=lambda d:d.timestamp()/86400
        x,y=b.modern_starts(base,"M",1,stamps)
        self.assertEqual(len(x),13)
        self.assertNotEqual(x[0], y[0])
        self.assertTrue(0<x[0]-stamps(base)<800)
        self.assertTrue(np.all(np.diff(y)>3651))
