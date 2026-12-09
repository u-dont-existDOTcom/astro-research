"""Invented-input tests; optional Moira smoke is separate from unit tests."""
from datetime import datetime,timedelta,timezone
from fractions import Fraction as F
from pathlib import Path
import sys,unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from bphs_sudarshana_entry import Snapshot,entry_windows,nature_at,topic_flags,HOUSE_TOPICS

T=datetime(2000,1,1,12,tzinfo=timezone.utc)
PROV=dict(provider="synthetic",build_label="unit-test",ayanamsa="invented",node_mode="mean")
LONS=dict(Sun=10.,Moon=100.,Mars=80.,Mercury=15.,Jupiter=220.,Venus=50.,Saturn=300.,Rahu=130.,Ketu=310.)
NATAL=Snapshot(T,LONS,PROV,240.)


def options(**overrides):
    args=dict(level="antardasha",clock="savana_360",sequence_policy="parent_sign",
              outcome_reading="els_translation",nature_policy="chapter3_natural",mercury_policy="same_sign_malefic_sensitivity")
    args.update(overrides)
    return args


class EntryTests(unittest.TestCase):
    def test_clipping_and_exact_entry(self):
        calls=[]
        def provider(t):
            calls.append(t);return Snapshot(t,LONS,PROV)
        items=list(entry_windows(T,NATAL,F(10),F(65),provider=provider,**options()))
        self.assertEqual(calls,[T,T+timedelta(days=30),T+timedelta(days=60)])
        self.assertEqual(len(items),9)
        self.assertEqual([(r.visible_start,r.visible_end) for r in items[::3]],
                         [(F(10),F(30)),(F(30),F(60)),(F(60),F(65))])
        self.assertEqual([r.ring for r in items[:3]],["lagna","moon","sun"])
        self.assertEqual([r.period.sign for r in items[:3]],[8,3,0])
        self.assertTrue(all(x.entry.instant==calls[i//3] for i,x in enumerate(items)))

    def test_five_hour_boundary(self):
        calls=[]
        def provider(t):
            calls.append(t);return Snapshot(t,LONS,PROV)
        list(entry_windows(T,NATAL,F(1,24),F(11,24),provider=provider,**options(level="vidasha")))
        self.assertEqual(calls,[T,T+timedelta(hours=5),T+timedelta(hours=10)])

    def test_lagna_only_when_birth_anchors_overlap(self):
        n=Snapshot(T,LONS,PROV,0.)
        result=list(entry_windows(T,n,F(0),F(2),provider=lambda t:Snapshot(t,LONS,PROV),**options()))
        self.assertEqual([r.ring for r in result],["lagna"])

    def test_nature_policies_and_source_scope(self):
        s=Snapshot(T,LONS,PROV)
        a=nature_at(s,0,nature_policy="chapter3_natural",mercury_policy="same_sign_malefic_sensitivity")
        self.assertEqual(a["Moon"],"benefic")
        self.assertEqual(a["Mercury"],"malefic")
        b=nature_at(s,0,nature_policy="chapter74_sun_exaltation_sensitivity",mercury_policy="unknown")
        self.assertEqual(b["Sun"],"benefic")
        self.assertEqual(b["Mercury"],"unclassified")
        c=nature_at(s,1,nature_policy="chapter74_sun_exaltation_sensitivity",mercury_policy="unknown")
        self.assertEqual(c["Sun"],"unclassified") # exalted Sun: adverse exemption

    def test_topics_are_not_exact_events(self):
        self.assertIn("family/children",HOUSE_TOPICS[5])
        self.assertNotIn("birth/child",HOUSE_TOPICS[5])
        self.assertIn("family/parent",HOUSE_TOPICS[10])
        self.assertNotIn("family/parent",HOUSE_TOPICS[9])
        fs=topic_flags(Snapshot(T,LONS,PROV),0,outcome_reading="els_translation",
                       nature_policy="chapter3_natural",mercury_policy="unknown")
        self.assertEqual(len(fs),12)
        self.assertEqual(fs[9].source_verse,"11.11")
        self.assertFalse(any("birth/child" in f.topics for f in fs))

    def test_epoch_and_frame_mismatch_fail(self):
        for provider in (
            lambda t:Snapshot(t+timedelta(days=1),LONS,PROV),
            lambda t:Snapshot(t,LONS,{**PROV,"ayanamsa":"different"}),
        ):
            with self.assertRaises(ValueError):
                list(entry_windows(T,NATAL,F(0),F(1),provider=provider,**options()))
        with self.assertRaises(ValueError):
            list(entry_windows(T.replace(tzinfo=None),NATAL,F(0),F(1),provider=lambda t:Snapshot(t,LONS,PROV),**options()))
        with self.assertRaises(ValueError):
            list(entry_windows(T,Snapshot(T,LONS,{},240.),F(0),F(1),provider=lambda t:Snapshot(t,LONS,{}),**options()))

if __name__=="__main__":
    unittest.main()
