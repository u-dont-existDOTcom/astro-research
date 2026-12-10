"""Dual-witness civil birth conversion for Zi Wei Dou Shu.

The input is an absolute, offset-aware instant. Calendar providers receive
explicit wall-clock fields in either fixed UTC+08 reference time or an IANA
birthplace zone. They do not receive a naive UTC datetime.

Late Zi and leap-month rules are explicit independent variants. No true-solar
longitude/equation-of-time correction is silently applied.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone, tzinfo
from functools import lru_cache
from importlib.metadata import version
from typing import Literal, Sequence
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import sxtwl
from lunar_python import Solar

from ziwei_calendar import (
    BEIJING, PINS, YearBoundary, ganzhi, pinned_year_boundaries, year_label,
)
from ziwei_natal_core import NatalCore, natal_core

UTC = timezone.utc
CalendarProvider = Literal["sxtwl", "lunar-python"]
ClockBasis = Literal["beijing_reference", "birthplace_wall"]
LateZi = Literal["same_day", "next_day"]
YearMode = Literal["lunar_new_year", "li_chun"]
LeapPolicy = Literal["same", "next", "split15"]
STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
PROVIDER_IDS = {
    "sxtwl": "sxtwl==2.0.7",
    "lunar-python": "lunar-python==1.4.8",
}


def _utc(value: datetime) -> datetime:
    if not isinstance(value, datetime) or value.utcoffset() is None:
        raise ValueError("birth instant must be offset-aware")
    return value.astimezone(UTC)


def _gz_pair(value: str) -> tuple[int, int]:
    if not isinstance(value, str) or len(value) != 2:
        raise ValueError("expected a two-character Gan-Zhi value")
    try:
        stem, branch = STEMS.index(value[0]), BRANCHES.index(value[1])
    except ValueError as exc:
        raise ValueError("invalid Gan-Zhi characters") from exc
    if stem % 2 != branch % 2:
        raise ValueError("invalid sexagenary pair")
    return stem, branch


def hour_branch(hour: int) -> int:
    if type(hour) is not int or not 0 <= hour <= 23:
        raise ValueError("wall hour must be an integer in 0..23")
    return ((hour + 1) // 2) % 12


def hour_ganzhi(day_stem: int, branch: int) -> tuple[int, int]:
    """Standard hour-stem formula, using the already-selected chart day stem."""
    if type(day_stem) is not int or not 0 <= day_stem < 10:
        raise ValueError("day_stem must be in 0..9")
    if type(branch) is not int or not 0 <= branch < 12:
        raise ValueError("hour branch must be in 0..11")
    return ((day_stem % 5) * 2 + branch) % 10, branch


@dataclass(frozen=True)
class CalendarDateWitness:
    provider: CalendarProvider
    provider_id: str
    solar_date: date
    lunar_year: int
    signed_lunar_month: int
    lunar_day: int
    year_ganzhi_lunar: tuple[int, int]
    year_ganzhi_lichun_at_midnight: tuple[int, int]
    day_ganzhi: tuple[int, int]
    hour_ganzhi_library_default: tuple[int, int] | None


def calendar_date_witness(day: date, provider: CalendarProvider, *,
                          actual_wall: datetime | None = None) -> CalendarDateWitness:
    """Convert one civil date, optionally audit its actual wall-hour pillar."""
    if type(day) is not date:
        raise ValueError("day must be a civil date")
    if provider not in PROVIDER_IDS:
        raise ValueError("unknown calendar provider")
    if version(provider) != PINS[provider]:
        raise ValueError("calendar dependency version drift: " + provider)

    if provider == "sxtwl":
        d = sxtwl.fromSolar(day.year, day.month, day.day)
        signed_month = abs(int(d.getLunarMonth())) * (-1 if d.isLunarLeap() else 1)
        lunar_year = int(d.getLunarYear(True))
        lny_gz = (int(d.getYearGZ(True).tg), int(d.getYearGZ(True).dz))
        lichun_gz = (int(d.getYearGZ(False).tg), int(d.getYearGZ(False).dz))
        day_gz = (int(d.getDayGZ().tg), int(d.getDayGZ().dz))
        default_hour = None
        if actual_wall is not None:
            if actual_wall.date() != day:
                raise ValueError("actual_wall date must equal conversion date")
            h = d.getHourGZ(actual_wall.hour, True)
            default_hour = (int(h.tg), int(h.dz))
        return CalendarDateWitness(
            provider, PROVIDER_IDS[provider], day, lunar_year, signed_month,
            int(d.getLunarDay()), lny_gz, lichun_gz, day_gz, default_hour,
        )

    lunar = Solar.fromYmdHms(day.year, day.month, day.day, 0, 0, 0).getLunar()
    signed_month = int(lunar.getMonth())
    lny_gz = _gz_pair(lunar.getYearInGanZhi())
    lichun_gz = _gz_pair(lunar.getYearInGanZhiByLiChun())
    day_gz = _gz_pair(lunar.getDayInGanZhiExact2())
    default_hour = None
    if actual_wall is not None:
        if actual_wall.date() != day:
            raise ValueError("actual_wall date must equal conversion date")
        timed = Solar.fromYmdHms(
            day.year, day.month, day.day, actual_wall.hour,
            actual_wall.minute, actual_wall.second,
        ).getLunar()
        default_hour = _gz_pair(timed.getTimeInGanZhi())
    return CalendarDateWitness(
        provider, PROVIDER_IDS[provider], day, int(lunar.getYear()),
        signed_month, int(lunar.getDay()), lny_gz, lichun_gz, day_gz,
        default_hour,
    )


@dataclass(frozen=True)
class CalendarAgreement:
    same_lunar_year: bool
    same_signed_month: bool
    same_lunar_day: bool
    same_day_ganzhi: bool
    same_year_ganzhi_lunar: bool
    same_year_ganzhi_lichun_midnight: bool

    @property
    def all_date_fields_match(self) -> bool:
        return (self.same_lunar_year and self.same_signed_month
                and self.same_lunar_day and self.same_day_ganzhi)


def compare_calendar_witnesses(a: CalendarDateWitness,
                               b: CalendarDateWitness) -> CalendarAgreement:
    return CalendarAgreement(
        a.lunar_year == b.lunar_year,
        a.signed_lunar_month == b.signed_lunar_month,
        a.lunar_day == b.lunar_day,
        a.day_ganzhi == b.day_ganzhi,
        a.year_ganzhi_lunar == b.year_ganzhi_lunar,
        a.year_ganzhi_lichun_at_midnight == b.year_ganzhi_lichun_at_midnight,
    )


@lru_cache(maxsize=512)
def _year_boundaries(year: int) -> tuple[YearBoundary, YearBoundary]:
    return pinned_year_boundaries(year)


def boundary_map(years: Sequence[int], provider: CalendarProvider) -> dict[int, YearBoundary]:
    if provider not in PROVIDER_IDS:
        raise ValueError("unknown calendar provider")
    witness_id = PROVIDER_IDS[provider]
    result = {}
    for year in sorted(set(years)):
        if type(year) is not int or not 1901 <= year <= 2100:
            raise ValueError("calendar year outside 1901..2100")
        pair = _year_boundaries(year)
        record = next((x for x in pair if x.witness == witness_id), None)
        if record is None:
            raise ValueError("pinned boundary witness missing")
        result[year] = record
    return result


@dataclass(frozen=True)
class CivilBirthCandidate:
    clock_basis: ClockBasis
    zone_name: str
    clock_wall: datetime
    chart_wall: datetime
    chart_date: date
    late_zi: LateZi
    year_mode: YearMode
    calendar_provider: CalendarProvider
    boundary_provider: CalendarProvider
    leap_policy: LeapPolicy
    lunar_year: int
    signed_lunar_month: int
    lunar_day: int
    year_label: int
    year_stem: int
    year_branch: int
    hour_branch: int
    hour_ganzhi: tuple[int, int]
    calendar_agreement: CalendarAgreement
    lunar_year_matches_selected_year: bool
    natal: NatalCore


@dataclass(frozen=True)
class CivilBirthResult:
    instant_utc: datetime
    birthplace_zone: str
    candidates: tuple[CivilBirthCandidate, ...]
    calendar_witnesses: tuple[CalendarDateWitness, ...]


def _clock_zone(clock_basis: ClockBasis, birthplace_zone: str | None) -> tuple[tzinfo, str]:
    if clock_basis == "beijing_reference":
        return BEIJING, "fixed UTC+08:00"
    if clock_basis != "birthplace_wall":
        raise ValueError("unknown clock basis")
    if not birthplace_zone:
        raise ValueError("birthplace_wall requires an IANA timezone name")
    try:
        return ZoneInfo(birthplace_zone), birthplace_zone
    except ZoneInfoNotFoundError as exc:
        raise ValueError("unknown IANA birthplace timezone") from exc


def civil_birth_candidates(
    instant: datetime,
    *,
    birthplace_zone: str,
    clock_bases: Sequence[ClockBasis] = ("beijing_reference", "birthplace_wall"),
    late_zi_policies: Sequence[LateZi] = ("same_day", "next_day"),
    year_modes: Sequence[YearMode] = ("lunar_new_year", "li_chun"),
    leap_policies: Sequence[LeapPolicy] = ("same", "next", "split15"),
    calendar_providers: Sequence[CalendarProvider] = ("sxtwl", "lunar-python"),
    boundary_providers: Sequence[CalendarProvider] = ("sxtwl", "lunar-python"),
) -> CivilBirthResult:
    """Build every explicitly requested chart arm; never select by event fit.

    The default Cartesian set is 2 clocks × 2 late-Zi × 2 year boundaries ×
    3 leap policies × 2 date witnesses × 2 year-boundary witnesses = 96 charts.
    """
    instant_utc = _utc(instant)
    if not 1901 <= instant_utc.year <= 2100:
        raise ValueError("supported birth instant range is 1901..2100")
    for values, allowed, label in (
        (clock_bases, ("beijing_reference", "birthplace_wall"), "clock_bases"),
        (late_zi_policies, ("same_day", "next_day"), "late_zi_policies"),
        (year_modes, ("lunar_new_year", "li_chun"), "year_modes"),
        (leap_policies, ("same", "next", "split15"), "leap_policies"),
        (calendar_providers, ("sxtwl", "lunar-python"), "calendar_providers"),
        (boundary_providers, ("sxtwl", "lunar-python"), "boundary_providers"),
    ):
        if not values or len(set(values)) != len(values) or any(x not in allowed for x in values):
            raise ValueError("invalid or duplicate " + label)

    witnesses_by_date = {}
    candidates = []
    for basis in clock_bases:
        zone, zone_name = _clock_zone(basis, birthplace_zone)
        wall = instant_utc.astimezone(zone)
        for late_zi in late_zi_policies:
            chart_wall = wall + timedelta(days=1) if late_zi == "next_day" and wall.hour == 23 else wall
            chart_date = chart_wall.date()
            if not 1901 <= chart_date.year <= 2100:
                raise ValueError("late-Zi chart date outside supported calendar years")
            key = chart_date
            if key not in witnesses_by_date:
                witnesses_by_date[key] = tuple(
                    calendar_date_witness(chart_date, provider)
                    for provider in ("sxtwl", "lunar-python")
                )
            sxtwl_witness, lunar_witness = witnesses_by_date[key]
            agreement = compare_calendar_witnesses(sxtwl_witness, lunar_witness)
            for calendar_provider in calendar_providers:
                cw = sxtwl_witness if calendar_provider == "sxtwl" else lunar_witness
                day_stem = cw.day_ganzhi[0]
                hb = hour_branch(wall.hour)
                hg = hour_ganzhi(day_stem, hb)
                if calendar_provider == "sxtwl":
                    actual_day = sxtwl.fromSolar(wall.year, wall.month, wall.day)
                    raw = actual_day.getHourGZ(wall.hour, late_zi == "next_day")
                    expected = (int(raw.tg), int(raw.dz))
                    # At 23:00, this checks the selected same-day/next-day
                    # day-stem convention; at all other hours both agree.
                    if expected != hg:
                        raise ValueError("sxtwl hour pillar disagrees with selected chart day")
                else:
                    actual = Solar.fromYmdHms(
                        wall.year, wall.month, wall.day,
                        wall.hour, wall.minute, wall.second,
                    ).getLunar()
                    default = _gz_pair(actual.getTimeInGanZhi())
                    if wall.hour != 23 or late_zi == "next_day":
                        if default != hg:
                            raise ValueError("lunar-python hour pillar disagrees with selected chart day")
                    # Same-day late Zi deliberately differs from lunar-python's
                    # default next-day time pillar; the same-day stem is explicit.
                years_needed = {
                    chart_wall.year,
                    chart_wall.astimezone(BEIJING).year,
                    instant_utc.astimezone(BEIJING).year,
                }
                for boundary_provider in boundary_providers:
                    boundaries = boundary_map(tuple(years_needed), boundary_provider)
                    for year_mode in year_modes:
                        chart_instant = chart_wall.astimezone(UTC)
                        y = year_label(chart_instant, boundaries, mode=year_mode, civil_zone=zone)
                        ys, yb = ganzhi(y)
                        for leap_policy in leap_policies:
                            core = natal_core(
                                ys, yb, cw.signed_lunar_month, cw.lunar_day, hb,
                                leap_policy=leap_policy,
                            )
                            candidates.append(CivilBirthCandidate(
                                basis, zone_name, wall, chart_wall, chart_date, late_zi,
                                year_mode, calendar_provider, boundary_provider,
                                leap_policy, cw.lunar_year, cw.signed_lunar_month,
                                cw.lunar_day, y, ys, yb, hb, hg, agreement,
                                cw.lunar_year == y, core,
                            ))
    return CivilBirthResult(
        instant_utc, birthplace_zone, tuple(candidates),
        tuple(w for day in sorted(witnesses_by_date)
              for w in witnesses_by_date[day]),
    )
