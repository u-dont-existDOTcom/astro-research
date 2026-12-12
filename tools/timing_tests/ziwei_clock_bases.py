"""Source-separated clock bases for Zi Wei birth-time reconstruction.

Civil wall time, standard time, local mean solar time and local apparent
solar time are different inputs. Historical astronomical records also need
an explicit UTC versus UT1 time-scale label.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from importlib.metadata import version
from math import isfinite
from typing import Literal
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import swisseph as swe

from ziwei_civil_calendar import hour_branch

UTC = timezone.utc
PYSWISSEPH_VERSION = "2.10.3.2"
ClockBasis = Literal[
    "beijing_utc8",
    "birthplace_civil",
    "birthplace_standard",
    "local_mean_solar",
    "local_apparent_solar",
    "explicit_fixed_offset",
]
LateZiPolicy = Literal["same_day", "next_day"]
TimeScale = Literal["UTC", "UT1"]


@dataclass(frozen=True)
class ClockCandidate:
    basis: ClockBasis
    instant: datetime
    instant_time_scale: TimeScale
    wall_datetime: datetime
    offset_seconds: float | None
    longitude: float | None
    longitude_correction_minutes: float
    equation_of_time_minutes: float
    hour_branch: int
    late_zi: bool


@dataclass(frozen=True)
class ChartClockDate:
    clock: ClockCandidate
    late_zi_policy: LateZiPolicy
    day_offset: int
    chart_datetime: datetime


def _aware_fields(value: datetime) -> datetime:
    if not isinstance(value, datetime) or value.utcoffset() is None:
        raise ValueError("an offset-aware instant is required")
    return value.astimezone(UTC).replace(tzinfo=None)


def _jd_ut_from_instant(instant: datetime, instant_time_scale: TimeScale) -> float:
    fields = _aware_fields(instant)
    if instant_time_scale == "UT1":
        hour = fields.hour + fields.minute / 60 + (
            fields.second + fields.microsecond / 1_000_000
        ) / 3600
        return float(swe.julday(fields.year, fields.month, fields.day, hour, swe.GREG_CAL))
    if instant_time_scale == "UTC":
        second = fields.second + fields.microsecond / 1_000_000
        _, jd_ut = swe.utc_to_jd(
            fields.year, fields.month, fields.day, fields.hour, fields.minute,
            second, swe.GREG_CAL
        )
        return float(jd_ut)
    raise ValueError("instant_time_scale must be UTC or UT1")


def _ut1_datetime(instant: datetime, instant_time_scale: TimeScale) -> datetime:
    fields = _aware_fields(instant)
    if instant_time_scale == "UT1":
        return fields
    jd_ut = _jd_ut_from_instant(instant, instant_time_scale)
    year, month, day, hour = swe.revjul(jd_ut, swe.GREG_CAL)
    whole_hour = int(hour)
    minute_float = (hour - whole_hour) * 60
    whole_minute = int(minute_float)
    seconds = (minute_float - whole_minute) * 60
    micros = round(seconds * 1_000_000)
    return datetime(year, month, day, whole_hour, whole_minute) + timedelta(microseconds=micros)


def equation_of_time_minutes(
    instant: datetime, *, instant_time_scale: TimeScale = "UTC"
) -> float:
    """Apparent minus mean solar time, evaluated at UT1 by Swiss Ephemeris."""
    if version("pyswisseph") != PYSWISSEPH_VERSION:
        raise ValueError("pyswisseph version drift")
    if _aware_fields(instant).year < 1972 and instant_time_scale != "UT1":
        raise ValueError("pre-1972 equation-of-time inputs must be explicitly labelled UT1")
    return float(swe.time_equ(_jd_ut_from_instant(instant, instant_time_scale)) * 1440.0)


def _longitude(value: float | None, required: bool) -> float | None:
    if value is None:
        if required:
            raise ValueError("this clock basis requires birthplace longitude")
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("longitude must be numeric")
    result = float(value)
    if not isfinite(result) or not -180 <= result <= 180:
        raise ValueError("longitude must be finite and within -180..180")
    return result


def clock_candidate(
    instant: datetime,
    *,
    basis: ClockBasis,
    birthplace_zone: str | None = None,
    longitude: float | None = None,
    fixed_offset_minutes: float | None = None,
    instant_time_scale: TimeScale = "UTC",
) -> ClockCandidate:
    """Calculate one clock reading from a scale-labelled instant.

    birthplace_civil retains the actual IANA wall clock, including DST.
    birthplace_standard removes the zone's DST component. These IANA modes
    require UTC input. local_mean_solar uses UT1 + longitude*4 minutes;
    local_apparent_solar additionally adds equation of time. For historical
    records before 1972, callers may supply UT1 explicitly.
    """
    fields = _aware_fields(instant)
    if instant_time_scale not in ("UTC", "UT1"):
        raise ValueError("instant_time_scale must be UTC or UT1")
    if basis in ("birthplace_civil", "birthplace_standard") and fields.year < 1972:
        raise ValueError(
            "pre-1972 birthplace civil time requires a source-backed regional time scale; "
            "use UT1 plus an explicit offset/longitude instead of assuming IANA UTC"
        )
    if (basis in ("local_mean_solar", "local_apparent_solar")
        and fields.year < 1972 and instant_time_scale != "UT1"):
        raise ValueError("pre-1972 solar-clock calculations require an explicitly labelled UT1 instant")
    lon = _longitude(longitude, basis in ("local_mean_solar", "local_apparent_solar"))
    offset_seconds: float | None = None
    lon_correction = 0.0
    eot = 0.0

    if basis == "beijing_utc8":
        offset_seconds = 8 * 3600
        wall = (fields + timedelta(seconds=offset_seconds))
    elif basis in ("birthplace_civil", "birthplace_standard"):
        if instant_time_scale != "UTC":
            raise ValueError("IANA civil/standard clock modes require a UTC instant")
        if not birthplace_zone:
            raise ValueError("birthplace clock basis requires an IANA timezone")
        try:
            zone = ZoneInfo(birthplace_zone)
        except ZoneInfoNotFoundError as exc:
            raise ValueError("unknown IANA birthplace timezone") from exc
        actual = fields.replace(tzinfo=UTC).astimezone(zone)
        actual_offset = actual.utcoffset()
        if actual_offset is None:
            raise ValueError("birthplace timezone has no UTC offset")
        if basis == "birthplace_civil":
            offset_seconds = actual_offset.total_seconds()
        else:
            dst = actual.dst() or timedelta()
            offset_seconds = (actual_offset - dst).total_seconds()
        wall = fields + timedelta(seconds=offset_seconds)
    elif basis == "local_mean_solar":
        offset_seconds = lon * 240.0
        lon_correction = lon * 4.0
        wall = _ut1_datetime(instant, instant_time_scale) + timedelta(seconds=offset_seconds)
    elif basis == "local_apparent_solar":
        offset_seconds = lon * 240.0
        lon_correction = lon * 4.0
        eot = equation_of_time_minutes(instant, instant_time_scale=instant_time_scale)
        wall = _ut1_datetime(instant, instant_time_scale) + timedelta(
            seconds=offset_seconds + eot * 60
        )
    elif basis == "explicit_fixed_offset":
        if (fixed_offset_minutes is None or isinstance(fixed_offset_minutes, bool)
            or not isinstance(fixed_offset_minutes, (int, float))
            or not isfinite(float(fixed_offset_minutes))
            or not -14 * 60 <= float(fixed_offset_minutes) <= 14 * 60):
            raise ValueError("explicit fixed UTC offset in minutes is required")
        offset_seconds = float(fixed_offset_minutes) * 60
        wall = fields + timedelta(seconds=offset_seconds)
    else:
        raise ValueError("unknown clock basis")

    hb = hour_branch(wall.hour)
    return ClockCandidate(
        basis, instant, instant_time_scale, wall, offset_seconds, lon,
        lon_correction, eot, hb, hb == 0 and wall.hour == 23,
    )


def chart_clock_date(
    clock: ClockCandidate,
    *,
    late_zi_policy: LateZiPolicy,
) -> ChartClockDate:
    """Apply the declared late-Zi day rule to the selected clock reading."""
    if late_zi_policy not in ("same_day", "next_day"):
        raise ValueError("unknown late-Zi policy")
    offset = 1 if clock.late_zi and late_zi_policy == "next_day" else 0
    chart = clock.wall_datetime + timedelta(days=offset)
    return ChartClockDate(clock, late_zi_policy, offset, chart)


def beijing_local_mean_clock(
    instant: datetime, *, instant_time_scale: TimeScale = "UTC"
) -> ClockCandidate:
    """Beijing local mean solar clock at 116°25′E; no equation-of-time term."""
    return clock_candidate(
        instant, basis="local_mean_solar", longitude=116 + 25 / 60,
        instant_time_scale=instant_time_scale,
    )
