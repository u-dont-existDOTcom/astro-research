"""Source-bounded Sudarshana Chakra period arithmetic (BPHS 74.4–28).

All inputs are generic. No ephemeris, event scoring, lifespan inference or
default benefic/malefic taxonomy is supplied. The three competing sequence
policies and two clocks are explicit; see the source map.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Mapping
import math

CLOCKS = {"savana_360": Fraction(360), "julian_365.25_normalized": Fraction(1461, 4)}
SEQUENCE_POLICIES = ("parent_sign", "natal_ring", "natal_lord_placement")
LEVELS = ("dasha", "antardasha", "pratyantardasha", "vidasha")
SIGN_LORDS = ("Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury",
              "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter")
OUTCOME_READINGS = ("english_rendering", "els_translation")
NATURES = ("benefic", "malefic", "unclassified")


def _sign(value: int) -> int:
    if type(value) is not int or not 0 <= value < 12:
        raise ValueError("sign must be an integer in [0, 12)")
    return value


def _days(value: int | float | Fraction) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, float, Fraction)):
        raise ValueError("age must be numeric")
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError("age must be finite")
    result = Fraction(value)
    if result < 0:
        raise ValueError("age must be nonnegative")
    return result


@dataclass(frozen=True)
class Period:
    level: str
    path: tuple[int, ...]  # first coordinate is zero-based absolute running year
    sign: int
    natal_ring_house: int  # one-based
    start_day: Fraction
    end_day: Fraction


@dataclass(frozen=True)
class RingPeriods:
    ring: str
    natal_anchor: int
    periods: tuple[Period, ...]


@dataclass(frozen=True)
class SudarshanaPeriods:
    applicable_three_rings: bool
    clock: str
    sequence_policy: str
    rings: tuple[RingPeriods, ...]


def periods_at(
    age_days: int | float | Fraction,
    *,
    lagna: int,
    moon: int,
    sun: int,
    clock: str,
    sequence_policy: str,
    natal_planet_signs: Mapping[str, int] | None = None,
) -> SudarshanaPeriods:
    """Return all four containing periods on each source-admitted ring.

    Fixed durations are exact in the 360-day arm. The 365.25-day arm
    partitions a Julian year into equal twelfths at each level; it is an
    explicit normalized-clock sensitivity, not a solar-return calculation.
    For the two non-parent start rules, recursive use at all lower levels
    is a declared operational variant rather than settled source text.
    """
    age = _days(age_days)
    anchors = (("lagna", _sign(lagna)), ("moon", _sign(moon)), ("sun", _sign(sun)))
    if clock not in CLOCKS or sequence_policy not in SEQUENCE_POLICIES:
        raise ValueError("explicit supported clock and sequence policy required")
    if sequence_policy == "natal_lord_placement":
        if natal_planet_signs is None or not set(SIGN_LORDS) <= natal_planet_signs.keys():
            raise ValueError("all seven classical natal lord placements are required")
        for name in set(SIGN_LORDS):
            _sign(natal_planet_signs[name])
    year = CLOCKS[clock]
    year_index = int(age // year)
    year_start = year_index * year
    three = len({x[1] for x in anchors}) == 3
    rings = []
    for name, anchor in anchors if three else anchors[:1]:
        sign = (anchor + year_index) % 12
        start, duration = year_start, year
        path = (year_index,)
        periods = [Period(LEVELS[0], path, sign, (sign-anchor)%12+1, start, start+duration)]
        for level in LEVELS[1:]:
            width = duration / 12
            index = int((age-start)//width)
            if not 0 <= index < 12:
                raise AssertionError("nested period failed half-open containment")
            if sequence_policy == "parent_sign":
                origin = sign
            elif sequence_policy == "natal_ring":
                origin = anchor
            else:
                origin = natal_planet_signs[SIGN_LORDS[sign]]
            sign = (origin + index) % 12
            start += index * width
            duration = width
            path += (index,)
            periods.append(Period(level, path, sign, (sign-anchor)%12+1, start, start+duration))
        rings.append(RingPeriods(name,anchor,tuple(periods)))
    return SudarshanaPeriods(three,clock,sequence_policy,tuple(rings))


@dataclass(frozen=True)
class EntryHouseFlags:
    house: int
    occupants: tuple[str, ...]
    benefic_count: int
    malefic_count: int
    benefic_positive: bool
    benefic_negative: bool
    malefic_positive: bool
    node_harm: bool
    malefic_majority_diagnostic: bool


def entry_house_flags(
    active_sign: int,
    entry_planet_signs: Mapping[str, int],
    planetary_natures: Mapping[str, str],
    *,
    outcome_reading: str,
) -> tuple[EntryHouseFlags, ...]:
    """List explicit 74.24–25 placement predicates at a period's entry.

    Keep English vs ELS translation differences for benefics in 6/12 and
    node harm. A majority is reported as a diagnostic, not an invented
    quantitative threshold for the Sanskrit 'many malefics'. Callers must
    supply the planetary nature classification; contradictory flags coexist.
    No net fortune score or event-kind assertion is returned.
    """
    anchor = _sign(active_sign)
    if outcome_reading not in OUTCOME_READINGS:
        raise ValueError("explicit translation reading required")
    if not entry_planet_signs or set(entry_planet_signs) != set(planetary_natures):
        raise ValueError("each entry planet needs an explicit nature")
    occupants = [[] for _ in range(12)]
    for name, pos in entry_planet_signs.items():
        if planetary_natures[name] not in NATURES:
            raise ValueError("unknown planetary nature")
        occupants[(_sign(pos)-anchor)%12].append(name)
    flags = []
    for index,names in enumerate(occupants,1):
        b = sum(planetary_natures[x]=="benefic" for x in names)
        m = sum(planetary_natures[x]=="malefic" for x in names)
        if outcome_reading == "english_rendering":
            positive = index not in (6,12)
            negative = index in (6,12)
            node_harm = bool(names) and set(names) <= {"Rahu","Ketu"}
        else:
            positive = index in (1,4,5,6,7,8,9,10,12)
            negative = False  # translation does not assert a negative at 6/12
            node_harm = "Rahu" in names
        flags.append(EntryHouseFlags(
            index,tuple(sorted(names)),b,m,bool(b and positive),bool(b and negative),
            bool(m and index in (3,6,11)),node_harm,m>b,
        ))
    return tuple(flags)
