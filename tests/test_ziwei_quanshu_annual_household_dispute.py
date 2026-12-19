"""Invented chart tests: source silence is not a negative observation."""
import sys
import unittest
from datetime import datetime, timezone, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "timing_tests"))
from ziwei_natal_core import MAIN_STARS, natal_core
from ziwei_quanshu_annual_household_dispute import (
    DOMAINS, WITNESS, CONTACT_HYPOTHESIS, evaluate_annual_candidate, evaluate_window, score_endpoint_exposure,
)

ARM = dict(witness=WITNESS, contact_hypothesis=CONTACT_HYPOTHESIS)


class HouseholdDisputeTests(unittest.TestCase):
    def row(self, branch, placements):
        return evaluate_annual_candidate(annual_branch=branch,
            natal_star_branches=placements, **ARM)

    def test_domain_map_all_branches_independent_of_placements(self):
        expected = [set((3,4,6,7)), {4}, {7}, set(range(1,11))]
        actual = [set() for _ in DOMAINS]
        for branch in range(12):
            row = self.row(branch, None)
            for i, (key, cell) in enumerate(row["domains"].items()):
                if cell["source_explicit"]:
                    actual[i].add(branch)
                    self.assertEqual(cell["status"], "UNKNOWN_PRINCIPAL_STAR_PLACEMENT")
                else:
                    self.assertEqual(cell["status"], "SOURCE_SILENT_ON_ENDPOINT")
                    self.assertIsNone(cell["condition"])
                    self.assertIsNone(cell["source_group_id"])
        self.assertEqual(actual, expected)

    def test_both_group_hits_do_not_create_other_outcomes(self):
        row = self.row(3, (("Tai Yin",3),))
        self.assertIs(row["domains"]["marriage_related_celebration"]["condition"], True)
        self.assertIs(row["domains"]["official_conflict"]["condition"], True)
        self.assertIsNone(row["domains"]["childbirth_related_celebration"]["condition"])
        self.assertIsNone(row["event_outcome"])
        self.assertIsNone(row["score"])

    def test_generic_success_and_generic_separation_not_explicit_marriage(self):
        for branch in (1,9):
            row = self.row(branch, tuple((s,branch) for s in MAIN_STARS))
            self.assertEqual(row["domains"]["marriage_related_celebration"]["status"],
                             "SOURCE_SILENT_ON_ENDPOINT")
        self.assertIs(self.row(4,(("Tai Yang",4),))["domains"]["household_addition"]["condition"],True)
        self.assertIsNone(self.row(4,(("Tai Yang",4),))["domains"]["childbirth_related_celebration"]["condition"])

    def test_no_hit_with_complete_principal_subset_is_not_no_event(self):
        r = self.row(4, tuple((s,5) for s in MAIN_STARS))
        self.assertIs(r["domains"]["household_addition"]["condition"],False)
        self.assertIsNone(r["event_outcome"])
        self.assertTrue(r["domains"]["household_addition"]["excluded_source_tokens"])

    def test_missing_annual_branch_and_unsupported_witness(self):
        self.assertTrue(all(v["status"]=="UNKNOWN_ANNUAL_BRANCH"
                            for v in self.row(None,None)["domains"].values()))
        with self.assertRaises(ValueError):
            evaluate_annual_candidate(witness="other",contact_hypothesis=CONTACT_HYPOTHESIS,
                                      annual_branch=4,natal_star_branches=None)

    def test_real_calendar_boundary_and_bounded_status_durations(self):
        # 2023 Rabbit to 2024 Dragon; marriage is explicit both years,
        # household addition only after the boundary. No prediction.
        start=datetime(2024,2,9,15,30,tzinfo=timezone.utc)
        end=datetime(2024,2,9,16,30,tzinfo=timezone.utc)
        n=natal_core(5,11,8,17,3,leap_policy="same")
        r=evaluate_window(start,end,n,**ARM,birthplace_zone="Asia/Shanghai",
            clock_basis="beijing_utc8",calendar_meridian="fixed_120e",late_zi="same_day",
            year_mode="lunar_new_year",leap_policy="same",calendar_provider="sxtwl",
            boundary_provider="sxtwl",instant_time_scale="UTC")
        self.assertEqual([s["result"]["annual_branch"] for s in r["segments"]],[3,4])
        for d in DOMAINS:
            self.assertEqual(sum(r["endpoint_duration_seconds"][d].values()),3600)
        self.assertEqual(r["endpoint_duration_seconds"]["household_addition"]["SOURCE_SILENT_ON_ENDPOINT"],1800)
        self.assertEqual(r["endpoint_duration_seconds"]["childbirth_related_celebration"]["SOURCE_SILENT_ON_ENDPOINT"],3600)


    def test_endpoint_diagnostic_silence_and_placement_unknown_separate(self):
        t=datetime(2020,1,1,tzinfo=timezone.utc)
        rows=[self.row(4,(("Tai Yang",4),)), self.row(4,None),
              self.row(3,None), self.row(4,tuple((s,5) for s in MAIN_STARS))]
        r={"start_utc":t,"end_utc":t+timedelta(days=4),"segments":tuple(
            {"start_utc":t+timedelta(days=i),"end_utc":t+timedelta(days=i+1),"result":row}
             for i,row in enumerate(rows))}
        score=score_endpoint_exposure(r,endpoint="household_addition",
             event_windows=((0,1),),quiet_windows=((1.5,3.5),))
        self.assertEqual(score["horizon_source_silent_fraction"],.25)
        self.assertEqual(score["horizon_unknown_contact_fraction"],.25)
        self.assertEqual(score["quiet_lower"]["active_fraction"],0)
        self.assertEqual(score["quiet_upper"]["active_fraction"],.75)
        self.assertEqual(score["quiet_source_silent"]["active_fraction"],.5)
        self.assertEqual(score["quiet_unknown_contact"]["active_fraction"],.25)
        self.assertEqual(score["event_diagnostic"]["supported_shifts"],2)
        self.assertFalse(score["calibrated_inference"])
        missing=score_endpoint_exposure(r,endpoint="household_addition",
             event_windows=((2,1),),quiet_windows=())
        self.assertEqual(missing["event_diagnostic"]["status"],"ABSTAIN_OBSERVED_PARTIAL_SUPPORT")
        self.assertIsNone(missing["quiet_lower"])
        with self.assertRaises(ValueError):
            score_endpoint_exposure(r,endpoint="household_addition",
                event_windows=((0,1),),quiet_windows=((.5,2),))
