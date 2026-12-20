from fractions import Fraction as F
import unittest
import numpy as np

from tools.timing_tests import albiruni_revolutions as r
from tools.timing_tests import albiruni_civil_exposure as e


class CivilExposure(unittest.TestCase):
    def test_unequal_days_and_endpoints(self):
        edges = np.array([0, 23, 48, 72])/24.
        x = e.integrate(edges, np.array([0, 12, 25, 48, 72])/24., [0, 1, 0, 1])
        np.testing.assert_allclose(x, [11/23, 2/25, 1])
        self.assertAlmostEqual(x @ np.diff(edges), 37/24)
        with self.assertRaises(ValueError):
            e.integrate(edges, [0, 1], [0])

    def test_subperiod_edges_against_exact_clock(self):
        for k in r.CLOCKS:
            rr = [0, F(1461,4), F(73049,100)] if k == "external_return_equal" else None
            years = [0] + [r.year_bounds(n,k,rr)[1] for n in (0,1)]
            m,s = e.nested(years, k)
            months = [x for n in (0,1) for x in r.months(0,n,k,rr)]
            subs = [t for x in months for t in r.subperiods(x,k)]
            for fast, exact in ((m,months),(s,subs)):
                proof = [float(x.start) for x in exact]+[float(exact[-1].end)]
                np.testing.assert_allclose(fast, proof, atol=4e-13, rtol=0)

    def test_agrees_with_sampling_away_from_boundaries(self):
        t = np.array([1.528, 29.204, 365.976, 388.371, 700.358])
        rr = (0, F(36527,100), F(73049,100))
        x = r.sampled_curves(317., t, returns=rr)
        edges = np.column_stack((t-.0001,t+.0001)).ravel()
        y = e.curves(317., edges, returns=rr)
        self.assertEqual(len(y),42)
        for key,v in x.items():
            np.testing.assert_array_equal(y[key.replace("albiruni/","biruni_fraction/")][::2],v)

    def test_midday_can_disagree_with_coverage(self):
        # Aries (Mars) gives way to Taurus (Venus) at 365.25/169 elapsed days.
        y = e.curves(0., [2,3])
        k = "julian_36525_equal/subperiod_sign_lord/malefic"
        self.assertEqual(r.sampled_curves(0.,[2.5])["albiruni/"+k][0],0.)
        self.assertAlmostEqual(y["biruni_fraction/"+k][0],365.25/169-2)
        self.assertAlmostEqual(y["biruni_fraction/"+k.replace("malefic","benefic")][0],3-365.25/169)

    def test_private_support_rules(self):
        self.assertTrue(all(v is None for v in e.curves(1., [-1,0,1]).values()))
        q = e.curves(1., [0,1,2])
        self.assertEqual(sum(v is None for v in q.values()),8)
        with self.assertRaises(ValueError):
            e.curves(0.,[0,380],returns=[0,365])
        with self.assertRaises(ValueError):
            e.curves(0.,[0,0,1])
