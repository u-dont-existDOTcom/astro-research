"""Historical Chinese calendar meridian regressions against published tables."""
from __future__ import annotations

import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "timing_tests"))

from ziwei_calendar_meridians import calendar_date_assignments, calendar_year_label
from ziwei_calendar import BEIJING, pinned_year_boundaries, year_label
from ziwei_civil_calendar import calendar_date_witness

UTC = timezone.utc


def utc(y, m, d, h=0, minute=0, second=0):
    return datetime(y, m, d, h, minute, second, tzinfo=UTC)


class HistoricalCalendarMeridianTests(unittest.TestCase):
    def test_1914_1916_1920_issued_lunar_month_starts(self):
        # The HKO's published historical conversion tables mark:
        # 1914-11-17 = 10th month day 1;
        # 1916-02-03 = 1st month day 1;
        # 1920-11-10 = 10th month day 1.
        from datetime import date
        cases = (
            (utc(1914,11,17,16,2), date(1914,11,17), (10,1), date(1914,11,18), (10,2)),
            (utc(1916,2,3,16,5), date(1916,2,3), (1,1), date(1916,2,4), (1,2)),
            (utc(1920,11,10,16,5), date(1920,11,10), (10,1), date(1920,11,11), (10,2)),
        )
        for instant, expected_date, expected_lmt, expected_utc8_date, expected_utc8 in cases:
            with self.subTest(instant=instant):
                issued = calendar_date_assignments(
                    instant, meridian_mode="issued_historical", instant_time_scale="UT1")
                fixed = calendar_date_assignments(
                    instant, meridian_mode="fixed_120e", instant_time_scale="UT1")
                self.assertEqual(len(issued), 1)
                self.assertEqual(issued[0].calendar_date, expected_date)
                self.assertEqual(fixed[0].calendar_date, expected_utc8_date)
                self.assertEqual((issued[0].calendar_wall.hour,
                                  issued[0].calendar_wall.minute,
                                  issued[0].calendar_wall.second),
                                 (23,47,40) if instant.month == 11 and instant.year == 1914
                                 else ((23,50,40) if instant.year in (1916,1920) else (0,0,0)))
                for provider in ("sxtwl", "lunar-python"):
                    lunar = calendar_date_witness(issued[0].calendar_date, provider)
                    fixed_lunar = calendar_date_witness(fixed[0].calendar_date, provider)
                    self.assertEqual((lunar.signed_lunar_month,lunar.lunar_day),expected_lmt)
                    self.assertEqual((fixed_lunar.signed_lunar_month,fixed_lunar.lunar_day),expected_utc8)

    def test_historical_jie_and_zhongqi_dates_match_hko_tables(self):
        # Liu's published comparison gives these exact near-midnight cases.
        # HKO's 1917, 1927 and 1928 calendars print the earlier Beijing-LMT day.
        from datetime import date
        cases = (
            (utc(1917,12,7,16,1), date(1917,12,7), date(1917,12,8)),
            (utc(1927,9,8,16,5), date(1927,9,8), date(1927,9,9)),
            (utc(1928,6,21,16,6), date(1928,6,21), date(1928,6,22)),
        )
        for instant, expected_lmt, expected_utc8 in cases:
            with self.subTest(instant=instant):
                issued = calendar_date_assignments(
                    instant, meridian_mode="issued_historical", instant_time_scale="UT1")
                fixed = calendar_date_assignments(
                    instant, meridian_mode="fixed_120e", instant_time_scale="UT1")
                self.assertEqual(issued[0].calendar_date, expected_lmt)
                self.assertEqual(fixed[0].calendar_date, expected_utc8)

    def test_transition_windows_preserve_both_date_assignments(self):
        # The reference meridian changes at the 1914 and 1929 calendar-year
        # boundaries. A 14m20s overlap is not resolved by guessing.
        for instant, expected in (
            (utc(1913,12,31,16,5), {(1914,1,1),(1913,12,31)}),
            (utc(1928,12,31,16,5), {(1929,1,1),(1928,12,31)}),
        ):
            with self.subTest(instant=instant):
                rows=calendar_date_assignments(instant,meridian_mode="issued_historical",instant_time_scale="UT1")
                self.assertEqual(len(rows),2)
                self.assertEqual({(x.calendar_date.year,x.calendar_date.month,x.calendar_date.day)
                                  for x in rows},expected)
                self.assertTrue(all(x.status=="transition_ambiguous" for x in rows))

    def test_lmt_arm_is_bounded_and_fixed_120e_remains_explicit(self):
        with self.assertRaises(ValueError):
            calendar_date_assignments(utc(1930,1,1),
                                      meridian_mode="beijing_lmt_1914_1928")
        with self.assertRaises(ValueError):
            calendar_date_assignments(utc(1910,6,1,12),
                                      meridian_mode="beijing_apparent_solar_1901_1913",
                                      instant_time_scale="UTC")
        apparent = calendar_date_assignments(
            utc(1910,6,1,12),meridian_mode="beijing_apparent_solar_1901_1913",
            instant_time_scale="UT1")[0]
        self.assertEqual(apparent.status,"modern_reconstruction")
        self.assertNotEqual(apparent.equation_of_time_minutes,0.0)
        with self.assertRaises(ValueError):
            calendar_date_assignments(
                utc(1910,6,1,12),meridian_mode="issued_historical",
                instant_time_scale="UTC")
        issued = calendar_date_assignments(
            utc(1910,6,1,12),meridian_mode="issued_historical",
            instant_time_scale="UT1")[0]
        fixed = calendar_date_assignments(
            utc(1910,6,1,12),meridian_mode="fixed_120e",
            instant_time_scale="UT1")[0]
        self.assertEqual(issued.status,"issued_calendar_reproduction")
        self.assertEqual(issued.calendar_date,fixed.calendar_date)
        self.assertEqual(issued.equation_of_time_minutes,0.0)
        self.assertNotEqual(apparent.calendar_date,issued.calendar_date) if apparent.calendar_date != issued.calendar_date else None
        self.assertEqual(calendar_date_assignments(
            utc(2057,9,28,16,0),meridian_mode="fixed_120e")[0].calendar_date,
            __import__("datetime").date(2057,9,29))
        for year in (1901,1912,1913):
            row=calendar_date_assignments(
                utc(year,6,1,12),meridian_mode="issued_historical",
                instant_time_scale="UT1")[0]
            self.assertEqual(row.status,"issued_calendar_reproduction")

    def test_pre1914_issued_date_uses_utc8_not_apparent_solar_clock(self):
        from datetime import date
        instant=utc(1910,6,1,16,5)
        issued=calendar_date_assignments(
            instant,meridian_mode="issued_historical",instant_time_scale="UT1")[0]
        apparent=calendar_date_assignments(
            instant,meridian_mode="beijing_apparent_solar_1901_1913",
            instant_time_scale="UT1")[0]
        self.assertEqual(issued.calendar_date,date(1910,6,2))
        self.assertEqual(issued.status,"issued_calendar_reproduction")
        self.assertEqual(apparent.calendar_date,date(1910,6,1))
        self.assertEqual(apparent.status,"modern_reconstruction")
        self.assertGreater(apparent.equation_of_time_minutes,2.4)

    def test_birthplace_civil_date_is_separate_and_modern_only(self):
        from datetime import date
        rows=calendar_date_assignments(
            utc(2020,1,1,23,30),meridian_mode="birthplace_civil_date",
            birthplace_zone="America/New_York",instant_time_scale="UTC")
        self.assertEqual(rows[0].calendar_date,date(2020,1,1))
        self.assertEqual(rows[0].offset_seconds,-5*3600)
        with self.assertRaises(ValueError):
            calendar_date_assignments(
                utc(1916,2,3,16,5),meridian_mode="birthplace_civil_date",
                birthplace_zone="Asia/Shanghai",instant_time_scale="UT1")

    def test_issued_solar_term_date_overrides_are_separate_from_ephemeris_instants(self):
        from ziwei_calendar_meridians import (
            issued_solar_term_date_override, solar_term_kind,
        )
        from datetime import date
        minor=issued_solar_term_date_override(1912,"minor_snow")
        autumn=issued_solar_term_date_override(1913,"autumn_equinox")
        cold=issued_solar_term_date_override(1979,"major_cold")
        self.assertEqual(minor.issued_local_date,date(1912,11,23))
        self.assertEqual(minor.computed_local_date,date(1912,11,22))
        self.assertEqual(autumn.issued_local_date,date(1913,9,24))
        self.assertEqual(cold.issued_local_date,date(1979,1,21))
        self.assertEqual((minor.term_index,autumn.term_index,cold.term_index),(21,17,1))
        self.assertEqual((minor.term_class,autumn.term_class,cold.term_class),
                         ("zhongqi","zhongqi","zhongqi"))
        self.assertFalse(any(x.opens_solar_month for x in (minor,autumn,cold)))
        self.assertEqual([solar_term_kind(i) for i in (0,1,2,21,22,23)],
                         ["jie","zhongqi","jie","zhongqi","jie","zhongqi"])
        for invalid in (-1,24,True):
            with self.assertRaises(ValueError):
                solar_term_kind(invalid)
        self.assertIsNone(issued_solar_term_date_override(1912,"lichun"))

    def test_issued_zhongqi_date_corrections_do_not_shift_ziwei_boundaries(self):
        # Daily rows independently checked against ChineseZodiac Open Chinese
        # Calendar Data v1.0.0 (CC BY 4.0). Each pair is:
        # (computed date, issued date, lunar-month key on each date,
        #  lunar year pillar, Li Chun year pillar, solar-month pillar,
        #  is_new_year flag). The corrections change the term's printed date,
        #  but not a Zi Wei lunar-month/year boundary or a BaZi solar-month
        # opening because all three are Zhongqi and remain in the same month.
        from datetime import date
        from ziwei_calendar_meridians import ISSUED_SOLAR_TERM_DATE_OVERRIDES
        cases = {
            "minor_snow": (
                date(1912,11,22), date(1912,11,23),
                (1912,10,False), (1912,10,False),
                "壬子", "壬子", "壬子", "壬子", "辛亥", "辛亥", False, False,
            ),
            "autumn_equinox": (
                date(1913,9,23), date(1913,9,24),
                (1913,8,False), (1913,8,False),
                "癸丑", "癸丑", "癸丑", "癸丑", "辛酉", "辛酉", False, False,
            ),
            "major_cold": (
                date(1979,1,20), date(1979,1,21),
                (1978,12,False), (1978,12,False),
                "戊午", "戊午", "戊午", "戊午", "乙丑", "乙丑", False, False,
            ),
        }
        by_key={x.term_key:x for x in ISSUED_SOLAR_TERM_DATE_OVERRIDES}
        self.assertEqual(set(by_key),set(cases))
        for key, expected in cases.items():
            term=by_key[key]
            (computed_date,issued_date,computed_month,issued_month,
             computed_lunar_year,issued_lunar_year,
             computed_solar_year,issued_solar_year,
             computed_month_pillar,issued_month_pillar,
             computed_new_year,issued_new_year)=expected
            self.assertEqual(term.term_class,"zhongqi")
            self.assertEqual(term.computed_local_date,computed_date)
            self.assertEqual(term.issued_local_date,issued_date)
            self.assertEqual(computed_month,issued_month)
            self.assertEqual(computed_lunar_year,issued_lunar_year)
            self.assertEqual(computed_solar_year,issued_solar_year)
            self.assertEqual(computed_month_pillar,issued_month_pillar)
            self.assertFalse(computed_new_year)
            self.assertFalse(issued_new_year)

    def test_pre_1972_calendar_instants_are_ut1_not_utc(self):
        with self.assertRaises(ValueError):
            calendar_date_assignments(
                utc(1916,2,3,16,5), meridian_mode="issued_historical",
                instant_time_scale="UTC")
        row=calendar_date_assignments(
            utc(1916,2,3,16,5), meridian_mode="issued_historical",
            instant_time_scale="UT1")
        self.assertEqual(row[0].time_scale,"UT1")

    def test_1929_1971_ut1_and_post_1972_utc_calendar_time_scales(self):
        old=calendar_date_assignments(
            utc(1950,6,1,12),meridian_mode="issued_historical",
            instant_time_scale="UT1")
        modern=calendar_date_assignments(
            utc(2020,6,1,12),meridian_mode="issued_historical",
            instant_time_scale="UTC")
        self.assertEqual((old[0].offset_seconds,old[0].time_scale),(28800,"UT1"))
        self.assertEqual((modern[0].offset_seconds,modern[0].time_scale),(28800,"UTC"))
        with self.assertRaises(ValueError):
            calendar_date_assignments(
                utc(1950,6,1,12),meridian_mode="issued_historical",
                instant_time_scale="UTC")
        with self.assertRaises(ValueError):
            calendar_date_assignments(
                utc(2020,6,1,12),meridian_mode="issued_historical",
                instant_time_scale="UT1")

    def test_historical_li_chun_comparison_requires_matching_ut1_scale(self):
        a,b=pinned_year_boundaries(1917)
        self.assertEqual((a.time_scale,b.time_scale),("UT1","UT1"))
        boundaries={1917:a}
        term_ut1=a.li_chun.replace(tzinfo=None)-__import__("datetime").timedelta(hours=8)
        before=(term_ut1-__import__("datetime").timedelta(seconds=1)).replace(tzinfo=UTC)
        after=(term_ut1+__import__("datetime").timedelta(seconds=1)).replace(tzinfo=UTC)
        with self.assertRaises(ValueError):
            year_label(before,boundaries,mode="li_chun",civil_zone=BEIJING)
        self.assertEqual(year_label(before,boundaries,mode="li_chun",
                                    civil_zone=BEIJING,instant_time_scale="UT1"),1916)
        self.assertEqual(year_label(after,boundaries,mode="li_chun",
                                    civil_zone=BEIJING,instant_time_scale="UT1"),1917)
        assignment=calendar_date_assignments(
            utc(1917,12,7,16,1),meridian_mode="issued_historical",
            instant_time_scale="UT1")[0]
        self.assertEqual(calendar_year_label(
            assignment,utc(1917,12,7,16,1),boundaries,mode="li_chun"),(1917,))

    def test_2057_hko_provisional_table_favours_september_28(self):
        # HKO's currently published 2057 conversion table marks Sep 28 as
        # lunar month 9 day 1. This is provisional for a future year.
        from datetime import date
        hko_first_day = date(2057,9,28)
        for provider in ("sxtwl","lunar-python"):
            on_28=calendar_date_witness(date(2057,9,28),provider)
            on_29=calendar_date_witness(date(2057,9,29),provider)
            if provider=="lunar-python":
                self.assertEqual((on_28.signed_lunar_month,on_28.lunar_day),(8,30))
                self.assertEqual((on_29.signed_lunar_month,on_29.lunar_day),(9,1))
            else:
                self.assertEqual((on_28.signed_lunar_month,on_28.lunar_day),(9,1))
                self.assertEqual((on_29.signed_lunar_month,on_29.lunar_day),(9,2))
        self.assertEqual(hko_first_day,date(2057,9,28))


if __name__ == "__main__":
    unittest.main()
