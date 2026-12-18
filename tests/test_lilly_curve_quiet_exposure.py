import unittest

import numpy as np

from tools.timing_tests.lilly_curve_quiet_exposure import (
    curve_quiet_exposure, record_curve_quiet_exposure,
)


class LillyCurveQuietExposureTests(unittest.TestCase):
    def test_union_day_and_equal_window_estimands(self):
        curve = [1,1,0,1,0,0.5,0.5,0.5,1,0]
        result = curve_quiet_exposure(curve, [(0,1),(1,3)], [(4,4),(5,7)], [(8,8)], quantiles=())
        self.assertEqual(result["event"]["days"],4)
        self.assertEqual(result["event"]["count"],2)
        self.assertAlmostEqual(result["event"]["equal_window_mean"],(1+2/3)/2)
        self.assertAlmostEqual(result["event"]["mean_activation"],.75)
        self.assertEqual(result["confirmed_quiet"]["days"],4)
        self.assertAlmostEqual(result["confirmed_quiet"]["mean_activation"],.375)
        self.assertAlmostEqual(result["confirmed_quiet"]["equal_window_mean"],.25)
        self.assertAlmostEqual(result["confirmed_quiet"]["activation_day_equivalents"],1.5)
        self.assertAlmostEqual(result["event_union_day_minus_quiet_day_mean"],.375)
        self.assertAlmostEqual(result["event_equal_window_minus_quiet_day_mean"],(1+2/3)/2-.375)
        self.assertAlmostEqual(result["event_equal_window_minus_quiet_equal_window_mean"],(1+2/3)/2-.25)
        self.assertEqual(result["explicit_uncertain"]["days"],1)
        self.assertEqual(result["unrecorded"]["days"],1)

    def test_confirmed_quiet_alert_clip_and_unknown(self):
        curve = [.1,.9,.9,.9,.1,.9,.1,.9,.1,.1]
        r = curve_quiet_exposure(curve, [(1,1)], [(2,4)], [(5,5)], quantiles=(.8,))
        a = r["alert_diagnostics"][0]
        self.assertEqual(a["alert_days"],5)
        self.assertEqual(a["event_windows_with_alert"],1)
        self.assertEqual(a["confirmed_quiet_metrics"]["quiet_days_with_alert"],2)
        self.assertEqual(a["confirmed_quiet_metrics"]["quiet_alert_episodes"],1)
        self.assertEqual(a["confirmed_quiet_metrics"]["quiet_global_episodes_also_overlapping_scored_events"],1)
        self.assertEqual(a["explicit_uncertain_alert_days"],1)
        self.assertEqual(a["unrecorded_alert_days"],1)
        self.assertAlmostEqual(a["event_window_alert_fraction_minus_quiet_day_fraction"],1/3)

    def test_no_quiet_refuses_contrast_not_zero(self):
        r = curve_quiet_exposure([0,1,.5,0],[(1,1)],(),[(2,2)])
        self.assertIsNone(r["confirmed_quiet"])
        self.assertIsNone(r["event_equal_window_minus_quiet_day_mean"])
        self.assertIsNone(r["event_union_day_minus_quiet_day_mean"])
        for a in r["alert_diagnostics"]:
            self.assertIsNone(a["confirmed_quiet_metrics"])
            self.assertIsNone(a["event_window_alert_fraction_minus_quiet_day_fraction"])

    def test_constant_curve_keeps_continuous_burden_but_no_alerts(self):
        r=curve_quiet_exposure([.25]*5,[(0,2)],[(2,3)])
        self.assertAlmostEqual(r["confirmed_quiet"]["mean_activation"],.25)
        self.assertEqual(r["event_equal_window_minus_quiet_day_mean"],0)
        self.assertTrue(all(a["alert_days"]==0 for a in r["alert_diagnostics"]))

    def test_validation(self):
        for curve in ([1.1,0],[-.1,0],[float("nan"),0],[],[[0,0]]):
            with self.subTest(curve=curve),self.assertRaises(ValueError):
                curve_quiet_exposure(curve,[(0,1)])
        for events,quiet,uncertain in [
            ([],[],[]), ([(0,0)],[],[]), ([(True,1)],[],[]), ([(0.0,1)],[],[]),
            ([(0,1)],[(0,1)],[]), ([(0,1)],[(1,2)],[(2,2)]),
            ([(0,1)],[(1,1),(1,2)],[]), ([(0,1)],[],[(2,3),(3,3)]),
        ]:
            with self.subTest(events=events,quiet=quiet,uncertain=uncertain),self.assertRaises(ValueError):
                curve_quiet_exposure([0,.1,.3,.8],events,quiet,uncertain)
        for q in ((0,), (1,),(.9,.9),(float("nan"),)):
            with self.assertRaises(ValueError):
                curve_quiet_exposure([0,1],[(0,1)],quantiles=q)

    def test_dated_adapter_requires_owner_confirmation(self):
        dates={f"2000-01-0{i}":i-1 for i in range(1,6)}
        events=[{"start":"2000-01-01","end":"2000-01-01"}]
        quiet=[{"start":"2000-01-02","end":"2000-01-03","status":"owner_confirmed_quiet",
                "confirmed_by":"owner","source":"invented test record"}]
        uncertain=[{"date":"2000-01-04"}]
        r=record_curve_quiet_exposure([1,.2,.4,.9,0],dates,events,quiet,uncertain)
        self.assertAlmostEqual(r["confirmed_quiet"]["mean_activation"],.3)
        self.assertEqual(r["explicit_uncertain"]["days"],1)
        for change in ({"status":"unknown"},{"confirmed_by":"other"},{"source":""}):
            with self.assertRaises(ValueError):
                record_curve_quiet_exposure([1,.2,.4,.9,0],dates,events,[quiet[0]|change],uncertain)
