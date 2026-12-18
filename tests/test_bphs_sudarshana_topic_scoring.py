"""Synthetic vector/scalar parity and ring-aggregation checks."""
from datetime import datetime,timezone
from pathlib import Path
from fractions import Fraction
import sys,unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from bphs_sudarshana import periods_at,SEQUENCE_POLICIES,OUTCOME_READINGS
from bphs_sudarshana_entry import BODIES,Snapshot,topic_flags,HOUSE_TOPICS,NATURE_POLICIES,MERCURY_POLICIES
from bphs_sudarshana_topic_scoring import topic_masks,topic_houses,active_signs,aggregate


class TopicScoringTests(unittest.TestCase):
    def test_vectorized_flags_match_scalar_every_sign_and_policy(self):
        rng=np.random.default_rng(1001)
        rows=rng.uniform(0,360,(14,len(BODIES)))
        rows[:,8]=(rows[:,7]+180)%360
        rows[0,:]=[0.,0.,10.,15.,22.,100.,300.,130.,310.]
        rows[1,:]=[10.,190.,280.,15.,220.,50.,300.,130.,310.]
        topics=tuple(sorted({x for v in HOUSE_TOPICS.values() for x in v}))
        h=topic_houses(topics)
        t=datetime(2000,1,1,12,tzinfo=timezone.utc)
        for reading in OUTCOME_READINGS:
            for nature in NATURE_POLICIES:
                for mercury in MERCURY_POLICIES:
                    masks=topic_masks(rows,h,outcome_reading=reading,nature_policy=nature,mercury_policy=mercury)
                    for i,row in enumerate(rows):
                        snap=Snapshot(t,dict(zip(BODIES,row)),{})
                        for a in range(12):
                            flags=topic_flags(snap,a,outcome_reading=reading,nature_policy=nature,mercury_policy=mercury)
                            occupied={(int(v//30)-a)%12+1 for v in row}
                            expected=([any(j+1 in occupied and h[k,j] for j in range(12)) for k in range(len(h))],
                                      [any(f.positive and topic in f.topics for f in flags) for topic in topics],
                                      [any(f.adverse and topic in f.topics for f in flags) for topic in topics])
                            for actual,want in zip(masks,expected):
                                np.testing.assert_array_equal(actual[i,a],want)

    def test_annual_monthly_formula_matches_engine_all_policies(self):
        natal=dict(zip(BODIES,[0,3,2,1,4,5,6,7,1]))
        for lagna in (0,3,8):
            for level in ("dasha","antardasha"):
                idx=np.arange(0,288,12 if level=="dasha" else 1)
                for policy in ("parent_sign",) if level=="dasha" else SEQUENCE_POLICIES:
                    signs=active_signs(natal,lagna,idx,level=level,sequence_policy=policy)
                    for i,row in zip(idx,signs):
                        for clock,year in (("savana_360",Fraction(360)),("julian_365.25_normalized",Fraction(1461,4))):
                            r=periods_at(int(i)*year/12,lagna=lagna,moon=natal["Moon"],sun=natal["Sun"],
                                         clock=clock,sequence_policy=policy,natal_planet_signs=natal)
                            self.assertEqual(row.tolist(),[x.periods[0 if level=="dasha" else 1].sign for x in r.rings])

    def test_per_event_aggregation_does_not_union_different_topics(self):
        m=np.zeros((2,12,2),dtype=bool)
        m[:,0,0]=True;m[:,1,1]=True;m[1,2,:]=True
        signs=np.array([[0,1,2],[2,1,0]])
        np.testing.assert_array_equal(aggregate(m,signs,"lagna_only"),[[True,False],[True,True]])
        np.testing.assert_array_equal(aggregate(m,signs,"any_admitted_ring"),[[True,True],[True,True]])
        np.testing.assert_array_equal(aggregate(m,signs,"all_admitted_rings"),[[False,False],[False,False]])
        for policy in ("lagna_only","any_admitted_ring","all_admitted_rings"):
            np.testing.assert_array_equal(aggregate(m,signs[:,:1],policy),[[True,False],[True,True]])

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):topic_houses(["not-a-house-topic"])
        with self.assertRaises(ValueError):aggregate(np.zeros((1,12,1)),np.array([[12]]),"lagna_only")


if __name__=="__main__":unittest.main()
