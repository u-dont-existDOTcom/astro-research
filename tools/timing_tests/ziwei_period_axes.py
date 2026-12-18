"""Zi Wei period-state and exact interval adapter for independent clock/date axes.

The hour clock and lunar-calendar date meridian are separate arguments.
A small detection grid locates changes; each detected boundary is then
bisected to microsecond resolution. Ambiguous historical meridian windows
fail closed and must be evaluated as separate explicit source arms.
"""
from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timedelta, timezone
from typing import Literal

from ziwei_calendar import BEIJING, ganzhi
from ziwei_calendar_meridians import calendar_date_assignments, calendar_year_label
from ziwei_civil_calendar import (
    CalendarProvider, ClockBasis, LateZi, YearMode, LeapPolicy,
    _utc, boundary_map, calendar_date_witness, hour_ganzhi,
)
from ziwei_clock_bases import clock_candidate, chart_clock_date
from ziwei_classical_cycles import ZiWeiCycleInput, calculate_cycles
from ziwei_natal_core import (
    NatalCore, effective_month, palace_stem,
)
from ziwei_transit_stars import monthly_transformation_stem, subperiod_geometry
from ziwei_period_intervals import PeriodSegment, PeriodState

UTC = timezone.utc


def _zone_label(basis: str, birthplace_zone: str | None,
                longitude: float | None, fixed_offset_minutes: float | None) -> str:
    if basis in ("birthplace_civil", "birthplace_standard", "birthplace_wall"):
        return birthplace_zone or "missing birthplace zone"
    if basis in ("local_mean_solar", "local_apparent_solar"):
        return f"longitude:{longitude}"
    if basis == "explicit_fixed_offset":
        return f"fixed-offset:{fixed_offset_minutes}"
    return "fixed UTC+08:00"


def period_states_with_axes(
    instant: datetime,
    natal: NatalCore,
    *,
    birthplace_zone: str | None,
    clock_basis: ClockBasis,
    calendar_meridian: str,
    late_zi: LateZi,
    year_mode: YearMode,
    leap_policy: LeapPolicy,
    calendar_provider: CalendarProvider,
    boundary_provider: CalendarProvider,
    instant_time_scale: Literal["UTC", "UT1"] = "UTC",
    birthplace_longitude: float | None = None,
    fixed_offset_minutes: float | None = None,
    birth_year_label: int | None = None,
    gender: Literal["male", "female"] | None = None,
    decade_start_variant: str = "classical_adjacent_palace",
    decade_progression: str = "branch_order",
) -> tuple[PeriodState, ...]:
    """Calculate every state permitted by the declared clock/date conventions."""
    utc = _utc(instant)
    clock_aliases = {
        "beijing_reference": "beijing_utc8",
        "birthplace_wall": "birthplace_civil",
    }
    basis = clock_aliases.get(clock_basis, clock_basis)
    clock = clock_candidate(
        utc, basis=basis, birthplace_zone=birthplace_zone,
        longitude=birthplace_longitude,
        fixed_offset_minutes=fixed_offset_minutes,
        instant_time_scale=instant_time_scale,
    )
    clock_date = chart_clock_date(clock, late_zi_policy=late_zi)
    assignments = calendar_date_assignments(
        utc, meridian_mode=calendar_meridian,
        instant_time_scale=instant_time_scale,
        birthplace_zone=birthplace_zone,
    )
    if not assignments:
        raise ValueError("calendar meridian returned no date assignments")

    results = []
    for assignment in assignments:
        chart_date = assignment.calendar_date + timedelta(days=clock_date.day_offset)
        if not 1901 <= chart_date.year <= 2100:
            raise ValueError("supported calendar years are 1901..2100")
        witness = calendar_date_witness(chart_date, calendar_provider)
        chart_instant = utc + timedelta(days=clock_date.day_offset)
        adjusted_assignment = replace(
            assignment,
            calendar_date=chart_date,
            calendar_wall=assignment.calendar_wall
            + timedelta(days=clock_date.day_offset),
        )
        years = {chart_date.year, chart_instant.astimezone(BEIJING).year}
        boundaries = boundary_map(tuple(years), boundary_provider)
        label = calendar_year_label(
            adjusted_assignment, chart_instant, boundaries,
            mode=year_mode, instant_time_scale=instant_time_scale,
        )[0]
        stem, branch = ganzhi(label)
        hb = clock.hour_branch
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
            decade_stem = (None if decade_life is None
                           else palace_stem(natal.year_stem, decade_life))
        results.append(PeriodState(
            calendar_provider, boundary_provider, clock_basis,
            _zone_label(basis, birthplace_zone, birthplace_longitude,
                        fixed_offset_minutes),
            year_mode, late_zi, leap_policy, label, stem, branch,
            witness.lunar_year, witness.signed_lunar_month, witness.lunar_day,
            effective, witness.day_ganzhi,
            hour_ganzhi(witness.day_ganzhi[0], hb), hb,
            virtual_age, decade_index, decade_life, decade_stem,
            branch, geometry.dou_jun, geometry.month_life_branch,
            geometry.day_life_branch, geometry.hour_life_branch,
            (month_stem_ft, month_branch),
            (month_stem_palace, geometry.month_life_branch),
            calendar_meridian, assignment.status, instant_time_scale,
            chart_date, assignment.equation_of_time_minutes,
            clock.equation_of_time_minutes,
        ))
    return tuple(results)


def period_state_with_axes(
    instant: datetime,
    natal: NatalCore,
    **kwargs,
) -> PeriodState:
    """Single-state convenience wrapper; ambiguity is never silently collapsed."""
    states = period_states_with_axes(instant, natal, **kwargs)
    if len(states) != 1:
        raise ValueError(
            "historical calendar meridian has multiple valid date assignments; "
            "evaluate each explicit assignment separately"
        )
    return states[0]


def split_event_interval_with_axes(
    start: datetime,
    end: datetime,
    natal: NatalCore,
    *,
    sample_minutes: int = 15,
    **state_kwargs,
) -> tuple[PeriodSegment, ...]:
    """Partition [start,end) while preserving independent clock/date bases.

    The detection grid is only used to bracket transitions. Every detected
    transition is then located by binary search to one microsecond. The
    adapter fails closed if a sample falls inside a historical ambiguity.
    """
    start_utc, end_utc = _utc(start), _utc(end)
    if end_utc <= start_utc:
        raise ValueError("event interval must have positive duration")
    if type(sample_minutes) is not int or not 1 <= sample_minutes <= 60:
        raise ValueError("sample_minutes must be an integer from 1 to 60")

    cache: dict[datetime, PeriodState] = {}

    def state_at(point: datetime) -> PeriodState:
        point = point.astimezone(UTC)
        if point not in cache:
            cache[point] = period_state_with_axes(point, natal, **state_kwargs)
        return cache[point]

    points = {start_utc, end_utc}
    step = timedelta(minutes=sample_minutes)
    cursor = start_utc
    while cursor < end_utc:
        nxt = min(cursor + step, end_utc)
        # Keep every grid edge: a true transition can occur exactly at the
        # start of a sample cell and would otherwise be attributed to neither
        # adjacent cell's interior.
        points.add(cursor)
        points.add(nxt)
        left_state = state_at(cursor)
        right_probe = nxt - timedelta(microseconds=1)
        if right_probe < cursor:
            cursor = nxt
            continue
        right_state = state_at(right_probe)
        if left_state != right_state:
            # Find the first microsecond whose state differs from the left.
            lo, hi = cursor, right_probe
            while hi - lo > timedelta(microseconds=1):
                mid = lo + (hi - lo) / 2
                mid = mid.replace(tzinfo=UTC)
                if state_at(mid) == left_state:
                    lo = mid
                else:
                    hi = mid
            points.add(hi)
            # A second state change in the same detection cell is possible
            # when clock and calendar midnights are close together. Continue
            # from the first boundary rather than assuming one change only.
            probe = hi
            probe_state = state_at(probe)
            while probe < right_probe and probe_state != right_state:
                lo2, hi2 = probe, right_probe
                while hi2 - lo2 > timedelta(microseconds=1):
                    mid2 = lo2 + (hi2 - lo2) / 2
                    mid2 = mid2.replace(tzinfo=UTC)
                    if state_at(mid2) == probe_state:
                        lo2 = mid2
                    else:
                        hi2 = mid2
                if hi2 <= probe:
                    break
                points.add(hi2)
                probe = hi2
                probe_state = state_at(probe)
        cursor = nxt

    ordered = sorted(points)
    segments: list[PeriodSegment] = []
    for a, b in zip(ordered, ordered[1:]):
        if b <= a:
            continue
        state = state_at(a)
        last_state = state_at(b - timedelta(microseconds=1))
        if state != last_state:
            raise ValueError(
                "period transition detection grid missed a boundary; "
                "reduce sample_minutes or add a source-specific boundary"
            )
        if segments and segments[-1].end_utc == a and segments[-1].state == state:
            previous = segments.pop()
            segments.append(PeriodSegment(previous.start_utc, b, state))
        else:
            segments.append(PeriodSegment(a, b, state))
    if sum((x.end_utc-x.start_utc for x in segments), timedelta()) != end_utc-start_utc:
        raise AssertionError("event interval exposure does not conserve duration")
    return tuple(segments)
