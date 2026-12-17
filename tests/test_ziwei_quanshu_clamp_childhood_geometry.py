import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"/"timing_tests"))
from ziwei_quanshu_source_diagnostics import (paired_flank_candidate,clamp_fixture_comparisons,
    childhood_literal_placement,childhood_adjacent_endpoint_diagnostic)

class GeometryTests(unittest.TestCase):
    def test_all_rotations_and_placements(self):
        for t in range(12):
            for a in range(12):
                for b in range(12):
                    expected=((a-t)%12,(b-t)%12) in ((1,11),(11,1))
                    self.assertEqual(paired_flank_candidate(target_branch=t,actor_a_branch=a,
                                                            actor_b_branch=b),expected)
        with self.assertRaises(ValueError):
            paired_flank_candidate(target_branch=True,actor_a_branch=0,actor_b_branch=2)

    def test_textual_clamp_example_contradiction(self):
        rows=clamp_fixture_comparisons()
        self.assertEqual(len(rows),8)
        self.assertEqual(sum(r["paired_flank_candidate_match"] for r in rows),7)
        r=next(r for r in rows if not r["paired_flank_candidate_match"])
        self.assertEqual((r["fixture_id"],r["source_line"],r["target_branch"],r["actor_b_branch"]),
                         ("jie_kong_anomaly",771,11,11))
        self.assertTrue(all(r["reported_as_clamp"] and r["event_outcome"] is None and
                            r["star_layer"] is None for r in rows))

    def test_literal_childhood_no_interpolation(self):
        expected=[0,4,5,2,10,8]+[None]*8+[0]
        self.assertEqual([childhood_literal_placement(i)["named_house_index"] for i in range(1,16)],expected)
        self.assertEqual({r["candidate_age15_house_index"] for r in childhood_adjacent_endpoint_diagnostic()},{5,11})
        self.assertTrue(all(not r["match"] for r in childhood_adjacent_endpoint_diagnostic()))
        with self.assertRaises(ValueError): childhood_literal_placement(16)

if __name__=="__main__": unittest.main()
