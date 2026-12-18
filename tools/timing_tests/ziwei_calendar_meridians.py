"""Historical Chinese calendar meridians and issued solar-term date corrections.

Calendar-date assignment, birthplace civil time and apparent/mean solar clocks
are separate inputs. An issued solar-term date label is not a replacement for
the astronomical instant. In particular, the three documented date corrections
are Zhongqi terms; they are not Li Chun or Jie solar-month openings.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from typing import Literal, Mapping, Sequence
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from ziwei_calendar import YearBoundary, ganzhi
from ziwei_clock_bases import clock_candidate

UTC = timezone.utc
CHINA_STANDARD = timezone(timedelta(hours=8))
BEIJING_LMT = timezone(timedelta(hours=7, minutes=45, seconds=40))
BEIJING_LONGITUDE = 116 + 25 / 60
CalendarMeridian = Literal[
    "fixed_120e",
    "beijing_lmt_1914_1928",
    "beijing_apparent_solar_1901_1913",
    "birthplace_civil_date",
    "issued_historical",
]
TimeScale = Literal["UTC", "UT1"]
YearMode = Literal["lunar_new_year", "li_chun"]
AssignmentStatus = Literal[
    "determinate", "transition_ambiguous", "modern_reconstruction",
    "issued_calendar_reproduction",
]
SolarTermKind = Literal["jie", "zhongqi"]


def solar_term_kind(index: int) -> SolarTermKind:
    """Classify the 24-term sequence starting with Minor Cold at index zero.

    Even indexes are Jie (the solar-month openings); odd indexes are Zhongqi
    (the major terms used to determine leap-month membership).
    """
    if type(index) is not int or not 0 <= index < 24:
        raise ValueError("solar-term index must be an integer in 0..23")
    return "jie" if index % 2 == 0 else "zhongqi"


@dataclass(frozen=True)
class CalendarDateAssignment:
    meridian_mode: CalendarMeridian
    meridian_name: str
    offset_seconds: int
    calendar_wall: datetime
    calendar_date: date
    status: AssignmentStatus
    time_scale: TimeScale
    equation_of_time_minutes: float = 0.0


def _base_fields(instant: datetime) -> datetime:
    if not isinstance(instant, datetime) or instant.utcoffset() is None:
        raise ValueError("an offset-aware instant is required")
    # The UTC-shaped fields carry the declared scale. For UT1, callers pass
    # UT1 fields in an offset-aware UTC container and explicitly label UT1.
    return instant.astimezone(UTC).replace(tzinfo=None)


def _scale_for_fixed_120e(
    instant_year: int, calendar_year: int, instant_time_scale: TimeScale
) -> str:
    expected = "UT1" if instant_year < 1972 else "UTC"
    if instant_time_scale != expected:
        raise ValueError(
            f"instant from {instant_year} requires {expected}, not {instant_time_scale}"
        )
    if instant_year < 1972 <= calendar_year:
        raise ValueError(
            "1971/1972 UT1-to-UTC transition needs an explicit time-scale conversion"
        )
    return expected


def _apparent_assignment(
    instant: datetime, *, meridian_mode: CalendarMeridian
) -> CalendarDateAssignment:
    clock = clock_candidate(
        instant, basis="local_apparent_solar",
        longitude=BEIJING_LONGITUDE, instant_time_scale="UT1",
    )
    return CalendarDateAssignment(
        meridian_mode,
        "Beijing apparent solar time (modern astronomical reconstruction)",
        int(BEIJING_LMT.utcoffset(None).total_seconds()),
        clock.wall_datetime, clock.wall_datetime.date(),
        "modern_reconstruction", "UT1", clock.equation_of_time_minutes,
    )


def _lmt_assignment(
    wall: datetime, *, meridian_mode: CalendarMeridian,
    status: AssignmentStatus = "determinate",
) -> CalendarDateAssignment:
    return CalendarDateAssignment(
        meridian_mode, "Beijing local mean time (116°25'E)",
        int(BEIJING_LMT.utcoffset(None).total_seconds()),
        wall, wall.date(), status, "UT1", 0.0,
    )


def _fixed_120e_assignment(
    wall: datetime, *, meridian_mode: CalendarMeridian,
    time_scale: TimeScale, status: AssignmentStatus = "determinate",
) -> CalendarDateAssignment:
    return CalendarDateAssignment(
        meridian_mode, "120°E reference meridian (UTC/UT1+8)",
        int(CHINA_STANDARD.utcoffset(None).total_seconds()),
        wall, wall.date(), status, time_scale, 0.0,
    )


def calendar_date_assignments(
    instant: datetime,
    *,
    meridian_mode: CalendarMeridian,
    instant_time_scale: TimeScale = "UTC",
    birthplace_zone: str | None = None,
) -> tuple[CalendarDateAssignment, ...]:
    """Return every calendar-date assignment under the selected reference.

    The published-calendar date convention is UTC+8 before 1914, Beijing
    local mean time in 1914–1928, UT1+8 in 1929–1971 and UTC+8 from 1972.
    Qing calendar computations before 1912 used an 18th-century method and
    Beijing apparent solar time, but the issued date labels are reproduced by
    UTC+8. That historical calculation method is NOT the same as its date
    assignment rule.

    beijing_apparent_solar_1901_1913 is a separate modern reconstruction arm,
    not the official issued-calendar date. Where an issued almanac date is
    known, that source-specific date remains authoritative.
    """
    if instant_time_scale not in ("UTC", "UT1"):
        raise ValueError("instant_time_scale must be UTC or UT1")
    base = _base_fields(instant)
    standard_wall = base + timedelta(hours=8)
    lmt_wall = base + timedelta(hours=7, minutes=45, seconds=40)

    if meridian_mode == "fixed_120e":
        scale = _scale_for_fixed_120e(base.year, standard_wall.year, instant_time_scale)
        return (_fixed_120e_assignment(
            standard_wall, meridian_mode=meridian_mode, time_scale=scale
        ),)

    if meridian_mode == "beijing_lmt_1914_1928":
        if not (1914 <= standard_wall.year <= 1928
                and 1914 <= lmt_wall.year <= 1928):
            raise ValueError("Beijing LMT arm is bounded to 1914–1928")
        if instant_time_scale != "UT1":
            raise ValueError("1914–1928 Beijing calendar times are UT1+7:45:40")
        return (_lmt_assignment(lmt_wall, meridian_mode=meridian_mode),)

    if meridian_mode == "beijing_apparent_solar_1901_1913":
        if not (1901 <= standard_wall.year <= 1913):
            raise ValueError("Beijing apparent-solar arm is bounded to 1901–1913")
        if instant_time_scale != "UT1":
            raise ValueError("pre-1972 Beijing apparent-solar calculations require UT1")
        return (_apparent_assignment(instant, meridian_mode=meridian_mode),)

    if meridian_mode == "birthplace_civil_date":
        if instant_time_scale != "UTC":
            raise ValueError("IANA civil-date arm requires a UTC instant")
        if not birthplace_zone:
            raise ValueError("birthplace_civil_date requires an IANA timezone")
        if base.year < 1972:
            raise ValueError(
                "pre-1972 birthplace civil date requires a source-backed regional "
                "time standard, not modern IANA UTC history"
            )
        try:
            zone = ZoneInfo(birthplace_zone)
        except ZoneInfoNotFoundError as exc:
            raise ValueError("unknown IANA birthplace timezone") from exc
        wall_aware = instant.astimezone(zone)
        wall = wall_aware.replace(tzinfo=None)
        offset = wall_aware.utcoffset()
        if offset is None:
            raise ValueError("birthplace timezone has no UTC offset")
        return (CalendarDateAssignment(
            meridian_mode, f"birthplace civil date ({birthplace_zone})",
            int(offset.total_seconds()), wall, wall.date(), "determinate",
            "UTC", 0.0,
        ),)

    if meridian_mode != "issued_historical":
        raise ValueError("unknown Chinese calendar meridian")

    # Before 1914 the printed calendar's date labels are reproduced by UTC+8,
    # even though the underlying Qing calculation used apparent solar time.
    if base.year < 1914 and standard_wall.year < 1914:
        scale = _scale_for_fixed_120e(base.year, standard_wall.year, instant_time_scale)
        return (_fixed_120e_assignment(
            standard_wall, meridian_mode=meridian_mode, time_scale=scale,
            status="issued_calendar_reproduction",
        ),)

    # The 1914 change was UTC+8 -> Beijing LMT. Preserve both date labels in
    # the 14m20s interval where those two meridians fall on different dates.
    if base.year == 1913 and standard_wall.year == 1914:
        if instant_time_scale != "UT1":
            raise ValueError("1914 calendar transition is expressed in UT1")
        if standard_wall.date() != lmt_wall.date():
            return (
                _fixed_120e_assignment(
                    standard_wall, meridian_mode=meridian_mode,
                    time_scale="UT1", status="transition_ambiguous",
                ),
                _lmt_assignment(
                    lmt_wall, meridian_mode=meridian_mode,
                    status="transition_ambiguous",
                ),
            )
        if standard_wall.year < 1914:
            return (_fixed_120e_assignment(
                standard_wall, meridian_mode=meridian_mode,
                time_scale="UT1", status="issued_calendar_reproduction",
            ),)
        return (_lmt_assignment(lmt_wall, meridian_mode=meridian_mode),)

    if 1914 <= standard_wall.year <= 1928 and 1914 <= lmt_wall.year <= 1928:
        if instant_time_scale != "UT1":
            raise ValueError("1914–1928 issued calendar uses Beijing mean time (UT1)")
        return (_lmt_assignment(lmt_wall, meridian_mode=meridian_mode),)

    # The 1929 change was Beijing LMT -> the 120°E reference.
    if lmt_wall.year <= 1928 < standard_wall.year:
        if instant_time_scale != "UT1":
            raise ValueError("1929 calendar transition is expressed in UT1")
        return (
            _lmt_assignment(
                lmt_wall, meridian_mode=meridian_mode,
                status="transition_ambiguous",
            ),
            _fixed_120e_assignment(
                standard_wall, meridian_mode=meridian_mode,
                time_scale="UT1", status="transition_ambiguous",
            ),
        )

    if standard_wall.year >= 1929 and lmt_wall.year >= 1929:
        scale = _scale_for_fixed_120e(base.year, standard_wall.year, instant_time_scale)
        return (_fixed_120e_assignment(
            standard_wall, meridian_mode=meridian_mode, time_scale=scale
        ),)

    raise ValueError("historical meridian transition needs a source-specific date assignment")


@dataclass(frozen=True)
class IssuedSolarTermDateOverride:
    year: int
    term_key: str
    term_name: str
    term_index: int
    term_class: SolarTermKind
    computed_local_date: date
    issued_local_date: date
    issued_clock_text: str
    source: str

    @property
    def opens_solar_month(self) -> bool:
        return self.term_class == "jie"


ISSUED_SOLAR_TERM_DATE_OVERRIDES = (
    IssuedSolarTermDateOverride(
        1912, "minor_snow", "Minor Snow", 21, "zhongqi",
        date(1912, 11, 22), date(1912, 11, 23), "00:39",
        "Yuk Tung Liu, Computation of the Chinese calendar; 1912 issued almanac",
    ),
    IssuedSolarTermDateOverride(
        1913, "autumn_equinox", "Autumn Equinox", 17, "zhongqi",
        date(1913, 9, 23), date(1913, 9, 24), "00:48",
        "Yuk Tung Liu, Computation of the Chinese calendar; 1913 issued almanac",
    ),
    IssuedSolarTermDateOverride(
        1979, "major_cold", "Major Cold", 1, "zhongqi",
        date(1979, 1, 20), date(1979, 1, 21), "00:00",
        "Purple Mountain Observatory, Chinese Astronomical Almanac for 1979",
    ),
)


def issued_solar_term_date_override(
    year: int, term_key: str
) -> IssuedSolarTermDateOverride | None:
    """Return a source-attested issued-date correction; never alter the instant."""
    return next((x for x in ISSUED_SOLAR_TERM_DATE_OVERRIDES
                 if x.year == year and x.term_key == term_key), None)


def calendar_year_label(
    assignment: CalendarDateAssignment,
    instant: datetime,
    boundaries: Mapping[int, YearBoundary],
    *,
    mode: YearMode,
    instant_time_scale: TimeScale | None = None,
) -> tuple[int, ...]:
    """Return year labels without comparing UT1 against UTC as if identical."""
    scale = assignment.time_scale if instant_time_scale is None else instant_time_scale
    if scale not in ("UTC", "UT1"):
        raise ValueError("unknown instant time scale")
    if mode not in ("lunar_new_year", "li_chun"):
        raise ValueError("unknown year-boundary mode")
    year = assignment.calendar_date.year
    record = boundaries.get(year)
    if record is None:
        raise ValueError("missing year boundary")
    if mode == "lunar_new_year":
        return (year - int(assignment.calendar_date < record.lunar_new_year),)
    if scale != record.time_scale:
        raise ValueError(
            f"Li Chun boundary uses {record.time_scale}; instant uses {scale}. "
            "Convert to a matching time scale before exact comparison."
        )
    if scale == "UT1":
        instant_value = _base_fields(instant)
        term_value = record.li_chun.replace(tzinfo=None) - timedelta(hours=8)
        before = instant_value < term_value
    else:
        before = instant.astimezone(UTC) < record.li_chun.astimezone(UTC)
    return (year - int(before),)


def calendar_year_labels(assignments: Sequence[CalendarDateAssignment], instant: datetime,
                         boundaries: Mapping[int, YearBoundary], *, mode: YearMode,
                         instant_time_scale: TimeScale | None = None) -> tuple[int, ...]:
    return tuple(sorted({
        label for assignment in assignments
        for label in calendar_year_label(assignment, instant, boundaries, mode=mode,
                                         instant_time_scale=instant_time_scale)
    }))


def calendar_ganzhi_labels(assignments: Sequence[CalendarDateAssignment], instant: datetime,
                            boundaries: Mapping[int, YearBoundary], *, mode: YearMode,
                            instant_time_scale: TimeScale | None = None) -> tuple[tuple[int, int], ...]:
    return tuple(ganzhi(year) for year in calendar_year_labels(
        assignments, instant, boundaries, mode=mode, instant_time_scale=instant_time_scale
    ))
