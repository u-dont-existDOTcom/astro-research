"""Exact event-window partitioning tests; invented natal chart only."""
from __future__ import annotations

import sys
import unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "timing_tests"))

from ziwei_natal_core import natal_core
from ziwei_period_intervals import (
    civil_date_range_intervals, exposure_seconds, period_overlays_for_state,
    period_state, split_event_interval,
)
from ziwei_period_axes import (
    period_state_with_axes, period_states_with_axes,
    split_event_interval_with_axes,
)


def utc(y,m,d,h=0,minute=0):
    return datetime(y,m,d,h,minute,tzinfo=timezone.utc)


class PeriodIntervalTests(unittest.TestCase):
    def setUp(self):
        self.natal = natal_core(5, 11, 8, 17, 3, leap_policy="same")

    def _split(self, start, end, **overrides):
        options = dict(
            birthplace_zone="Asia/Shanghai", clock_basis="beijing_reference",
            late_zi="next_day", year_mode="lunar_new_year",
            leap_policy="same", calendar_provider="sxtwl",
            boundary_provider="sxtwl",
        )
        options.update(overrides)
        return split_event_interval(start,end,self.natal,**options)

    def test_late_zi_lunar_new_year_exact_split(self):
        # 22:30 -> 02:30 Beijing spans the next-day late-Zi and year boundary.
        segments = self._split(utc(2020,1,24,14,30),utc(2020,1,24,18,30))
        self.assertEqual(sum((s.end_utc-s.start_utc for s in segments),timedelta()),
                         timedelta(hours=4))
        states = [s.state for s in segments]
        self.assertEqual(states[0].year_label,2019)
        self.assertEqual(states[0].lunar_day,30)
        self.assertEqual(states[1].year_label,2020)
        self.assertEqual(states[1].lunar_day,1)
        self.assertEqual(states[1].hour_branch,0)
        self.assertEqual(states[-1].hour_branch,1)
        self.assertEqual(segments[1].start_utc,utc(2020,1,24,15,0))
        self.assertEqual(segments[-1].start_utc,utc(2020,1,24,17,0))

    def test_same_day_and_next_day_boundaries_are_different(self):
        start,end=utc(2020,1,24,14,30),utc(2020,1,24,17,30)
        same=self._split(start,end,late_zi="same_day")
        nxt=self._split(start,end,late_zi="next_day")
        self.assertEqual(same[0].state.lunar_day,30)
        self.assertEqual(nxt[0].state.lunar_day,30)
        self.assertEqual(same[2].start_utc,utc(2020,1,24,16,0))
        self.assertEqual(nxt[1].start_utc,utc(2020,1,24,15,0))
        self.assertEqual(same[2].state.year_label,2020)
        self.assertEqual(nxt[1].state.year_label,2020)

    def test_exact_lichun_boundary_splits_inside_the_day(self):
        segments=self._split(utc(2020,2,4,8,30),utc(2020,2,4,10,0),
                             year_mode="li_chun")
        self.assertEqual(segments[0].state.year_label,2019)
        self.assertEqual(segments[-1].state.year_label,2020)
        self.assertGreater(segments[1].start_utc,segments[0].start_utc)
        self.assertLess(segments[1].start_utc,utc(2020,2,4,10,0))

    def test_split15_leap_month_changes_at_lunar_day_16(self):
        # 2020 leap fourth month: day 15 -> day 16 at Beijing midnight.
        segments=self._split(utc(2020,6,6,14,30),utc(2020,6,6,16,30),
                             leap_policy="split15")
        self.assertEqual(segments[0].state.lunar_day,15)
        self.assertEqual(segments[0].state.effective_month,4)
        self.assertEqual(segments[-1].state.lunar_day,16)
        self.assertEqual(segments[-1].state.effective_month,5)

    def test_dst_transition_is_an_exact_period_boundary(self):
        segments=self._split(utc(2020,3,8,6,30),utc(2020,3,8,8,30),
                             birthplace_zone="America/New_York",
                             clock_basis="birthplace_wall")
        self.assertEqual(sum(s.duration_seconds for s in segments),7200)
        before=segments[0].state.hour_branch
        after=segments[-1].state.hour_branch
        self.assertEqual(before,1) # Chou, local 01:30
        self.assertEqual(after,2)  # Yin, local 04:30
        self.assertTrue(any(s.start_utc==utc(2020,3,8,7,0) for s in segments))

    def test_date_only_windows_preserve_23_and_25_hour_days(self):
        spring=civil_date_range_intervals(
            date(2020,3,8),
            date(2020,3,8),"America/New_York")
        fall=civil_date_range_intervals(
            date(2020,11,1),
            date(2020,11,1),"America/New_York")
        self.assertEqual(len(spring),1)
        self.assertEqual(len(fall),1)
        self.assertEqual((spring[0][1]-spring[0][0]).total_seconds(),23*3600)
        self.assertEqual((fall[0][1]-fall[0][0]).total_seconds(),25*3600)

    def test_exact_exposure_conserves_uncertain_window(self):
        start,end=utc(2020,1,24,14,30),utc(2020,1,25,3,30)
        segments=self._split(start,end)
        for level in ("annual","month","day","hour"):
            totals=exposure_seconds(segments,level=level)
            self.assertAlmostEqual(sum(totals.values()),(end-start).total_seconds())
            self.assertTrue(all(v>0 for v in totals.values()))
        self.assertGreater(len(exposure_seconds(segments,level="hour")),1)

    def test_decade_boundary_is_kept_inside_the_uncertain_event_window(self):
        segments=self._split(
            utc(2033,1,30,14,30),utc(2033,1,30,17,30),
            birth_year_label=2019,gender="male")
        self.assertEqual(segments[0].state.decade_index,0)
        self.assertEqual(segments[0].state.virtual_age,14)
        self.assertEqual(segments[1].start_utc,utc(2033,1,30,15,0))
        self.assertEqual(segments[1].state.virtual_age,15)
        self.assertEqual(segments[1].state.decade_index,1)
        exposure=exposure_seconds(segments,level="decade")
        self.assertIn((0,5,5),exposure)
        self.assertIn((1,4,4),exposure)

    def test_2057_midnight_lunar_month_conflict_stays_as_two_interval_arms(self):
        instant=utc(2057,9,28,12)
        a=period_state(instant,self.natal,birthplace_zone="Asia/Shanghai",
            clock_basis="beijing_reference",late_zi="same_day",
            year_mode="lunar_new_year",leap_policy="same",
            calendar_provider="sxtwl",boundary_provider="sxtwl")
        b=period_state(instant,self.natal,birthplace_zone="Asia/Shanghai",
            clock_basis="beijing_reference",late_zi="same_day",
            year_mode="lunar_new_year",leap_policy="same",
            calendar_provider="lunar-python",boundary_provider="lunar-python")
        self.assertEqual((a.signed_lunar_month,a.lunar_day),(9,1))
        self.assertEqual((b.signed_lunar_month,b.lunar_day),(8,30))
        end=utc(2057,9,29,12)
        for provider,expected in (("sxtwl",(9,2)),("lunar-python",(9,1))):
            segments=self._split(instant,end,late_zi="same_day",
                                 calendar_provider=provider,
                                 boundary_provider=provider)
            self.assertEqual((segments[-1].state.signed_lunar_month,
                              segments[-1].state.lunar_day),expected)
            self.assertEqual(sum(x.duration_seconds for x in segments),86400)

    def test_provider_and_year_modes_remain_separate(self):
        a=period_state(utc(2020,1,24,15,30),self.natal,
            birthplace_zone="Asia/Shanghai",clock_basis="beijing_reference",
            late_zi="next_day",year_mode="lunar_new_year",leap_policy="same",
            calendar_provider="sxtwl",boundary_provider="sxtwl")
        b=period_state(utc(2020,1,24,15,30),self.natal,
            birthplace_zone="Asia/Shanghai",clock_basis="beijing_reference",
            late_zi="next_day",year_mode="lunar_new_year",leap_policy="same",
            calendar_provider="lunar-python",boundary_provider="lunar-python")
        self.assertEqual((a.year_label,a.lunar_year,a.signed_lunar_month,a.lunar_day,
                          a.day_ganzhi,a.hour_ganzhi,a.dou_jun_branch,a.month_life_branch,
                          a.day_life_branch,a.hour_life_branch),
                         (b.year_label,b.lunar_year,b.signed_lunar_month,b.lunar_day,
                          b.day_ganzhi,b.hour_ganzhi,b.dou_jun_branch,b.month_life_branch,
                          b.day_life_branch,b.hour_life_branch))
        self.assertNotEqual(a.calendar_provider,b.calendar_provider)
        c=period_state(utc(2020,1,24,15,30),self.natal,
            birthplace_zone="Asia/Shanghai",clock_basis="beijing_reference",
            late_zi="next_day",year_mode="li_chun",leap_policy="same",
            calendar_provider="sxtwl",boundary_provider="sxtwl")
        self.assertNotEqual(a.year_label,c.year_label)

    def test_all_time_cycle_transformations_bind_to_distinct_period_palaces(self):
        state=period_state(utc(2024,6,1,12),self.natal,
            birthplace_zone="Asia/Shanghai",clock_basis="beijing_reference",
            late_zi="next_day",year_mode="lunar_new_year",leap_policy="same",
            calendar_provider="sxtwl",boundary_provider="sxtwl",
            birth_year_label=2019,gender="male",
            decade_start_variant="classical_adjacent_palace")
        self.assertEqual(state.virtual_age,6)
        self.assertEqual(state.decade_index,0)
        overlays=period_overlays_for_state(
            state,self.natal,transformation_witness="quanshu_vol2_transcription",
            kui_yue_witness="iztro_ncc_manual",include_flow_qu=True)
        self.assertIsNotNone(overlays.decade)
        self.assertEqual(overlays.decade.scope,"decade")
        self.assertEqual(overlays.annual.scope,"annual")
        self.assertEqual(overlays.month_five_tigers.scope,"month")
        self.assertEqual(overlays.month_palace_stem.scope,"month")
        self.assertEqual(overlays.day.scope,"day")
        self.assertEqual(overlays.hour.scope,"hour")
        for layer in (overlays.decade,overlays.annual,overlays.month_five_tigers,
                      overlays.month_palace_stem,overlays.day,overlays.hour):
            self.assertEqual(len(layer.transformations),4)
        self.assertEqual(len(overlays.annual.mobile),8)
        self.assertEqual(len(overlays.decade.mobile),8)
        for layer in (overlays.month_five_tigers,overlays.month_palace_stem,overlays.day):
            self.assertEqual(tuple(x.star for x in layer.mobile),("wen_chang","wen_qu"))
        self.assertEqual(overlays.hour.mobile,())
        no_qu=period_overlays_for_state(
            state,self.natal,transformation_witness="quanshu_vol2_transcription",
            kui_yue_witness="iztro_ncc_manual",include_flow_qu=False)
        for layer in (no_qu.month_five_tigers,no_qu.month_palace_stem,no_qu.day):
            self.assertEqual(tuple(x.star for x in layer.mobile),("wen_chang",))
        self.assertNotEqual(overlays.month_five_tigers.stem,
                            overlays.month_palace_stem.stem)

    def test_utc_interval_adapter_refuses_historical_ut1_li_chun_boundary(self):
        with self.assertRaises(ValueError):
            period_state(utc(1917,12,7,16,1),self.natal,
                birthplace_zone="Asia/Shanghai",clock_basis="beijing_reference",
                late_zi="same_day",year_mode="li_chun",leap_policy="same",
                calendar_provider="sxtwl",boundary_provider="sxtwl")

    def test_period_state_keeps_clock_and_calendar_meridian_independent(self):
        instant=utc(2020,1,14,16,30)
        fixed=period_state_with_axes(
            instant,self.natal,birthplace_zone="Africa/Dakar",
            clock_basis="local_mean_solar",calendar_meridian="fixed_120e",
            late_zi="same_day",year_mode="lunar_new_year",leap_policy="same",
            calendar_provider="sxtwl",boundary_provider="sxtwl",
            birthplace_longitude=80,
        )
        local_date=period_state_with_axes(
            instant,self.natal,birthplace_zone="Africa/Dakar",
            clock_basis="local_mean_solar",calendar_meridian="birthplace_civil_date",
            late_zi="same_day",year_mode="lunar_new_year",leap_policy="same",
            calendar_provider="sxtwl",boundary_provider="sxtwl",
            birthplace_longitude=80,
        )
        self.assertEqual(fixed.calendar_date,date(2020,1,15))
        self.assertEqual(local_date.calendar_date,date(2020,1,14))
        self.assertEqual(fixed.hour_branch,11)
        self.assertEqual(local_date.hour_branch,11)
        self.assertEqual(fixed.calendar_meridian,"fixed_120e")

    def test_period_state_preserves_pre1914_reconstruction_status(self):
        state=period_state_with_axes(
            utc(1910,6,1,12),self.natal,birthplace_zone="Asia/Shanghai",
            clock_basis="local_apparent_solar",
            calendar_meridian="issued_historical",late_zi="same_day",
            year_mode="lunar_new_year",leap_policy="same",
            calendar_provider="sxtwl",boundary_provider="sxtwl",
            instant_time_scale="UT1",birthplace_longitude=116+25/60,
        )
        self.assertEqual(state.calendar_status,"issued_calendar_reproduction")
        self.assertEqual(state.instant_time_scale,"UT1")
        self.assertEqual(state.equation_of_time_minutes,0.0)
        self.assertNotEqual(state.clock_equation_of_time_minutes,0.0)

    def test_issued_historical_transition_returns_both_period_states(self):
        states=period_states_with_axes(
            utc(1913,12,31,16,5),self.natal,birthplace_zone="Asia/Shanghai",
            clock_basis="beijing_utc8",calendar_meridian="issued_historical",
            late_zi="same_day",year_mode="lunar_new_year",leap_policy="same",
            calendar_provider="sxtwl",boundary_provider="sxtwl",
            instant_time_scale="UT1",
        )
        self.assertEqual(len(states),2)
        self.assertEqual({x.calendar_status for x in states},{"transition_ambiguous"})
        self.assertEqual({x.calendar_date for x in states},{date(1913,12,31),date(1914,1,1)})

    def test_exact_interval_axes_detect_late_zi_and_calendar_midnight_separately(self):
        start,end=utc(2020,1,14,16,0),utc(2020,1,15,2,0)
        segments=split_event_interval_with_axes(
            start,end,self.natal,sample_minutes=15,
            birthplace_zone="Africa/Dakar",clock_basis="local_mean_solar",
            calendar_meridian="fixed_120e",late_zi="next_day",
            year_mode="lunar_new_year",leap_policy="same",
            calendar_provider="sxtwl",boundary_provider="sxtwl",
            birthplace_longitude=80,
        )
        self.assertEqual(sum((x.end_utc-x.start_utc for x in segments),timedelta()),end-start)
        starts={x.start_utc for x in segments}
        late_boundary=next(x for x in segments if
            abs((x.start_utc-utc(2020,1,14,17,40)).total_seconds())<0.3)
        midnight_boundary=next(x for x in segments if
            abs((x.start_utc-utc(2020,1,14,18,40)).total_seconds())<0.3)
        at_late=late_boundary
        at_midnight=midnight_boundary
        self.assertEqual(at_late.state.calendar_date,date(2020,1,16))
        self.assertEqual(at_midnight.state.calendar_date,date(2020,1,15))

    def test_exact_interval_axes_splits_at_li_chun_instant(self):
        segments=split_event_interval_with_axes(
            utc(2020,2,4,8,30),utc(2020,2,4,10),self.natal,
            sample_minutes=15,birthplace_zone="Asia/Shanghai",
            clock_basis="beijing_utc8",calendar_meridian="issued_historical",
            late_zi="same_day",year_mode="li_chun",leap_policy="same",
            calendar_provider="sxtwl",boundary_provider="sxtwl",
        )
        self.assertEqual(segments[0].state.year_label,2019)
        self.assertEqual(segments[-1].state.year_label,2020)
        self.assertGreater(segments[1].start_utc,segments[0].start_utc)
        self.assertLess(segments[1].start_utc,utc(2020,2,4,10))

    def test_exact_interval_axes_preserve_birthplace_dst_transition(self):
        start,end=utc(2020,3,8,6,30),utc(2020,3,8,8,30)
        segments=split_event_interval_with_axes(
            start,end,self.natal,sample_minutes=15,
            birthplace_zone="America/New_York",clock_basis="birthplace_civil",
            calendar_meridian="birthplace_civil_date",late_zi="same_day",
            year_mode="lunar_new_year",leap_policy="same",
            calendar_provider="sxtwl",boundary_provider="sxtwl",
        )
        transition=next(x for x in segments if x.start_utc==utc(2020,3,8,7,0))
        before=next(x for x in segments if x.end_utc==utc(2020,3,8,7,0))
        self.assertNotEqual(before.state.hour_branch,transition.state.hour_branch)
        self.assertEqual(sum((x.end_utc-x.start_utc for x in segments),timedelta()),end-start)

    def test_ambiguous_historical_period_state_fails_closed(self):
        with self.assertRaises(ValueError):
            period_state_with_axes(
                utc(1913,12,31,16,5),self.natal,
                birthplace_zone="Asia/Shanghai",clock_basis="beijing_utc8",
                calendar_meridian="issued_historical",late_zi="same_day",
                year_mode="lunar_new_year",leap_policy="same",
                calendar_provider="sxtwl",boundary_provider="sxtwl",
                instant_time_scale="UT1",
            )

    def test_invalid_intervals_and_zones(self):
        with self.assertRaises(ValueError):
            self._split(utc(2020,1,2),utc(2020,1,1))
        with self.assertRaises(ValueError):
            self._split(utc(2020,1,1),utc(2020,1,2),
                        birthplace_zone="not/a-zone",clock_basis="birthplace_wall")
        with self.assertRaises(ValueError):
            civil_date_range_intervals(date(2020,1,2),
                                       date(2020,1,1),"UTC")


if __name__ == "__main__":
    unittest.main()
