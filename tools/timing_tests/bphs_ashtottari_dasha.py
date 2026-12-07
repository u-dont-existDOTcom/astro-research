"""BPHS Ashtottari Dasha (Ch.46 vv.17-22) with the 28-unit Ardra sequence.

The source assigns 4,3,4,3,4,3,4,3 Nakshatra units to the eight lords,
beginning at Ardra. The 28th unit is Abhijit, which occupies the last quarter
of Uttara Ashadha plus the first 1/15 of Shravana. The remainder of Shravana
is its own unit. This creates unequal longitude widths but equal Dasha-year
shares within each lord's group.

Input is geocentric sidereal ecliptic longitude already calculated with an
explicit ayanamsa. This module does not choose an ayanamsa or determine
eligibility; the separate Ch.46 eligibility screener handles that.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


YearBasis = Literal["savanna_360", "tropical"]
YEAR_DAYS: dict[YearBasis, float] = {
    "savanna_360": 360.0,
    "tropical": 365.2425,
}


@dataclass(frozen=True)
class NakshatraUnit:
    name: str
    start_longitude: float
    end_longitude: float
    lord_index: int
    unit_index_within_lord: int


@dataclass(frozen=True)
class AshtottariLord:
    planet: str
    years: int
    group_size: int


@dataclass(frozen=True)
class AshtottariPeriod:
    sequence_index: int
    cycle_number: int
    planet: str
    full_years: int
    start_age_years: float
    end_age_years: float
    duration_days: float
    year_basis: YearBasis
    is_birth_balance: bool


LORDS: tuple[AshtottariLord, ...] = (
    AshtottariLord("Sun", 6, 4),
    AshtottariLord("Moon", 15, 3),
    AshtottariLord("Mars", 8, 4),
    AshtottariLord("Mercury", 17, 3),
    AshtottariLord("Saturn", 10, 4),
    AshtottariLord("Jupiter", 19, 3),
    AshtottariLord("Rahu", 12, 4),
    AshtottariLord("Venus", 21, 3),
)

# 28 units, counted from Ardra. Abhijit is the 17th unit (zero-based 16).
# Uttara Ashadha's first three padas form one unit; its last pada and the
# first 1/15 of Shravana form Abhijit; the rest of Shravana is the next unit.
def _build_units() -> tuple[NakshatraUnit, ...]:
    # Standard sidereal zodiac boundaries in degrees.
    regular = [
        ("Ardra", 66 + 40 / 60, 80.0, 0, 0),
        ("Punarvasu", 80.0, 93 + 20 / 60, 0, 1),
        ("Pushya", 93 + 20 / 60, 106 + 40 / 60, 0, 2),
        ("Ashlesha", 106 + 40 / 60, 120.0, 0, 3),
        ("Magha", 120.0, 133 + 20 / 60, 1, 0),
        ("Purva Phalguni", 133 + 20 / 60, 146 + 40 / 60, 1, 1),
        ("Uttara Phalguni", 146 + 40 / 60, 160.0, 1, 2),
        ("Hasta", 160.0, 173 + 20 / 60, 2, 0),
        ("Chitra", 173 + 20 / 60, 186 + 40 / 60, 2, 1),
        ("Swati", 186 + 40 / 60, 200.0, 2, 2),
        ("Vishakha", 200.0, 213 + 20 / 60, 2, 3),
        ("Anuradha", 213 + 20 / 60, 226 + 40 / 60, 3, 0),
        ("Jyeshtha", 226 + 40 / 60, 240.0, 3, 1),
        ("Mula", 240.0, 253 + 20 / 60, 3, 2),
        ("Purva Ashadha", 253 + 20 / 60, 266 + 40 / 60, 4, 0),
        ("Uttara Ashadha (first three padas)", 266 + 40 / 60, 276 + 40 / 60, 4, 1),
        ("Abhijit", 276 + 40 / 60, 280 + 53 / 60 + 20 / 3600, 4, 2),
        ("Shravana (after Abhijit)", 280 + 53 / 60 + 20 / 3600, 293 + 20 / 60, 4, 3),
        ("Dhanishtha", 293 + 20 / 60, 306 + 40 / 60, 5, 0),
        ("Shatabhisha", 306 + 40 / 60, 320.0, 5, 1),
        ("Purva Bhadrapada", 320.0, 333 + 20 / 60, 5, 2),
        ("Uttara Bhadrapada", 333 + 20 / 60, 346 + 40 / 60, 6, 0),
        ("Revati", 346 + 40 / 60, 360.0, 6, 1),
        ("Ashwini", 0.0, 13 + 20 / 60, 6, 2),
        ("Bharani", 13 + 20 / 60, 26 + 40 / 60, 6, 3),
        ("Krittika", 26 + 40 / 60, 40.0, 7, 0),
        ("Rohini", 40.0, 53 + 20 / 60, 7, 1),
        ("Mrigashira", 53 + 20 / 60, 66 + 40 / 60, 7, 2),
    ]
    return tuple(NakshatraUnit(*item) for item in regular)


NAKSHATRA_UNITS = _build_units()


def locate_birth_unit(sidereal_longitude: float) -> tuple[int, NakshatraUnit, float]:
    """Return unit index, unit and fractional longitude elapsed within it."""
    if not isinstance(sidereal_longitude, (int, float)) or isinstance(sidereal_longitude, bool):
        raise ValueError("sidereal_longitude must be numeric")
    if not 0.0 <= sidereal_longitude < 360.0:
        raise ValueError("sidereal_longitude must be in [0, 360)")
    for index, unit in enumerate(NAKSHATRA_UNITS):
        if unit.start_longitude <= sidereal_longitude < unit.end_longitude:
            fraction = (
                (sidereal_longitude - unit.start_longitude)
                / (unit.end_longitude - unit.start_longitude)
            )
            return index, unit, fraction
    raise AssertionError("longitude did not fall in an Ashtottari unit")


def build_timeline(
    sidereal_longitude: float,
    *,
    year_basis: YearBasis = "savanna_360",
    horizon_years: float = 120.0,
) -> tuple[AshtottariPeriod, ...]:
    """Build the 108-year Ashtottari timeline from the Moon's sidereal longitude.

    Each lord's total years are distributed equally across its 3 or 4 Nakshatra
    units. The birth balance is the remaining share of the lord's full period:
    remaining units in the group multiplied by years per unit. The sequence
    then advances through the eight lords cyclically.

    The source does not settle whether one Dasha year is 360 days or a
    tropical year; both are exposed explicitly.
    """
    if year_basis not in YEAR_DAYS:
        raise ValueError(f"unknown year_basis: {year_basis}")
    if (
        not isinstance(horizon_years, (int, float))
        or isinstance(horizon_years, bool)
        or horizon_years <= 0
        or not float(horizon_years) < float("inf")
    ):
        raise ValueError("horizon_years must be positive, numeric and finite")

    unit_index, unit, fraction_elapsed = locate_birth_unit(sidereal_longitude)
    current_lord_index = unit.lord_index
    current_lord = LORDS[current_lord_index]
    units_elapsed = unit.unit_index_within_lord + fraction_elapsed
    years_per_unit = current_lord.years / current_lord.group_size
    balance_years = years_per_unit * (
        current_lord.group_size - units_elapsed
    )
    if balance_years <= 0:
        raise AssertionError("Ashtottari birth balance must be positive")

    year_days = YEAR_DAYS[year_basis]
    periods: list[AshtottariPeriod] = []
    age = 0.0
    sequence_index = 0
    while age < horizon_years:
        lord_index = (current_lord_index + sequence_index) % len(LORDS)
        lord = LORDS[lord_index]
        duration = balance_years if sequence_index == 0 else float(lord.years)
        end_age = age + duration
        periods.append(AshtottariPeriod(
            sequence_index=sequence_index,
            cycle_number=sequence_index // 8,
            planet=lord.planet,
            full_years=lord.years,
            start_age_years=age,
            end_age_years=end_age,
            duration_days=duration * year_days,
            year_basis=year_basis,
            is_birth_balance=(sequence_index == 0),
        ))
        age = end_age
        sequence_index += 1

    return tuple(periods)


def cycle_length_years() -> int:
    """The eight full Mahadasha durations sum to 108 years."""
    return sum(item.years for item in LORDS)

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]