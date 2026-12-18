"""Clock-basis alternatives for invented birth instants and longitudes."""
from __future__ import annotations

import sys
import unittest
from datetime import datetime, timezone, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "timing_tests"))

from ziwei_clock_bases import (
    beijing_local_mean_clock, chart_clock_date, clock_candidate,
    equation_of_time_minutes,
)
import swisseph as swe

UTC = timezone.utc


def utc(y,m,d,h=0,minute=0,second=0):
    return datetime(y,m,d,h,minute,second,tzinfo=UTC)


class ClockBasisTests(unittest.TestCase):
    def test_historical_beijing_lmt_matches_the_calendar_meridian(self):
        instant=utc(1914,11,17,16,2)
        local=clock_candidate(instant,basis="local_mean_solar",
                              longitude=116+25/60,instant_time_scale="UT1")
        explicit=clock_candidate(instant,basis="explicit_fixed_offset",
                                 fixed_offset_minutes=465+40/60,
                                 instant_time_scale="UT1")
        self.assertEqual(local.wall_datetime,datetime(1914,11,17,23,47,40))
        self.assertEqual(local.wall_datetime,explicit.wall_datetime)
        self.assertEqual(local.hour_branch,0)
        self.assertTrue(local.late_zi)

    def test_iana_china_zone_is_not_the_1914_1928_beijing_calendar_meridian(self):
        # IANA Asia/Shanghai is +08:00 here; the official calendar meridian
        # in the 1914–1928 interval was Beijing LMT +07:45:40.
        instant=utc(1916,2,3,16,5)
        with self.assertRaises(ValueError):
            clock_candidate(instant,basis="birthplace_civil",
                            birthplace_zone="Asia/Shanghai")
        mean=beijing_local_mean_clock(instant,instant_time_scale="UT1")
        self.assertEqual(mean.wall_datetime,datetime(1916,2,3,23,50,40))
        self.assertEqual(mean.offset_seconds,7*3600+45*60+40)

    def test_mean_solar_and_apparent_solar_are_separate(self):
        instant=utc(2020,1,1,12)
        mean=clock_candidate(instant,basis="local_mean_solar",longitude=0)
        apparent=clock_candidate(instant,basis="local_apparent_solar",longitude=0)
        eot=equation_of_time_minutes(instant)
        self.assertAlmostEqual(eot,-3.3232,places=3)
        self.assertAlmostEqual(apparent.equation_of_time_minutes,eot,places=8)
        self.assertAlmostEqual(
            (apparent.wall_datetime-mean.wall_datetime).total_seconds()/60,eot,places=6)

    def test_utc_and_ut1_equation_of_time_paths_agree(self):
        instant=utc(2020,1,1,12)
        _,jd_ut=swe.utc_to_jd(2020,1,1,12,0,0,swe.GREG_CAL)
        y,m,d,h=swe.revjul(jd_ut,swe.GREG_CAL)
        hh=int(h); mm=int((h-hh)*60)
        ut1=(datetime(y,m,d,hh,mm,tzinfo=UTC)+
             __import__("datetime").timedelta(seconds=(h-hh-mm/60)*3600))
        eot_utc=equation_of_time_minutes(instant,instant_time_scale="UTC")
        eot_ut1=equation_of_time_minutes(ut1,instant_time_scale="UT1")
        self.assertAlmostEqual(eot_utc,eot_ut1,places=5)
        apparent_utc=clock_candidate(instant,basis="local_apparent_solar",
                                     longitude=116.4166666667)
        apparent_ut1=clock_candidate(ut1,basis="local_apparent_solar",
                                     longitude=116.4166666667,
                                     instant_time_scale="UT1")
        self.assertLessEqual(abs((apparent_utc.wall_datetime-
                                  apparent_ut1.wall_datetime).total_seconds()),1)

    def test_historical_ut1_cannot_be_silently_passed_to_iana_civil_zone(self):
        with self.assertRaises(ValueError):
            clock_candidate(utc(1916,2,3,16,5),basis="birthplace_civil",
                            birthplace_zone="Asia/Shanghai",
                            instant_time_scale="UT1")

    def test_mean_solar_longitude_matches_standard_offset_correction(self):
        # 100E: 23:30 at UTC+8 equals 22:10 local mean solar time.
        instant=utc(2020,1,15,15,30)
        standard=clock_candidate(instant,basis="explicit_fixed_offset",
                                 fixed_offset_minutes=480)
        mean=clock_candidate(instant,basis="local_mean_solar",longitude=100)
        self.assertEqual(standard.wall_datetime,datetime(2020,1,15,23,30))
        self.assertLessEqual(abs((mean.wall_datetime-datetime(2020,1,15,22,10)).total_seconds()),0.3)
        self.assertEqual(mean.hour_branch,11)

    def test_true_solar_time_can_change_late_zi_and_day_rollover(self):
        # 135E: 22:30 at UTC+8 becomes 23:30 local mean solar, Zi hour.
        instant=utc(2020,1,15,14,30)
        mean=clock_candidate(instant,basis="local_mean_solar",longitude=135)
        same=chart_clock_date(mean,late_zi_policy="same_day")
        nxt=chart_clock_date(mean,late_zi_policy="next_day")
        self.assertLessEqual(abs((mean.wall_datetime-datetime(2020,1,15,23,30)).total_seconds()),0.3)
        self.assertLessEqual(abs((same.chart_datetime-date_time(2020,1,15,23,30)).total_seconds()),0.3)
        self.assertLessEqual(abs((nxt.chart_datetime-date_time(2020,1,16,23,30)).total_seconds()),0.3)
        # 100E: 23:30 clock time is only 22:10 mean solar; no late-Zi rollover.
        instant2=utc(2020,1,15,15,30)
        mean2=clock_candidate(instant2,basis="local_mean_solar",longitude=100)
        self.assertEqual(chart_clock_date(mean2,late_zi_policy="next_day").day_offset,0)

    def test_local_solar_time_can_cross_midnight_without_late_zi(self):
        # 80E: 00:30 UTC+8 corresponds to 21:50 local mean solar on prior day.
        instant=utc(2020,1,14,16,30)
        mean=clock_candidate(instant,basis="local_mean_solar",longitude=80)
        self.assertLessEqual(abs((mean.wall_datetime-datetime(2020,1,14,21,50)).total_seconds()),0.3)
        self.assertEqual(mean.hour_branch,11)
        self.assertEqual(chart_clock_date(mean,late_zi_policy="next_day").day_offset,0)

    def test_birthplace_civil_and_standard_clock_differ_during_dst(self):
        instant=utc(2020,3,8,7,30)
        civil=clock_candidate(instant,basis="birthplace_civil",
                              birthplace_zone="America/New_York")
        standard=clock_candidate(instant,basis="birthplace_standard",
                                 birthplace_zone="America/New_York")
        self.assertEqual(civil.wall_datetime,datetime(2020,3,8,3,30))
        self.assertEqual(standard.wall_datetime,datetime(2020,3,8,2,30))
        self.assertEqual(civil.offset_seconds-standard.offset_seconds,3600)

    def test_beijing_utc8_and_birthplace_clock_are_not_synonyms(self):
        instant=utc(2020,3,8,7,30)
        beijing=clock_candidate(instant,basis="beijing_utc8")
        local=clock_candidate(instant,basis="birthplace_civil",
                              birthplace_zone="America/New_York")
        self.assertEqual(beijing.wall_datetime,datetime(2020,3,8,15,30))
        self.assertEqual(local.wall_datetime,datetime(2020,3,8,3,30))

    def test_pre_1972_equation_of_time_rejects_utc_label(self):
        with self.assertRaises(ValueError):
            equation_of_time_minutes(utc(1916,2,3,12),instant_time_scale="UTC")
        # The same wall fields are accepted when explicitly labelled UT1.
        self.assertTrue(abs(equation_of_time_minutes(
            utc(1916,2,3,12),instant_time_scale="UT1")) < 20)

    def test_pre_1972_solar_clock_requires_ut1(self):
        with self.assertRaises(ValueError):
            clock_candidate(utc(1916,2,3,16,5),basis="local_mean_solar",
                            longitude=116.4166667,instant_time_scale="UTC")
        with self.assertRaises(ValueError):
            clock_candidate(utc(1916,2,3,16,5),basis="birthplace_civil",
                            birthplace_zone="Asia/Shanghai")

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            clock_candidate(datetime(2020,1,1),basis="beijing_utc8")
        with self.assertRaises(ValueError):
            clock_candidate(utc(2020,1,1),basis="local_mean_solar")
        with self.assertRaises(ValueError):
            clock_candidate(utc(2020,1,1),basis="birthplace_civil")
        with self.assertRaises(ValueError):
            clock_candidate(utc(2020,1,1),basis="explicit_fixed_offset")
        with self.assertRaises(ValueError):
            clock_candidate(utc(2020,1,1),basis="local_apparent_solar",longitude=181)
        with self.assertRaises(ValueError):
            chart_clock_date(
                clock_candidate(utc(2020,1,1),basis="beijing_utc8"),
                late_zi_policy="maybe")


def date_time(y,m,d,h,minute):
    return datetime(y,m,d,h,minute)


if __name__ == "__main__":
    unittest.main()
