from datetime import datetime,timezone
from fractions import Fraction
import unittest
import numpy as np

from tools.timing_tests.lilly_printed_age_support import (
    N,ARMS,ROUNDINGS,arcminutes,availability,contrast_weights,offset_curve,bounds,evaluate_chart,summarize,
)
from tools.timing_tests.intervals import event_window_means,circular_shift_window_means


class PrintedAgeSupportTests(unittest.TestCase):
    def test_explicit_rounding_edges(self):
        for a,f,h in ((0.6416666666666667,38,39),(90.99166666666667,5459,5460),(359.9999,21599,21600)):
            self.assertEqual(arcminutes(a,"floor"),f)
            self.assertEqual(arcminutes(a,"nearest_half_up"),h)
        self.assertEqual(availability(39),"unresolved_minute")
        self.assertEqual(availability(5460),"outside_table")
        with self.assertRaises(ValueError):
            arcminutes(360,"floor")

    def test_contrast_weights_match_original_scoring(self):
        windows=[(0,3),(4,2)]
        shifts=np.array([1,4,6])
        w=contrast_weights(7,windows,shifts)
        curve=np.arange(7)/6
        self.assertAlmostEqual(curve@w["observed"],event_window_means(curve,windows).mean())
        self.assertAlmostEqual(curve@w["mean_shift"],circular_shift_window_means(curve,windows,shifts).mean())
        self.assertAlmostEqual(w["contrast"].sum(),0)
        self.assertAlmostEqual(w["tv"],np.abs(w["contrast"]).sum()/2)

    def test_bound_covers_extreme_completions(self):
        w=contrast_weights(7,[(1,2)],np.array([2,4]))
        known=np.linspace(0,.5,7)
        e=float(known@w["contrast"])
        lo,hi=bounds(e,2,4,w["tv"])
        self.assertAlmostEqual(lo,(known+.5*(w["contrast"]<0))@w["contrast"])
        self.assertAlmostEqual(hi,(known+.5*(w["contrast"]>0))@w["contrast"])
        self.assertEqual(bounds(.1,0,4,1),[.1,.1])

    def test_common_mask_and_full_known_controls(self):
        arcs=np.array([.6416666666666667,90.99166666666667,10,110]+[20]*24)
        day=np.arange(8000,dtype=float)
        w=contrast_weights(len(day),[(3650,5)],np.array([300,500]))
        birth=datetime(2000,1,1,tzinfo=timezone.utc)
        row=evaluate_chart(arcs,birth,0,day,w)
        self.assertEqual(row["common_count"],25)
        self.assertEqual(set(row["arms"]),set(ARMS))
        floor=row["arms"]["floor/naibod_printed_365"]
        nearest=row["arms"]["nearest_half_up/naibod_printed_365"]
        self.assertEqual(floor["known_count"],27)
        self.assertEqual(nearest["known_count"],25)
        self.assertEqual(row["arms"]["floor/ptolemy_continuous_tropical"]["known_count"],N)
        self.assertEqual(summarize([row,row])["full_8_analytic_max"]["definite_at_least_reference"],1)
        self.assertEqual(summarize([row,row])["full_14_arm_max"]["possible_at_least_reference"],1)

    def test_no_support_not_a_zero_prediction(self):
        day=np.arange(3000)
        w=contrast_weights(len(day),[(0,2)],np.array([1,2]))
        row=evaluate_chart([120]*N,datetime(2000,1,1,tzinfo=timezone.utc),0,day,w)
        self.assertEqual(row["common_count"],0)
        self.assertIsNone(row["arms"]["floor/naibod_printed_365"]["matched"])
        self.assertEqual(row["arms"]["floor/naibod_printed_365"]["full_excess_bounds"],[-w["tv"],w["tv"]])
        self.assertEqual(evaluate_chart(None,None,None,None,None)["status"],"geometry_unavailable")

    def test_valid_outside_horizon_is_zero(self):
        curve,inside=offset_curve([5000],0,np.arange(100),N)
        self.assertEqual(inside,0)
        np.testing.assert_array_equal(curve,0)
