"""BPHS Ch.46 vv.195-200 Yogini Dasha sequence and birth-balance engine.

The module follows the verse-defined eight-Yogini order and the rule that
the birth Nakshatra number plus three, divided by eight, selects the starting
Yogini. It uses the elapsed fraction of the birth Nakshatra to calculate the
remaining first Dasha. The text does not settle a civil-day year convention,
so 360-day and tropical-year variants are explicit.

Nakshatra indexes are zero-based: Ashwini=0, Bharani=1, ... Revati=26.
No personal birth data or event scores are used.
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
class YoginiDefinition:
    name: str
    planet: str
    years: int


YOGINIS: tuple[YoginiDefinition, ...] = (
    YoginiDefinition("Mangala", "Moon", 1),
    YoginiDefinition("Pingala", "Sun", 2),
    YoginiDefinition("Dhanya", "Jupiter", 3),
    YoginiDefinition("Bhramari", "Mars", 4),
    YoginiDefinition("Bhadrika", "Mercury", 5),
    YoginiDefinition("Ulka", "Saturn", 6),
    YoginiDefinition("Siddha", "Venus", 7),
    YoginiDefinition("Sankata", "Rahu", 8),
)


@dataclass(frozen=True)
class YoginiPeriod:
    sequence_index: int
    cycle_number: int
    yogini: str
    planet: str
    nominal_years: int
    start_age_years: float
    end_age_years: float
    duration_days: float
    year_basis: YearBasis


def starting_yogini_index(birth_nakshatra_index: int) -> int:
    """Return the zero-based Yogini index from BPHS v.199."""
    if (
        not isinstance(birth_nakshatra_index, int)
        or isinstance(birth_nakshatra_index, bool)
        or birth_nakshatra_index not in range(27)
    ):
        raise ValueError("birth_nakshatra_index must be an integer in 0..26")
    # Verse: add three to the one-based birth Nakshatra number and divide by 8.
    remainder = (birth_nakshatra_index + 1 + 3) % 8
    yogini_number = remainder if remainder else 8
    return yogini_number - 1


def build_timeline(
    birth_nakshatra_index: int,
    elapsed_fraction_of_birth_nakshatra: float,
    *,
    year_basis: YearBasis = "savanna_360",
    horizon_years: float = 120.0,
) -> tuple[YoginiPeriod, ...]:
    """Build Yogini periods from birth through the specified horizon.

    Verse 200 determines the first-period balance from the Nakshatra's
    elapsed/remaining portion. Later periods use the full nominal duration.
    The first Dasha starts at birth; its first segment is shortened by the
    fraction of the birth Nakshatra already elapsed.

    The source does not state whether one Dasha year is 360 days or a tropical
    year. Both are exposed as explicit conventions, defaulting to 360 days
    for the common Savana-year convention. This is not tuned to event dates.
    """
    start_index = starting_yogini_index(birth_nakshatra_index)
    if year_basis not in YEAR_DAYS:
        raise ValueError(f"unknown year_basis: {year_basis}")
    if (
        not isinstance(elapsed_fraction_of_birth_nakshatra, (int, float))
        or isinstance(elapsed_fraction_of_birth_nakshatra, bool)
        or not 0.0 <= elapsed_fraction_of_birth_nakshatra < 1.0
    ):
        raise ValueError("elapsed_fraction_of_birth_nakshatra must be numeric in [0, 1)")
    if (
        not isinstance(horizon_years, (int, float))
        or isinstance(horizon_years, bool)
        or horizon_years <= 0
        or not float(horizon_years) < float("inf")
    ):
        raise ValueError("horizon_years must be positive, numeric and finite")

    year_days = YEAR_DAYS[year_basis]
    elapsed_years = 0.0
    periods: list[YoginiPeriod] = []
    sequence_index = 0
    while elapsed_years < horizon_years:
        yogini_index = (start_index + sequence_index) % 8
        definition = YOGINIS[yogini_index]
        nominal_years = definition.years
        if sequence_index == 0:
            effective_years = nominal_years * (
                1.0 - elapsed_fraction_of_birth_nakshatra
            )
        else:
            effective_years = float(nominal_years)

        if effective_years <= 0:
            raise ValueError("the first Dasha has no remaining balance")
        end_years = elapsed_years + effective_years
        periods.append(YoginiPeriod(
            sequence_index=sequence_index,
            cycle_number=sequence_index // 8,
            yogini=definition.name,
            planet=definition.planet,
            nominal_years=nominal_years,
            start_age_years=elapsed_years,
            end_age_years=end_years,
            duration_days=effective_years * year_days,
            year_basis=year_basis,
        ))
        elapsed_years = end_years
        sequence_index += 1

    return tuple(periods)


def cycle_length_years() -> int:
    """The eight source durations sum to one 36-year Yogini cycle."""
    return sum(item.years for item in YOGINIS)

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]