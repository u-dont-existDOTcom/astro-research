"""BPHS Ch.46 source-defined Nakshatra-Dasha sequence selectors.

This module calculates the source-described starting lord and the ordered
Mahadasha lord/year list for the systems whose sequence rules are sufficiently
explicit in the cited verses. It deliberately does not invent a birth-balance
formula where the cited verse does not state one.

Nakshatra indexes are zero-based in the common 27-star sequence:
Ashwini=0, Bharani=1, ... Revati=26.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


ShatabdikaYearVariant = Literal["standard_100_year", "verse_34_literal_33"]
BalancePolicy = Literal[
    "explicit_vimshottari_style_balance_but_fraction_rule_pending",
    "not_specified_in_cited_verses",
]


@dataclass(frozen=True)
class DashaLord:
    planet: str
    years: int


@dataclass(frozen=True)
class DashaSequence:
    system: str
    source_verses: str
    start_nakshatra_index: int
    end_nakshatra_index: int
    count: int
    divisor: int
    remainder: int
    starting_lord: str
    periods: tuple[DashaLord, ...]
    total_years: int
    balance_policy: BalancePolicy
    variant: str


SEQUENCES: dict[str, tuple[str, tuple[DashaLord, ...], int, int, str, BalancePolicy]] = {
    "Shodashottari": (
        "Ch.46 vv.24-26",
        (
            DashaLord("Sun", 11), DashaLord("Mars", 12),
            DashaLord("Jupiter", 13), DashaLord("Saturn", 14),
            DashaLord("Ketu", 15), DashaLord("Moon", 16),
            DashaLord("Mercury", 17), DashaLord("Venus", 18),
        ),
        7, -1, "count_from_pushya_to_birth",
        "not_specified_in_cited_verses",
    ),
    "Dwadashottari": (
        "Ch.46 vv.27-28",
        (
            DashaLord("Sun", 7), DashaLord("Jupiter", 9),
            DashaLord("Ketu", 11), DashaLord("Mercury", 13),
            DashaLord("Rahu", 15), DashaLord("Mars", 17),
            DashaLord("Saturn", 19), DashaLord("Moon", 21),
        ),
        -1, 26, "count_from_birth_to_revati",
        "not_specified_in_cited_verses",
    ),
    "Panchottari": (
        "Ch.46 vv.29-31",
        (
            DashaLord("Sun", 12), DashaLord("Mercury", 13),
            DashaLord("Saturn", 14), DashaLord("Mars", 15),
            DashaLord("Venus", 16), DashaLord("Moon", 17),
            DashaLord("Jupiter", 18),
        ),
        16, -1, "count_from_anuradha_mitra_to_birth",
        "not_specified_in_cited_verses",
    ),
    "Chaturashiti-sama": (
        "Ch.46 vv.35-36",
        (
            DashaLord("Sun", 12), DashaLord("Moon", 12),
            DashaLord("Mars", 12), DashaLord("Mercury", 12),
            DashaLord("Jupiter", 12), DashaLord("Venus", 12),
            DashaLord("Saturn", 12),
        ),
        14, -1, "count_from_swati_to_birth",
        "not_specified_in_cited_verses",
    ),
    "Dwisaptati-sama": (
        "Ch.46 vv.37-39",
        (
            DashaLord("Sun", 9), DashaLord("Moon", 9),
            DashaLord("Mars", 9), DashaLord("Mercury", 9),
            DashaLord("Jupiter", 9), DashaLord("Venus", 9),
            DashaLord("Saturn", 9), DashaLord("Rahu", 9),
        ),
        18, -1, "count_from_mula_to_birth",
        "explicit_vimshottari_style_balance_but_fraction_rule_pending",
    ),
    "Shattrimshat-sama": (
        "Ch.46 vv.42-43",
        (
            DashaLord("Moon", 1), DashaLord("Sun", 2),
            DashaLord("Jupiter", 3), DashaLord("Mars", 4),
            DashaLord("Mercury", 5), DashaLord("Saturn", 6),
            DashaLord("Venus", 7), DashaLord("Rahu", 8),
        ),
        21, -1, "count_from_shravana_to_birth",
        "not_specified_in_cited_verses",
    ),
}


def _validate_nakshatra(index: int, name: str) -> None:
    if not isinstance(index, int) or isinstance(index, bool) or index not in range(27):
        raise ValueError(f"{name} must be an integer Nakshatra index in 0..26")


def inclusive_nakshatra_count(start_index: int, end_index: int) -> int:
    """Count forward inclusively through the 27-star sequence."""
    _validate_nakshatra(start_index, "start_index")
    _validate_nakshatra(end_index, "end_index")
    return ((end_index - start_index) % 27) + 1


def _rotate_periods(
    periods: tuple[DashaLord, ...],
    starting_index: int,
) -> tuple[DashaLord, ...]:
    return periods[starting_index:] + periods[:starting_index]


def build_sequence(
    system: str,
    birth_nakshatra_index: int,
    *,
    shatabdika_variant: ShatabdikaYearVariant = "standard_100_year",
) -> DashaSequence:
    """Build a source-defined sequence for one eligible BPHS Dasha.

    Eligibility must be established separately by the Ch.46 chart conditions.
    This function does not decide eligibility and does not score life events.
    """
    _validate_nakshatra(birth_nakshatra_index, "birth_nakshatra_index")

    if system == "Shatabdika":
        if shatabdika_variant not in {"standard_100_year", "verse_34_literal_33"}:
            raise ValueError("unknown Shatabdika year variant")
        years = (
            (5, 5, 10, 10, 20, 20, 30)
            if shatabdika_variant == "standard_100_year"
            else (5, 5, 10, 10, 20, 20, 33)
        )
        periods = tuple(
            DashaLord(planet, duration)
            for planet, duration in zip(
                ("Sun", "Moon", "Venus", "Mercury", "Jupiter", "Mars", "Saturn"),
                years,
            )
        )
        count = inclusive_nakshatra_count(26, birth_nakshatra_index)
        divisor = 7
        remainder = count % divisor or divisor
        start_index = remainder - 1
        ordered = _rotate_periods(periods, start_index)
        return DashaSequence(
            system=system,
            source_verses="Ch.46 vv.32-34",
            start_nakshatra_index=26,
            end_nakshatra_index=birth_nakshatra_index,
            count=count,
            divisor=divisor,
            remainder=remainder,
            starting_lord=ordered[0].planet,
            periods=ordered,
            total_years=sum(item.years for item in periods),
            balance_policy="not_specified_in_cited_verses",
            variant=shatabdika_variant,
        )

    if system not in SEQUENCES:
        raise ValueError(
            f"{system} uses a dedicated source-variant engine; "
            "use bphs_ashtottari_dasha.py or bphs_shasthihayani_dasha.py"
        )

    source_verses, base_periods, start_index, end_index, count_rule, balance = SEQUENCES[system]
    if count_rule == "count_from_birth_to_revati":
        actual_start = birth_nakshatra_index
        actual_end = 26
    else:
        actual_start = start_index
        actual_end = birth_nakshatra_index

    count = inclusive_nakshatra_count(actual_start, actual_end)
    divisor = len(base_periods)
    remainder = count % divisor or divisor
    ordered = _rotate_periods(base_periods, remainder - 1)
    return DashaSequence(
        system=system,
        source_verses=source_verses,
        start_nakshatra_index=actual_start,
        end_nakshatra_index=actual_end,
        count=count,
        divisor=divisor,
        remainder=remainder,
        starting_lord=ordered[0].planet,
        periods=ordered,
        total_years=sum(item.years for item in base_periods),
        balance_policy=balance,
        variant="source_sequence",
    )

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]