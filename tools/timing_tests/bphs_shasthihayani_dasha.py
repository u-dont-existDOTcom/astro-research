"""BPHS Shasthihayani Dasha sequence variants from Ch.46 vv.40-41.

The Sanskrit verse gives an Ashwini-starting 3/4/3 repeating group pattern
and eight Dasha lords/durations. The Santhanam English translation's table
instead gives a non-consecutive star allocation and omits Chitra. These are
preserved as separate variants. BPHS vv.40-41 do not state a birth-balance
formula; this module returns the selected lord and full sequence only.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


Variant = Literal[
    "sanskrit_28_star_3_4_alternation",
    "santhanam_nonconsecutive_table",
]

LORD_ORDER = (
    "Jupiter", "Sun", "Mars", "Moon",
    "Mercury", "Venus", "Saturn", "Rahu",
)
LORD_YEARS = {
    "Jupiter": 10,
    "Sun": 10,
    "Mars": 10,
    "Moon": 6,
    "Mercury": 6,
    "Venus": 6,
    "Saturn": 6,
    "Rahu": 6,
}

# Interpretation of the Sanskrit 3/4/3 repeated grouping over 28 star-units.
SANSKRIT_28_STAR_MAPPING = {
    "Ashwini": "Jupiter",
    "Bharani": "Jupiter",
    "Krittika": "Jupiter",
    "Rohini": "Sun",
    "Mrigashira": "Sun",
    "Ardra": "Sun",
    "Punarvasu": "Sun",
    "Pushya": "Mars",
    "Ashlesha": "Mars",
    "Magha": "Mars",
    "Purva Phalguni": "Moon",
    "Uttara Phalguni": "Moon",
    "Hasta": "Moon",
    "Chitra": "Moon",
    "Swati": "Mercury",
    "Vishakha": "Mercury",
    "Anuradha": "Mercury",
    "Jyeshtha": "Venus",
    "Mula": "Venus",
    "Purva Ashadha": "Venus",
    "Uttara Ashadha": "Venus",
    "Abhijit": "Saturn",
    "Shravana": "Saturn",
    "Dhanishtha": "Saturn",
    "Shatabhisha": "Rahu",
    "Purva Bhadrapada": "Rahu",
    "Uttara Bhadrapada": "Rahu",
    "Revati": "Rahu",
}

# Literal star allocation in the Santhanam English translation table.
# Chitra is not assigned by that table; it is not filled in by inference.
ALTERNATE_ENGLISH_27_STAR_MAPPING = {
    "Ashwini": "Jupiter",
    "Bharani": "Jupiter",
    "Krittika": "Jupiter",
    "Punarvasu": "Jupiter",
    "Rohini": "Sun",
    "Mrigashira": "Sun",
    "Ardra": "Sun",
    "Uttara Ashadha": "Sun",
    "Pushya": "Mars",
    "Ashlesha": "Mars",
    "Magha": "Mars",
    "Revati": "Mars",
    "Purva Phalguni": "Moon",
    "Uttara Phalguni": "Moon",
    "Hasta": "Moon",
    "Swati": "Mercury",
    "Vishakha": "Mercury",
    "Anuradha": "Mercury",
    "Jyeshtha": "Venus",
    "Mula": "Venus",
    "Purva Ashadha": "Venus",
    "Abhijit": "Saturn",
    "Shravana": "Saturn",
    "Dhanishtha": "Saturn",
    "Shatabhisha": "Rahu",
    "Purva Bhadrapada": "Rahu",
    "Uttara Bhadrapada": "Rahu",
}


@dataclass(frozen=True)
class ShasthihayaniPeriod:
    sequence_index: int
    planet: str
    years: int
    is_birth_period: bool


@dataclass(frozen=True)
class ShasthihayaniSequence:
    birth_nakshatra: str
    starting_lord: str
    periods: tuple[ShasthihayaniPeriod, ...]
    total_years: int
    variant: Variant
    balance_policy: str


def build_sequence(
    birth_nakshatra: str,
    *,
    variant: Variant = "sanskrit_28_star_3_4_alternation",
) -> ShasthihayaniSequence:
    """Return the 60-year sequence under one explicit source interpretation."""
    if variant == "sanskrit_28_star_3_4_alternation":
        mapping = SANSKRIT_28_STAR_MAPPING
    elif variant == "santhanam_nonconsecutive_table":
        mapping = ALTERNATE_ENGLISH_27_STAR_MAPPING
    else:
        raise ValueError("unknown Shasthihayani source variant")

    if not isinstance(birth_nakshatra, str) or birth_nakshatra not in mapping:
        raise ValueError(
            f"{birth_nakshatra!r} is not assigned by variant {variant}"
        )
    starting_lord = mapping[birth_nakshatra]
    start_index = LORD_ORDER.index(starting_lord)
    periods = tuple(
        ShasthihayaniPeriod(
            sequence_index=index,
            planet=LORD_ORDER[(start_index + index) % len(LORD_ORDER)],
            years=LORD_YEARS[LORD_ORDER[(start_index + index) % len(LORD_ORDER)]],
            is_birth_period=(index == 0),
        )
        for index in range(len(LORD_ORDER))
    )
    return ShasthihayaniSequence(
        birth_nakshatra=birth_nakshatra,
        starting_lord=starting_lord,
        periods=periods,
        total_years=sum(LORD_YEARS.values()),
        variant=variant,
        balance_policy="not_specified_in_BPHS_vv40_41",
    )

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]