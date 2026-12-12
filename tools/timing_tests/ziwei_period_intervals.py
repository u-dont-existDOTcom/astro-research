"""Exact half-open event-window partitioning for Zi Wei period coordinates.

The input event window is [start_utc, end_utc). It is never reduced to a
midpoint or start date. Segments split at civil-day/hour, late-Zi, Lunar New
Year, exact Li Chun and IANA offset transitions. Each calendar/source variant
is run separately; no source disagreement is averaged.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone, tzinfo
from functools import lru_cache
from itertools import product
from itertools import product
from typing import Literal
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from ziwei_calendar import BEIJING, ganzhi, year_label
from ziwei_civil_calendar import (
    CalendarProvider, ClockBasis, LateZi, YearMode, LeapPolicy,
    _utc, boundary_map, calendar_date_witness, hour_branch,
)
from ziwei_natal_core import NatalCore, effective_month, palace_stem
from ziwei_transit_stars import PeriodOverlay, monthly_transformation_stem, period_overlay, subperiod_geometry
from ziwei_classical_cycles import ZiWeiCycleInput, calculate_cycles

UTC = timezone.utc
ExposureLevel = Literal["decade", "annual", "month", "day", "hour"]


@dataclass(frozen=True)
class PeriodState:
    calendar_provider: CalendarProvider
    boundary_provider: CalendarProvider
    clock_basis: ClockBasis
    zone_name: str
    year_mode: YearMode
    late_zi: LateZi
    leap_policy: LeapPolicy
    year_label: int
    year_stem: int
    year_branch: int
    lunar_year: int
    signed_lunar_month: int
    lunar_day: int
    effective_month: int
    day_ganzhi: tuple[int, int]
    hour_ganzhi: tuple[int, int]
    hour_branch: int
    virtual_age: int | None
    decade_index: int | None
    decade_life_branch: int | None
    decade_stem: int | None
    annual_life_branch: int
    dou_jun_branch: int
    month_life_branch: int
    day_life_branch: int
    hour_life_branch: int
    month_ganzhi_five_tigers: tuple[int, int]
    month_ganzhi_palace: tuple[int, int]
    calendar_meridian: str = "legacy"
    calendar_status: str = "determinate"
    instant_time_scale: str = "UTC"
    calendar_date: date | None = None
    equation_of_time_minutes: float = 0.0
    clock_equation_of_time_minutes: float = 0.0


@dataclass(frozen=True)
class PeriodSegment:
    start_utc: datetime
    end_utc: datetime
    state: PeriodState

    @property
    def duration_seconds(self) -> float:
        return (self.end_utc - self.start_utc).total_seconds()


@lru_cache(maxsize=32768)
def _cached_date_witness(day: date, provider: CalendarProvider):
    return calendar_date_witness(day, provider)


def _zone(clock_basis: ClockBasis, birthplace_zone: str | None) -> tuple[tzinfo, str]:
    if clock_basis == "beijing_reference":
        return BEIJING, "fixed UTC+08:00"
    if clock_basis != "birthplace_wall" or not birthplace_zone:
        raise ValueError("birthplace_wall requires an IANA timezone")
    try:
        return ZoneInfo(birthplace_zone), birthplace_zone
    except ZoneInfoNotFoundError as exc:
        raise ValueError("unknown IANA timezone") from exc


def period_state(
    instant: datetime,
    natal: NatalCore,
    *,
    birthplace_zone: str | None,
    clock_basis: ClockBasis,
    late_zi: LateZi,
    year_mode: YearMode,
    leap_policy: LeapPolicy,
    calendar_provider: CalendarProvider,
    boundary_provider: CalendarProvider,
    birth_year_label: int | None = None,
    gender: Literal["male", "female"] | None = None,
    decade_start_variant: str = "classical_adjacent_palace",
    decade_progression: str = "branch_order",
) -> PeriodState:
    utc = _utc(instant)
    zone, zone_name = _zone(clock_basis, birthplace_zone)
    wall = utc.astimezone(zone)
    chart_wall = wall + timedelta(days=1) if late_zi == "next_day" and wall.hour == 23 else wall
    if late_zi not in ("same_day", "next_day"):
        raise ValueError("unknown late-Zi convention")
    if year_mode not in ("lunar_new_year", "li_chun"):
        raise ValueError("unknown year boundary")
    if leap_policy not in ("same", "next", "split15"):
        raise ValueError("unknown leap-month policy")
    chart_date = chart_wall.date()
    if not 1901 <= chart_date.year <= 2100:
        raise ValueError("supported calendar years are 1901..2100")
    witness = _cached_date_witness(chart_date, calendar_provider)
    years = {chart_wall.year, chart_wall.astimezone(BEIJING).year}
    boundaries = boundary_map(tuple(years), boundary_provider)
    label = year_label(chart_wall.astimezone(UTC), boundaries,
                       mode=year_mode, civil_zone=zone)
    stem, branch = ganzhi(label)
    hb = hour_branch(wall.hour)
    effective = effective_month(witness.signed_lunar_month,
                                 witness.lunar_day, leap_policy)
    geometry = subperiod_geometry(
        branch, natal, effective_target_month=effective,
        lunar_day=witness.lunar_day, hour_branch=hb,
    )
    month_branch = (2 + effective - 1) % 12
    month_stem_ft = monthly_transformation_stem(
        stem, natal, effective_target_month=effective,
        month_life_branch=geometry.month_life_branch, mode="five_tigers",
    )
    month_stem_palace = monthly_transformation_stem(
        stem, natal, effective_target_month=effective,
        month_life_branch=geometry.month_life_branch, mode="natal_palace_stem",
    )
    virtual_age = decade_index = decade_life = decade_stem = None
    if birth_year_label is not None:
        if type(birth_year_label) is not int or label < birth_year_label:
            raise ValueError("birth_year_label must not be later than the event year")
        if gender not in ("male", "female"):
            raise ValueError("gender is required when calculating the major decade")
        virtual_age = label - birth_year_label + 1
        cycles = calculate_cycles(ZiWeiCycleInput(
            natal_palace_branches=natal.palace_branches,
            gender=gender,
            birth_year_polarity="yang" if natal.year_stem % 2 == 0 else "yin",
            five_element_bureau=natal.bureau,
            birth_year_branch=natal.year_branch,
            current_nominal_age=virtual_age,
            current_year_branch=branch,
            decade_start_variant=decade_start_variant,
            decade_progression=decade_progression,
        ))
        decade_index = cycles.decade_index
        decade_life = cycles.decade_palace_branch
        decade_stem = None if decade_life is None else palace_stem(natal.year_stem, decade_life)
    return PeriodState(
        calendar_provider, boundary_provider, clock_basis, zone_name,
        year_mode, late_zi, leap_policy, label, stem, branch,
        witness.lunar_year, witness.signed_lunar_month, witness.lunar_day,
        effective, witness.day_ganzhi, (
            ((witness.day_ganzhi[0] % 5) * 2 + hb) % 10, hb
        ), hb, virtual_age, decade_index, decade_life, decade_stem,
        branch, geometry.dou_jun, geometry.month_life_branch,
        geometry.day_life_branch, geometry.hour_life_branch,
        (month_stem_ft, month_branch),
        (month_stem_palace, geometry.month_life_branch),
    )


def _wall_utc_candidates(wall: datetime, zone: tzinfo) -> tuple[datetime, ...]:
    """All UTC instants represented by one naive local wall boundary."""
    if wall.tzinfo is not None:
        raise ValueError("wall boundary must be naive")
    found = set()
    for fold in (0, 1):
        aware = wall.replace(tzinfo=zone, fold=fold)
        utc = aware.astimezone(UTC)
        back = utc.astimezone(zone)
        if back.replace(tzinfo=None) == wall:
            found.add(utc)
    return tuple(sorted(found))


def _offset_transitions(start: datetime, end: datetime,
                        zone: tzinfo) -> tuple[datetime, ...]:
    """Find exact UTC offset transitions; needed for non-hour DST changes."""
    if not isinstance(zone, ZoneInfo):
        return ()
    found = []
    cursor = start.replace(microsecond=0)
    previous = cursor.astimezone(zone).utcoffset()
    while cursor < end:
        nxt = min(cursor + timedelta(hours=1), end)
        current = nxt.astimezone(zone).utcoffset()
        if current != previous:
            lo = int(cursor.timestamp() * 1_000_000)
            hi = int(nxt.timestamp() * 1_000_000)
            old = previous
            while hi - lo > 1:
                mid = (lo + hi) // 2
                probe = datetime.fromtimestamp(mid / 1_000_000, UTC)
                if probe.astimezone(zone).utcoffset() == old:
                    lo = mid
                else:
                    hi = mid
            found.append(datetime.fromtimestamp(hi / 1_000_000, UTC))
            previous = current
        else:
            previous = current
        cursor = nxt
    return tuple(found)


def _interval_boundaries(start: datetime, end: datetime, *,
                         zone: tzinfo, year_mode: YearMode,
                         boundary_provider: CalendarProvider) -> tuple[datetime, ...]:
    points = {start, end}
    first = start.astimezone(zone).date() - timedelta(days=1)
    last = end.astimezone(zone).date() + timedelta(days=1)
    day = first
    while day <= last:
        for hour in range(24):
            wall = datetime.combine(day, time(hour, 0))
            for point in _wall_utc_candidates(wall, zone):
                if start < point < end:
                    points.add(point)
        day += timedelta(days=1)
    points.update(_offset_transitions(start, end, zone))
    if year_mode == "li_chun":
        first_year = start.astimezone(BEIJING).year - 1
        last_year = end.astimezone(BEIJING).year + 1
        for year in range(first_year, last_year + 1):
            if not 1901 <= year <= 2100:
                continue
            record = boundary_map((year,), boundary_provider)[year]
            point = record.li_chun.astimezone(UTC)
            if start < point < end:
                points.add(point)
    elif year_mode != "lunar_new_year":
        raise ValueError("unknown year boundary")
    return tuple(sorted(points))


def split_event_interval(
    start: datetime,
    end: datetime,
    natal: NatalCore,
    *,
    birthplace_zone: str | None,
    clock_basis: ClockBasis,
    late_zi: LateZi,
    year_mode: YearMode,
    leap_policy: LeapPolicy,
    calendar_provider: CalendarProvider,
    boundary_provider: CalendarProvider,
    birth_year_label: int | None = None,
    gender: Literal["male", "female"] | None = None,
    decade_start_variant: str = "classical_adjacent_palace",
    decade_progression: str = "branch_order",
) -> tuple[PeriodSegment, ...]:
    """Partition one uncertain event interval into constant Zi Wei coordinates.

    Half-open [start,end); endpoints are exact UTC instants. Run this separately
    for each clock, calendar, boundary, late-Zi and leap-month source arm.
    """
    start_utc, end_utc = _utc(start), _utc(end)
    if end_utc <= start_utc:
        raise ValueError("event interval must have positive duration")
    zone, _ = _zone(clock_basis, birthplace_zone)
    boundaries = _interval_boundaries(
        start_utc, end_utc, zone=zone, year_mode=year_mode,
        boundary_provider=boundary_provider,
    )
    segments = []
    for a, b in zip(boundaries, boundaries[1:]):
        if b <= a:
            continue
        state = period_state(
            a, natal, birthplace_zone=birthplace_zone, clock_basis=clock_basis,
            late_zi=late_zi, year_mode=year_mode, leap_policy=leap_policy,
            calendar_provider=calendar_provider, boundary_provider=boundary_provider,
            birth_year_label=birth_year_label, gender=gender,
            decade_start_variant=decade_start_variant,
            decade_progression=decade_progression,
        )
        last = b - timedelta(microseconds=1)
        last_state = period_state(
            last, natal, birthplace_zone=birthplace_zone, clock_basis=clock_basis,
            late_zi=late_zi, year_mode=year_mode, leap_policy=leap_policy,
            calendar_provider=calendar_provider, boundary_provider=boundary_provider,
            birth_year_label=birth_year_label, gender=gender,
            decade_start_variant=decade_start_variant,
            decade_progression=decade_progression,
        )
        if state != last_state:
            raise ValueError("interval boundary grid missed a period-coordinate transition")
        if segments and segments[-1].end_utc == a and segments[-1].state == state:
            previous = segments.pop()
            segments.append(PeriodSegment(previous.start_utc, b, state))
        else:
            segments.append(PeriodSegment(a, b, state))
    if sum((x.end_utc-x.start_utc for x in segments), timedelta()) != (end_utc-start_utc):
        raise AssertionError("event interval exposure does not conserve duration")
    return tuple(segments)


def civil_date_range_intervals(start_day: date, end_day_inclusive: date,
                               zone_name: str) -> tuple[tuple[datetime, datetime], ...]:
    """Convert inclusive local civil dates to all valid half-open UTC intervals.

    Ambiguous midnights return multiple possible intervals; nonexistent
    midnights fail rather than being silently normalized.
    """
    if type(start_day) is not date or type(end_day_inclusive) is not date:
        raise ValueError("civil dates required")
    if end_day_inclusive < start_day:
        raise ValueError("end date precedes start date")
    try:
        zone = ZoneInfo(zone_name)
    except ZoneInfoNotFoundError as exc:
        raise ValueError("unknown IANA timezone") from exc
    a = _wall_utc_candidates(datetime.combine(start_day, time()), zone)
    b = _wall_utc_candidates(datetime.combine(end_day_inclusive + timedelta(days=1), time()), zone)
    if not a or not b:
        raise ValueError("date-range midnight is nonexistent in this timezone")
    result = tuple(sorted({(x, y) for x, y in product(a, b) if y > x}))
    if not result:
        raise ValueError("no valid UTC interval for civil date range")
    return result



@dataclass(frozen=True)
class PeriodOverlaySet:
    decade: PeriodOverlay | None
    annual: PeriodOverlay
    month_five_tigers: PeriodOverlay
    month_palace_stem: PeriodOverlay
    day: PeriodOverlay
    hour: PeriodOverlay


def period_overlays_for_state(
    state: PeriodState,
    natal: NatalCore,
    *,
    transformation_witness: str,
    kui_yue_witness: str,
    include_flow_qu: bool,
) -> PeriodOverlaySet:
    """Bind all source-attested time-cycle Four Transformations.

    Annual/decadal moving-star families are included. Month/day/hour use
    transformations only here; no unverified daily/hourly mobile-star table
    is silently applied.
    """
    common = dict(
        natal_stars=dict(natal.star_branches),
        palace_branches=natal.palace_branches,
        transformation_witness=transformation_witness,
        kui_yue_witness=kui_yue_witness,
        include_flow_qu=include_flow_qu,
    )
    annual = period_overlay(
        "annual", state.year_stem, state.year_branch,
        period_life_branch=state.annual_life_branch, include_mobile=True, **common,
    )
    decade = None
    if state.decade_stem is not None and state.decade_life_branch is not None:
        decade = period_overlay(
            "decade", state.decade_stem, state.decade_life_branch,
            period_life_branch=state.decade_life_branch, include_mobile=True, **common,
        )
    flow_names = ("wen_chang", "wen_qu") if include_flow_qu else ("wen_chang",)
    month_ft = period_overlay(
        "month", *state.month_ganzhi_five_tigers,
        period_life_branch=state.month_life_branch, include_mobile=False,
        mobile_star_names=flow_names, **common,
    )
    month_palace = period_overlay(
        "month", *state.month_ganzhi_palace,
        period_life_branch=state.month_life_branch, include_mobile=False,
        mobile_star_names=flow_names, **common,
    )
    day = period_overlay(
        "day", *state.day_ganzhi, period_life_branch=state.day_life_branch,
        include_mobile=False, mobile_star_names=flow_names, **common,
    )
    hour = period_overlay(
        "hour", *state.hour_ganzhi, period_life_branch=state.hour_life_branch,
        include_mobile=False, **common,
    )
    return PeriodOverlaySet(decade, annual, month_ft, month_palace, day, hour)


def exposure_seconds(segments: tuple[PeriodSegment, ...], *,
                     level: ExposureLevel) -> dict[tuple[int, ...], float]:
    """Exact seconds per active decade/annual/month/day/hour coordinate key."""
    if level not in ("decade", "annual", "month", "day", "hour"):
        raise ValueError("unknown exposure level")
    totals: dict[tuple[int, ...], float] = {}
    for segment in segments:
        s = segment.state
        if level == "decade":
            key = (s.decade_index, s.decade_stem, s.decade_life_branch)
        elif level == "annual":
            key = (s.year_label, s.year_stem, s.year_branch)
        elif level == "month":
            key = (s.year_label, s.effective_month, s.month_life_branch)
        elif level == "day":
            key = (s.year_label, s.effective_month, s.lunar_day, s.day_life_branch)
        else:
            key = (s.year_label, s.effective_month, s.lunar_day,
                   s.hour_branch, s.hour_life_branch)
        totals[key] = totals.get(key, 0.0) + segment.duration_seconds
    return totals
