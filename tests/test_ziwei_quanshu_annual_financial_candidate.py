"""Synthetic checks of the bounded annual outcome-direction adapter."""
from __future__ import annotations

import sys
import unittest
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "timing_tests"))

from ziwei_natal_core import MAIN_STARS, natal_core
from ziwei_period_axes import split_event_interval_with_axes
from ziwei_quanshu_annual_financial_candidate import (
    WITNESS, CONTACT_HYPOTHESIS, evaluate_annual_financial_candidate,
    evaluate_partition, evaluate_window,
)

ARM = dict(witness=WITNESS, contact_hypothesis=CONTACT_HYPOTHESIS)


def utc(y,m,d,h=0,minute=0):
    return datetime(y,m,d,h,minute,tzinfo=timezone.utc)


AXES = dict(birthplace_zone="Asia/Shanghai", clock_basis="beijing_utc8",
            calendar_meridian="fixed_120e", late_zi="same_day",
            year_mode="lunar_new_year", leap_policy="same",
            calendar_provider="sxtwl", boundary_provider="sxtwl",
            instant_time_scale="UTC")


class AnnualFinancialCandidateTests(unittest.TestCase):
    def setUp(self):
        self.natal = natal_core(5,11,8,17,3,leap_policy="same")

    def row(self, branch, placements):
        return evaluate_annual_financial_candidate(
            annual_branch=branch, natal_star_branches=placements, **ARM)

    def test_all_12_rows_and_both_directions(self):
        for branch in range(12):
            with self.subTest(branch=branch):
                row = self.row(branch, self.natal.star_branches)
                self.assertEqual(len(row["arms"]), 2)
                self.assertEqual(row["source_scope"], "annual_tai_sui_branch_only")
                self.assertIsNone(row["event_outcome"])
                self.assertIsNone(row["net_direction"])
                self.assertIsNone(row["score"])
                self.assertFalse(row["complete_source_condition_evaluated"])
                self.assertEqual(row["arms"][0]["financial_domain_bound"], branch != 1)
                self.assertTrue(row["arms"][1]["financial_domain_bound"])

    def test_unknown_branch_never_defaults_to_rat(self):
        row=self.row(None,(("Tian Ji",0),))
        self.assertEqual(row["status"], "ABSTAIN_UNKNOWN_ANNUAL_BRANCH")
        self.assertEqual(row["arms"],())

    def test_missing_position_not_false_and_positive_hit_does_not_resolve_other_arm(self):
        row=self.row(0,(("Tian Ji",0),("Zi Wei",None)))
        self.assertIs(row["arms"][0]["bounded_condition"],True)
        self.assertIs(row["arms"][1]["bounded_condition"],None)
        self.assertIn("紫微",row["arms"][1]["missing_placement_tokens"])

    def test_explicit_unknown_and_absent_are_distinct(self):
        placements=tuple((star,1) for star in MAIN_STARS)
        row=self.row(0,placements)
        self.assertEqual(tuple(a["bounded_condition"] for a in row["arms"]), (False,False))
        self.assertEqual(row["status"],"ABSTAIN_NO_BOUNDED_CANDIDATE")
        self.assertTrue(row["arms"][0]["excluded_source_tokens"])
        row=self.row(0,None)
        self.assertEqual(tuple(a["bounded_condition"] for a in row["arms"]), (None,None))

    def test_same_star_in_two_rabbit_witness_groups_not_resolved_by_fit(self):
        row=self.row(3,(("Tai Yin",3),))
        self.assertEqual(tuple(a["bounded_condition"] for a in row["arms"]), (True,True))
        self.assertEqual(row["status"], "BOTH_DIRECTIONAL_CANDIDATES")
        self.assertTrue(row["witness_variants"])
        self.assertIsNone(row["net_direction"])

    def test_ox_generic_favor_not_a_financial_claim(self):
        row=self.row(1,(("Zi Wei",1),))
        self.assertEqual(row["arms"][0]["encountered_source_tokens"],("紫微",))
        self.assertEqual(row["arms"][0]["status"],"ABSTAIN_NO_EXPLICIT_FINANCIAL_CLAIM")

    def test_ambiguous_spelling_not_expanded(self):
        row=self.row(0,(("Lian Zhen",0),))
        self.assertIn("廉真",row["arms"][0]["excluded_source_tokens"])
        self.assertNotIn("廉真",row["arms"][0]["encountered_source_tokens"])

    def test_inconsistent_or_undeclared_inputs_rejected(self):
        for placements in ((("Zi Wei",True),), (("Zi Wei",0),("Zi Wei",1))):
            with self.assertRaises(ValueError):
                self.row(0,placements)
        with self.assertRaises(ValueError):
            evaluate_annual_financial_candidate(
                witness="other",contact_hypothesis=CONTACT_HYPOTHESIS,
                annual_branch=0,natal_star_branches=None)
        with self.assertRaises(ValueError):
            self.row(12,None)

    def test_run_exact_window_across_annual_boundary(self):
        start,end=utc(2020,1,24,15,30),utc(2020,1,24,16,30)
        result=evaluate_window(start,end,self.natal,**AXES,**ARM)
        self.assertEqual({x["year_label"] for x in result["segments"]},{2019,2020})
        self.assertEqual([x["result"]["annual_branch"] for x in result["segments"]],[11,0])
        self.assertEqual(result["segments"][1]["start_utc"],utc(2020,1,24,16))
        self.assertEqual(sum((x["end_utc"]-x["start_utc"] for x in result["segments"]),timedelta()),end-start)
        for row in result["directional_exposure_seconds"].values():
            self.assertEqual(sum(row.values()),3600)
        self.assertIsNone(result["net_direction"])

    def test_partition_rejects_gap_overlap_ambiguous_or_mixed_calendar_arms(self):
        start,end=utc(2020,1,24,15,30),utc(2020,1,24,16,30)
        segs=split_event_interval_with_axes(start,end,self.natal,**AXES)
        bad=(segs[1:], (segs[0],replace(segs[1],start_utc=segs[0].start_utc)),
             (segs[0],replace(segs[1],state=replace(segs[1].state,year_mode="li_chun"))),
             (segs[0],replace(segs[1],state=replace(segs[1].state,calendar_status="transition_ambiguous"))))
        for p in bad:
            with self.assertRaises(ValueError):
                evaluate_partition(start,end,self.natal,p,**ARM)

