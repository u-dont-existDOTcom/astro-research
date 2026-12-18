"""Synthetic and public-calendar regressions for dual-witness birth conversion."""
from __future__ import annotations

import sys
import unittest
from datetime import datetime, timezone
from itertools import product
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "timing_tests"))

import sxtwl
from lunar_python import Solar
from ziwei_civil_calendar import (
    BEIJING, boundary_map, calendar_date_witness, civil_birth_candidates,
    hour_branch, hour_ganzhi, compare_calendar_witnesses,
)
from ziwei_calendar import ganzhi


def utc(y, m, d, h=0, minute=0, second=0):
    return datetime(y, m, d, h, minute, second, tzinfo=timezone.utc)


class DualCalendarWitnessTests(unittest.TestCase):
    def test_dual_providers_match_representative_dates(self):
        # LNY, leap-month, ordinary, and DST-transition civil dates.
        for day in ((2020,1,24),(2020,1,25),(2020,5,23),(2020,6,20),
                    (2023,3,22),(2023,4,19),(2000,2,29),(1945,9,2)):
            from datetime import date
            d = date(*day)
            a = calendar_date_witness(d, "sxtwl")
            b = calendar_date_witness(d, "lunar-python")
            self.assertEqual((a.lunar_year,a.signed_lunar_month,a.lunar_day,a.day_ganzhi),
                             (b.lunar_year,b.signed_lunar_month,b.lunar_day,b.day_ganzhi),
                             d)
            self.assertEqual(a.year_ganzhi_lunar,b.year_ganzhi_lunar)
            self.assertEqual(a.year_ganzhi_lichun_at_midnight,b.year_ganzhi_lichun_at_midnight)

    def test_full_hour_stem_branch_formula_for_all_day_stems(self):
        # Find one day for each day stem, then check every civil hour.
        found = {}
        for offset in range(60):
            from datetime import date, timedelta
            d = date(2020,1,1)+timedelta(days=offset)
            day = sxtwl.fromSolar(d.year,d.month,d.day)
            found.setdefault(int(day.getDayGZ().tg),(d,int(day.getDayGZ().tg)))
        self.assertEqual(len(found),10)
        for d,stem in found.values():
            day = sxtwl.fromSolar(d.year,d.month,d.day)
            lunar = Solar.fromYmdHms(d.year,d.month,d.day,0,0,0).getLunar()
            self.assertEqual((stem,day.getDayGZ().dz),
                             (int(lunar.getDayInGanZhiExact2()[0] and
                                  "甲乙丙丁戊己庚辛壬癸".index(lunar.getDayInGanZhiExact2()[0])),
                              "子丑寅卯辰巳午未申酉戌亥".index(lunar.getDayInGanZhiExact2()[1])))
            for h in range(24):
                branch = hour_branch(h)
                same = day.getHourGZ(h,False)
                nxt = day.getHourGZ(h,True)
                self.assertEqual((int(same.tg),int(same.dz)),hour_ganzhi(stem,branch))
                self.assertEqual((int(nxt.tg),int(nxt.dz)),
                                 hour_ganzhi((stem+(1 if h==23 else 0))%10,branch))
                timed = Solar.fromYmdHms(d.year,d.month,d.day,h,0,0).getLunar()
                self.assertEqual((int("甲乙丙丁戊己庚辛壬癸".index(timed.getTimeInGanZhi()[0])),
                                  "子丑寅卯辰巳午未申酉戌亥".index(timed.getTimeInGanZhi()[1])),
                                 (int(nxt.tg),int(nxt.dz)))

    def test_late_zi_changes_full_lunar_date_coherently(self):
        instant = utc(2020,1,24,15,30) # 23:30 UTC+8, eve of Lunar New Year
        result = civil_birth_candidates(
            instant,birthplace_zone="Asia/Shanghai",
            clock_bases=("beijing_reference",),year_modes=("lunar_new_year",),
            leap_policies=("same",),calendar_providers=("sxtwl","lunar-python"),
            boundary_providers=("sxtwl",))
        by = {(x.late_zi,x.calendar_provider):x for x in result.candidates}
        for provider in ("sxtwl","lunar-python"):
            same,nxt=by["same_day",provider],by["next_day",provider]
            self.assertEqual((same.lunar_year,same.signed_lunar_month,same.lunar_day),(2019,12,30))
            self.assertEqual((nxt.lunar_year,nxt.signed_lunar_month,nxt.lunar_day),(2020,1,1))
            self.assertEqual(same.hour_branch,0)
            self.assertEqual(nxt.hour_branch,0)
            self.assertEqual(same.year_label,2019)
            self.assertEqual(nxt.year_label,2020)
            self.assertNotEqual(same.natal.life_branch,nxt.natal.life_branch)

    def test_2057_near_midnight_new_moon_conflict_is_not_collapsed(self):
        from datetime import date
        rows = {}
        for day in (date(2057,9,28), date(2057,9,29),
                    date(2057,10,27), date(2057,10,28)):
            a=calendar_date_witness(day,"sxtwl")
            b=calendar_date_witness(day,"lunar-python")
            rows[day]=(a,b,compare_calendar_witnesses(a,b))
        a,b,agreement=rows[date(2057,9,28)]
        self.assertEqual((a.signed_lunar_month,a.lunar_day),(9,1))
        self.assertEqual((b.signed_lunar_month,b.lunar_day),(8,30))
        self.assertFalse(agreement.all_date_fields_match)
        self.assertFalse(rows[date(2057,9,29)][2].all_date_fields_match)
        self.assertFalse(rows[date(2057,10,27)][2].all_date_fields_match)
        self.assertTrue(rows[date(2057,10,28)][2].all_date_fields_match)

    def test_same_day_late_zi_hour_pillar_is_not_library_default(self):
        instant=utc(2020,1,24,15,30)
        result=civil_birth_candidates(
            instant,birthplace_zone="Asia/Shanghai",
            clock_bases=("beijing_reference",),late_zi_policies=("same_day","next_day"),
            year_modes=("lunar_new_year",),leap_policies=("same",),
            calendar_providers=("lunar-python",),boundary_providers=("lunar-python",))
        same,nxt=result.candidates
        self.assertNotEqual(same.hour_ganzhi,nxt.hour_ganzhi)
        self.assertEqual(nxt.hour_ganzhi,(6,0))
        self.assertEqual(same.hour_ganzhi,(4,0))

    def test_year_boundary_modes_lunar_new_year_vs_lichun(self):
        instant=utc(2020,1,25,1,0) # after LNY in Beijing, before Li Chun
        r=civil_birth_candidates(
            instant,birthplace_zone="Asia/Shanghai",
            clock_bases=("beijing_reference",),late_zi_policies=("same_day",),
            year_modes=("lunar_new_year","li_chun"),leap_policies=("same",),
            calendar_providers=("sxtwl",),boundary_providers=("sxtwl",))
        by={x.year_mode:x for x in r.candidates}
        self.assertEqual((by["lunar_new_year"].year_stem,by["lunar_new_year"].year_branch),ganzhi(2020))
        self.assertEqual((by["li_chun"].year_stem,by["li_chun"].year_branch),ganzhi(2019))
        self.assertNotEqual(by["lunar_new_year"].natal.bureau,by["li_chun"].natal.bureau)

    def test_exact_li_chun_time_not_midnight_of_term_date(self):
        before=utc(2020,2,4,9,2) # 17:02 Beijing, before the source term instant
        after=utc(2020,2,4,9,5)
        def candidate(t):
            r=civil_birth_candidates(t,birthplace_zone="Asia/Shanghai",
                clock_bases=("beijing_reference",),late_zi_policies=("same_day",),
                year_modes=("li_chun",),leap_policies=("same",),
                calendar_providers=("sxtwl",),boundary_providers=("sxtwl",))
            return r.candidates[0]
        self.assertEqual(candidate(before).year_label,2019)
        self.assertEqual(candidate(after).year_label,2020)

    def test_clock_basis_and_historical_dst_are_distinct(self):
        instant=utc(2020,3,8,7,30)
        r=civil_birth_candidates(instant,birthplace_zone="America/New_York",
            clock_bases=("beijing_reference","birthplace_wall",),
            late_zi_policies=("same_day",),year_modes=("lunar_new_year",),
            leap_policies=("same",),calendar_providers=("sxtwl",),
            boundary_providers=("sxtwl",))
        beijing,local=r.candidates
        self.assertEqual((beijing.clock_wall.hour,local.clock_wall.hour),(15,3))
        self.assertNotEqual(beijing.hour_branch,local.hour_branch)
        fall1=utc(2020,11,1,5,30).astimezone(ZoneInfo("America/New_York"))
        fall2=utc(2020,11,1,6,30).astimezone(ZoneInfo("America/New_York"))
        self.assertEqual((fall1.hour,fall2.hour),(1,1))
        self.assertEqual((fall1.fold,fall2.fold),(0,1))

    def test_leap_month_and_all_three_policies(self):
        instant=utc(2020,5,23,4,0) # leap 4 month, day 1 in Beijing
        r=civil_birth_candidates(instant,birthplace_zone="Asia/Shanghai",
            clock_bases=("beijing_reference",),late_zi_policies=("same_day",),
            year_modes=("lunar_new_year",),leap_policies=("same","next","split15"),
            calendar_providers=("sxtwl","lunar-python"),boundary_providers=("sxtwl",))
        by={(x.calendar_provider,x.leap_policy):x for x in r.candidates}
        for provider in ("sxtwl","lunar-python"):
            same,nxt,split= (by[provider,p] for p in ("same","next","split15"))
            self.assertEqual(same.signed_lunar_month,-4)
            self.assertEqual(same.lunar_day,1)
            self.assertEqual((same.natal.placement_month,nxt.natal.placement_month,
                              split.natal.placement_month),(4,5,4))
        # Day 16 switches the split arm to the following month.
        from datetime import timedelta
        later=civil_birth_candidates(instant+timedelta(days=15),birthplace_zone="Asia/Shanghai",
            clock_bases=("beijing_reference",),late_zi_policies=("same_day",),
            year_modes=("lunar_new_year",),leap_policies=("same","next","split15"),
            calendar_providers=("sxtwl",),boundary_providers=("sxtwl",))
        b={x.leap_policy:x for x in later.candidates}
        self.assertEqual((b["same"].natal.placement_month,b["next"].natal.placement_month,
                          b["split15"].natal.placement_month),(4,5,5))

    def test_default_cartesian_variants_and_explicit_provenance(self):
        r=civil_birth_candidates(utc(1990,6,15,1,30),birthplace_zone="America/New_York")
        self.assertEqual(len(r.candidates),96)
        self.assertEqual(len({(x.clock_basis,x.late_zi,x.year_mode,x.calendar_provider,
                               x.boundary_provider,x.leap_policy) for x in r.candidates}),96)
        self.assertEqual({x.provider for x in r.calendar_witnesses},
                         {"sxtwl","lunar-python"})
        self.assertTrue(all(x.natal.year_stem==x.year_stem for x in r.candidates))
        self.assertTrue(all(x.natal.year_branch==x.year_branch for x in r.candidates))

    def test_hour_clock_and_lunar_calendar_date_are_independent_axes(self):
        # The same instant is Jan 15 at UTC+8, but Jan 14 in Dakar and
        # Jan 14 at 80E local mean solar time (21:50). Keep these axes apart.
        instant=utc(2020,1,14,16,30)
        r=civil_birth_candidates(
            instant,birthplace_zone="Africa/Dakar",
            clock_bases=("beijing_utc8","local_mean_solar"),
            calendar_meridians=("fixed_120e","birthplace_civil_date"),
            late_zi_policies=("same_day",),year_modes=("lunar_new_year",),
            leap_policies=("same",),calendar_providers=("lunar-python",),
            boundary_providers=("lunar-python",),birthplace_longitude=80,
        )
        by={(x.clock_basis,x.calendar_meridian):x for x in r.candidates}
        beijing_clock=by["beijing_utc8","fixed_120e"]
        mean_clock=by["local_mean_solar","fixed_120e"]
        dakar_date=by["local_mean_solar","birthplace_civil_date"]
        self.assertEqual(beijing_clock.calendar_date,datetime(2020,1,15).date())
        self.assertEqual(mean_clock.calendar_date,datetime(2020,1,15).date())
        self.assertEqual(dakar_date.calendar_date,datetime(2020,1,14).date())
        self.assertEqual(beijing_clock.hour_branch,0)
        self.assertEqual(mean_clock.hour_branch,11)
        self.assertEqual(mean_clock.clock_wall.date(),datetime(2020,1,14).date())

    def test_historical_birth_candidates_keep_apparent_clock_and_calendar_reconstruction(self):
        instant=utc(1910,6,1,12)
        r=civil_birth_candidates(
            instant,birthplace_zone="Asia/Shanghai",
            clock_bases=("local_apparent_solar",),
            calendar_meridians=("issued_historical",),
            late_zi_policies=("same_day",),year_modes=("lunar_new_year",),
            leap_policies=("same",),calendar_providers=("sxtwl",),
            boundary_providers=("sxtwl",),birthplace_longitude=116+25/60,
            instant_time_scale="UT1",
        )
        self.assertEqual(len(r.candidates),1)
        candidate=r.candidates[0]
        self.assertEqual(candidate.calendar_status,"issued_calendar_reproduction")
        self.assertEqual(candidate.clock_time_scale,"UT1")
        self.assertEqual(candidate.calendar_time_scale,"UT1")
        self.assertNotEqual(candidate.equation_of_time_minutes,0.0)
        self.assertEqual(candidate.calendar_equation_of_time_minutes,0.0)
        self.assertEqual(candidate.calendar_meridian,"issued_historical")

    def test_pre1914_issued_calendar_and_apparent_solar_reconstruction_are_separate(self):
        from datetime import date
        instant=utc(1910,6,1,16,5)
        r=civil_birth_candidates(
            instant,birthplace_zone="Asia/Shanghai",
            clock_bases=("beijing_utc8",),
            calendar_meridians=("issued_historical","beijing_apparent_solar_1901_1913"),
            late_zi_policies=("same_day",),year_modes=("lunar_new_year",),
            leap_policies=("same",),calendar_providers=("sxtwl",),
            boundary_providers=("sxtwl",),instant_time_scale="UT1",
        )
        by={x.calendar_meridian:x for x in r.candidates}
        self.assertEqual(by["issued_historical"].calendar_date,date(1910,6,2))
        self.assertEqual(by["beijing_apparent_solar_1901_1913"].calendar_date,date(1910,6,1))
        self.assertEqual(by["issued_historical"].calendar_status,"issued_calendar_reproduction")
        self.assertEqual(by["beijing_apparent_solar_1901_1913"].calendar_status,"modern_reconstruction")

    def test_historical_lmt_and_fixed_120e_are_distinct_calendar_arms(self):
        instant=utc(1916,2,3,16,5)
        r=civil_birth_candidates(
            instant,birthplace_zone="Asia/Shanghai",
            clock_bases=("beijing_utc8",),
            calendar_meridians=("issued_historical","fixed_120e"),
            late_zi_policies=("same_day",),year_modes=("lunar_new_year",),
            leap_policies=("same",),calendar_providers=("sxtwl",),
            boundary_providers=("sxtwl",),instant_time_scale="UT1",
        )
        by={x.calendar_meridian:x for x in r.candidates}
        self.assertEqual(by["issued_historical"].calendar_date,datetime(1916,2,3).date())
        self.assertEqual(by["fixed_120e"].calendar_date,datetime(1916,2,4).date())
        self.assertEqual(by["issued_historical"].hour_branch,by["fixed_120e"].hour_branch)

    def test_utc_candidate_builder_refuses_historical_ut1_li_chun_boundary(self):
        with self.assertRaises(ValueError):
            civil_birth_candidates(
                utc(1917,12,7,16,1),birthplace_zone="Asia/Shanghai",
                clock_bases=("beijing_reference",),late_zi_policies=("same_day",),
                year_modes=("li_chun",),leap_policies=("same",),
                calendar_providers=("sxtwl",),boundary_providers=("sxtwl",))

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            civil_birth_candidates(datetime(2020,1,1),birthplace_zone="Asia/Shanghai")
        with self.assertRaises(ValueError):
            civil_birth_candidates(utc(2020,1,1),birthplace_zone="not/a-zone")
        with self.assertRaises(ValueError):
            civil_birth_candidates(utc(2020,1,1),birthplace_zone="Asia/Shanghai",
                                   late_zi_policies=("next_day","next_day"))
        with self.assertRaises(ValueError):
            civil_birth_candidates(utc(2020,1,1),birthplace_zone="Asia/Shanghai",
                                   clock_bases=("unknown",))


if __name__ == "__main__":
    unittest.main()
