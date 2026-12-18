"""Synthetic interval and scorer integration regressions."""
from datetime import datetime,timezone,timedelta
from fractions import Fraction as F
from pathlib import Path
import sys,unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from phaladeepika_integrated_pilot import (
    TOPICS,N_TOPICS,PLANETS,HORIZON,MODES,PLANTED_ID,Segment,
    integrate,transit_only,score_daily,planted_windows,negative_windows,
    project_bindings,candidates,transit_masks,Exposure,
)
from kalachakra_event_scoring import shifted_event_scores
from phaladeepika_nakshatra_nisarga import Balance,shifted_periods
from phaladeepika_outcome_topics import bind_periods
from bphs_sudarshana_entry import Snapshot


def seg(a,b,lord,definite,possible):
    return Segment(F(a),F(b),lord,frozenset(TOPICS[i] for i in definite),
                   frozenset(TOPICS[i] for i in possible))


def empty_transits(n):
    return {p:np.zeros((n,N_TOPICS),dtype=bool) for p in PLANETS}


def fixture():
    t=datetime(2000,1,1,12,tzinfo=timezone.utc)
    lons=dict(zip(PLANETS,(10.,20.,60.,80.,110.,140.,170.)))
    lons.update(Rahu=200.,Ketu=20.)
    return Snapshot(t,lons,{"provider":"fixture","build_label":"synthetic",
                           "ayanamsa":"fixture","node_mode":"mean"},0.)


class IntegrationTests(unittest.TestCase):
    def test_two_lords_share_day_and_true_union(self):
        s=[seg(0,F(1,4),"Mars",[0],[0,1]),
           seg(F(1,4),1,"Moon",[1],[1])]
        m=empty_transits(1);m["Mars"][0,:2]=True;m["Moon"][0,1]=True
        a=integrate(s,1,transit=m)
        np.testing.assert_allclose(a.daily[0,0,:2],[.25,.75])
        np.testing.assert_allclose(a.daily[1,0,:2],[.25,1.])
        np.testing.assert_allclose(a.union[:,0],[1.,1.])
        self.assertNotEqual(float(a.daily[0,0].max()),float(a.union[0,0]))

    def test_intersection_uses_only_current_lord(self):
        s=[seg(0,F(3,2),"Mars",[0],[0]),
           seg(F(3,2),3,"Moon",[0],[0])]
        m=empty_transits(3);m["Moon"][:,0]=True
        a=integrate(s,3,transit=m)
        np.testing.assert_allclose(a.daily[0,:,0],[0.,.5,1.])
        np.testing.assert_allclose(a.union[0],[0.,.5,1.])
        self.assertEqual(a.structural_uncovered_days,0)

    def test_structural_node_noncoverage_not_unknown_match(self):
        m=empty_transits(2);m["Mars"][:,:]=True
        a=integrate([seg(0,1,"Ketu",[0],[0]),seg(1,2,"Mars",[],[1])],2,transit=m)
        self.assertEqual(a.structural_uncovered_days,1)
        self.assertFalse(a.daily[:,0].any())
        self.assertEqual(a.daily[0,1,1],0)
        self.assertEqual(a.daily[1,1,1],1)

    def test_cross_day_exact_boundary(self):
        a=integrate([seg(0,F(7,3),"Sun",[0],[0]),
                     seg(F(7,3),4,"Mars",[1],[1])],4)
        np.testing.assert_allclose(a.daily[0,:,0],[1,1,1/3,0])
        np.testing.assert_allclose(a.daily[0,:,1],[0,0,2/3,1])
        np.testing.assert_allclose(a.union[0],1)
        with self.assertRaises(ValueError):
            integrate([seg(0,1,"Sun",[0],[0]),seg(2,4,"Mars",[1],[1])],4)

    def test_exact_period_projection_does_not_restart_partial_parent(self):
        p=shifted_periods(0,"janma",Balance("angular_fraction",F(1,4)),count=9)
        b=bind_periods(p,family="pair",major_reading="general_5_17",
                     school_41="first_adverse",source_variant="kapoor_base",
                     rahu_15="both_conditions_sastri",facts={})
        s=project_bindings(p,b,clock="julian_365.25",n_days=1461)
        self.assertEqual(s[0].start,0)
        self.assertEqual(s[-1].end,1461)
        self.assertGreater(b[0].path[1],0)
        self.assertTrue(all(x.end==y.start for x,y in zip(s,s[1:])))

    def test_transit_union_not_double_counted(self):
        m=empty_transits(2);m["Sun"][0,0]=True;m["Moon"][0,0]=True;m["Mars"][0,1]=True
        a=transit_only(m)
        self.assertEqual(a.daily[0,0,0],1)
        self.assertEqual(a.union[0,0],1)

    def test_known_score_parity_all_common_offsets(self):
        n=10
        intervals=[[(0,.25),(3,4.5),(8,10)],[(.25,2),(6,8.5)],[(0,10)]]
        from kalachakra_event_scoring import daily_exposure
        a=np.stack([daily_exposure(i,n) for i in intervals],axis=1)
        w=[(0,1),(7,3),(4,2)]
        new=score_daily(a,w);old=shifted_event_scores(intervals,w,n)
        for k in ("observed","mean_exposure","excess","z","shift_exceedance_fraction"):
            self.assertAlmostEqual(new[k],old[k],places=12)
        np.testing.assert_allclose(new["per_event"],old["per_event"],atol=1e-12)
        np.testing.assert_allclose(new["z_by_shift"],old["z_by_shift"],atol=1e-12)

    def test_structural_label_zero_and_constant_unrankable(self):
        a=np.array([[1.,1.],[0.,1.],[0.,1.]])
        r=score_daily(a,[(0,1),None])
        self.assertEqual(r["observed"],.5)
        self.assertEqual(r["per_event"],[1.,0.])
        self.assertAlmostEqual(r["mean_exposure"],1/6)
        self.assertIsNone(score_daily(np.ones((4,2)),[(0,1),(2,1)])["z"])

    def test_planted_and_negative_labels(self):
        d=np.zeros((HORIZON,N_TOPICS))
        d[60:63,0]=1.;d[62:68,1]=1.;d[90,2]=1.
        w=planted_windows(d)
        self.assertEqual(w[:3],((60,3),(63,3),(90,1)))
        self.assertTrue(all(v is None for v in w[3:]))
        self.assertEqual(negative_windows(),negative_windows())
        q=negative_windows()
        self.assertEqual(len(q),N_TOPICS)
        self.assertTrue(all(60<=a and a+l<=1397 for a,l in q))
        self.assertEqual(len({i for a,l in q for i in range(a,a+l)}),sum(l for a,l in q))

    def test_grid_identities_and_monotone_modes(self):
        natal=fixture()
        samples=tuple(Snapshot(natal.instant+timedelta(days=i),
                    natal.longitudes,natal.provenance) for i in range(3))
        m=transit_masks(natal,samples)
        for p in PLANETS:
            self.assertTrue(np.all(m["phase_vedha"][p]<=m["raw_topics"][p]))
            for mode in MODES[2:]:self.assertTrue(np.all(m[mode][p]<=m["phase_vedha"][p]))
        ids=[key for key,_ in candidates(natal,m,3)]
        self.assertEqual(len(ids),582)
        self.assertEqual(len(set(ids)),582)
        self.assertIn(PLANTED_ID,ids)
        bad=Snapshot(natal.instant+timedelta(hours=12),natal.longitudes,natal.provenance)
        with self.assertRaises(ValueError):transit_masks(natal,(bad,))


if __name__=="__main__":unittest.main()
