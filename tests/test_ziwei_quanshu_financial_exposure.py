"""Synthetic route from Quanshu annual candidate to endpoint exposure."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys
import copy
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "timing_tests"))

from kalachakra_event_scoring import shifted_event_scores
from ziwei_natal_core import natal_core
from ziwei_quanshu_annual_financial_candidate import (
    AXIS_FIELDS, CONTACT_HYPOTHESIS, WITNESS,
    evaluate_annual_financial_candidate, evaluate_window,
)
from ziwei_quanshu_financial_exposure import (
    CHANNELS, OTHER, partition_exposures, score_financial_exposure,
)

FAVOR, ADVERSE = CHANNELS
ARM = dict(witness=WITNESS, contact_hypothesis=CONTACT_HYPOTHESIS)
AXES = dict(birthplace_zone="Asia/Shanghai", clock_basis="beijing_utc8",
            calendar_meridian="fixed_120e", late_zi="same_day",
            year_mode="lunar_new_year", leap_policy="same",
            calendar_provider="sxtwl", boundary_provider="sxtwl",
            instant_time_scale="UTC")


class FinancialExposureTests(unittest.TestCase):
    def setUp(self):
        self.natal = natal_core(5,11,8,17,3,leap_policy="same")
        self.start = datetime(2000,1,1,tzinfo=timezone.utc)
        # Deliberately compressed invented chronology, not historical annual dates.
        cuts = [0,1.5,2.5,3.5,4.5,5,6]
        self.data = dict(start_utc=self.start, end_utc=self.start+timedelta(days=6),
                         calendar_arm=dict.fromkeys(AXIS_FIELDS,"synthetic"))
        self.data["segments"] = tuple(dict(
            start_utc=self.start+timedelta(days=a),
            end_utc=self.start+timedelta(days=b),
            result=evaluate_annual_financial_candidate(
                annual_branch=branch,natal_star_branches=self.natal.star_branches,**ARM))
            for branch,(a,b) in enumerate(zip(cuts,cuts[1:])))

    def score(self,events,quiet=()):
        return score_financial_exposure(self.data,events,quiet)

    def test_known_and_unknown_fractional_bounds_and_independent_directions(self):
        r = self.score([(FAVOR,0,1),(ADVERSE,5,1),(OTHER,3,1)], [(1,3)])
        self.assertEqual(r["out_of_domain_events_excluded"],1)
        self.assertIsNone(r["net_direction"])
        self.assertFalse(r["empirical_validation"])
        f,a = (r["directions"][d] for d in CHANNELS)
        self.assertEqual(f["events"]["supported_shifts"],4)
        self.assertAlmostEqual(f["events"]["mean_exposure"],.75)
        self.assertAlmostEqual(f["events"]["excess"],.25)
        self.assertAlmostEqual(f["events"]["shift_exceedance_fraction"],.75)
        self.assertAlmostEqual(f["quiet"]["known_active_days"],1)
        self.assertAlmostEqual(f["quiet"]["unknown_days"],1)
        self.assertAlmostEqual(f["quiet"]["possible_active_upper_fraction"],1)
        self.assertEqual(a["events"]["supported_shifts"],6)
        self.assertAlmostEqual(a["events"]["mean_exposure"],1/3)
        self.assertAlmostEqual(a["events"]["shift_exceedance_fraction"],1/6)
        self.assertEqual(a["quiet"]["known_active_days"],0)

    def test_unknown_observed_is_not_zero_or_rankable(self):
        f = self.score([(FAVOR,1,1)])["directions"][FAVOR]["events"]
        self.assertEqual(f["status"],"ABSTAIN_OBSERVED_PARTIAL_SUPPORT")
        self.assertAlmostEqual(f["observed_lower"],.5)
        self.assertAlmostEqual(f["observed_upper"],1)
        self.assertAlmostEqual(f["event_coverage"][0]["known_fraction"],.5)
        self.assertIsNone(f["z"])
        self.assertIsNone(f["excess"])

    def test_common_shift_complete_support_intersection_and_constant(self):
        f = self.score([(FAVOR,0,1),(FAVOR,3,1)])["directions"][FAVOR]["events"]
        self.assertEqual(f["supported_shifts"],2)
        self.assertEqual(f["status"],"UNRANKABLE_CONSTANT_SHIFT_EXPOSURE")
        self.assertIsNone(f["z"])
        self.assertIsNone(f["shift_exceedance_fraction"])
        self.assertEqual(f["excess"],0)

    def test_full_support_matches_existing_common_shift_engine(self):
        n, spans=partition_exposures(self.data)
        ref=shifted_event_scores([spans[ADVERSE]["active"]],[(5,1)],n)
        new=self.score([(ADVERSE,5,1)])["directions"][ADVERSE]["events"]
        self.assertEqual(new["status"],"DESCRIPTIVE_COMMON_SHIFT_COMPARISON")
        for k in ("observed","z","mean_exposure","excess","shift_exceedance_fraction"):
            self.assertAlmostEqual(new[k],ref[k])

    def test_no_matching_endpoints_never_emits_a_rank(self):
        d=self.score([(OTHER,0,1)])["directions"]
        for row in d.values():
            self.assertEqual(row["events"]["status"],"ABSTAIN_NO_MATCHING_ENDPOINTS")
            self.assertIsNone(row["events"]["z"])
            self.assertIsNone(row["quiet"])

    def test_inconsistent_event_or_quiet_inputs_fail_closed(self):
        for ev,q in (([(FAVOR,True,1)],()), ([(FAVOR,0,0)],()),
                     ([("other",0,1)],()), ([(FAVOR,5,2)],()),
                     ([(FAVOR,0,1)],[(.5,1.5)]),
                     ([],[(3,4),(2,3)]),( [], [(2,4),(3,5)])):
            with self.subTest(ev=ev,q=q), self.assertRaises(ValueError):
                self.score(ev,q)

    def test_invalid_partition_rejected(self):
        for edit in ("gap","source","end"):
            d=copy.deepcopy(self.data)
            if edit=="gap": d["segments"]=d["segments"][1:]
            elif edit=="source": d["segments"][0]["result"]["witness"]="other"
            else: d["end_utc"]+=timedelta(hours=1)
            with self.subTest(edit=edit),self.assertRaises(ValueError):
                partition_exposures(d)

    def test_real_calendar_annual_boundary_but_invented_person_and_event(self):
        start=datetime(2020,1,23,12,tzinfo=timezone.utc)
        end=start+timedelta(days=4)
        p=evaluate_window(start,end,self.natal,**AXES,**ARM)
        score=score_financial_exposure(p,[(FAVOR,1,1)],[(0,1)])
        f=score["directions"][FAVOR]
        self.assertAlmostEqual(f["events"]["observed"],20/24)
        self.assertAlmostEqual(f["events"]["horizon_active_fraction"],68/96)
        self.assertEqual(f["quiet"]["known_active_days"],0)
        self.assertEqual(f["events"]["supported_shifts"],4)
