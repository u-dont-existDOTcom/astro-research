import unittest
import numpy as np
from tools.timing_tests.cross_family_shift_rank import rank_curve,compare_ranks


class CrossFamilyRankTests(unittest.TestCase):
    def test_affine_invariant_and_ties(self):
        x=np.array([0,1,3,2,0],dtype=float)
        w=[(2,1)]
        s=np.arange(1,5)
        a=rank_curve(x,w,s)
        b=rank_curve(x*17+4,w,s)
        self.assertEqual(a,b)
        self.assertEqual(a["rank"],.8)
        self.assertEqual(rank_curve(np.zeros(5),w,s)["rank"],0)
        self.assertEqual(rank_curve(np.ones(5),w,s)["status"],"constant_curve")
        self.assertEqual(rank_curve(None,w,s)["status"],"unavailable")

    def test_flat_alignment_not_high_rank(self):
        x=np.arange(7)
        a=rank_curve(x,[(0,7)],np.array([1,2,3]))
        self.assertEqual(a["status"],"flat_alignment_scores")
        self.assertEqual(a["rank"],0)

    def test_joint_max_same_shifts_and_missing(self):
        ref={"a":{"status":"ranked","rank":.5,"shift_ranks":[.8,0]},
             "b":{"status":"ranked","rank":.8,"shift_ranks":[0,.5]},
             "c":{"status":"ranked","rank":1.,"shift_ranks":[1.,1.]}}
        dec={"a":{"status":"constant_curve","rank":0},"b":{"status":"ranked","rank":.8},
             "c":{"status":"unavailable"}}
        r=compare_ranks([ref,dec],{"combined":("a","b","c")})
        self.assertEqual(r["groups"]["combined"]["complete"],["a","b"])
        self.assertEqual(r["groups"]["combined"]["shifted_max_exceedance_fraction"],.5)
        self.assertEqual(r["groups"]["combined"]["decoy_at_least_reference"],1)

    def test_window_score_ties_conservative(self):
        a=rank_curve([1,1,0,0],[(0,1)],np.array([1,2,3]))
        self.assertEqual(a["rank"],.5)
        self.assertEqual(a["shift_ranks"][0],.5)
