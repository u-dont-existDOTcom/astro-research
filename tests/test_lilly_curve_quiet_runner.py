import unittest
from tools.timing_tests.run_lilly_curve_quiet_exposure import summarize,ARMS,METRIC


class QuietRunnerSummaryTests(unittest.TestCase):
    def test_complete_rectangle_and_missing_quiet(self):
        r={a:{METRIC:None} for a in ARMS}
        self.assertIsNone(summarize([r,r])["complete_max"])
        a,b=ARMS[:2]
        r1={**r,a:{METRIC:.4},b:{METRIC:.9}}
        r2={**r,a:{METRIC:.5},b:{METRIC:None}}
        x=summarize([r1,r2])
        self.assertEqual(x["complete_arms"],[a])
        self.assertEqual(x["complete_max"]["decoys_at_least_reference"],1)
        self.assertEqual(x["per_arm"][b]["available_decoys"],0)
