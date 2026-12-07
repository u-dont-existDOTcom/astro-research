"""Source-based Zi Wei Dou Shu decade/minor-limit/Tai Sui cycle indexing.

This module implements cycle indexes only. It does not calculate stars,
brightness, transformations, aspects, palace strength or event predictions.
Classical and modern decade-start conventions are explicit variants.
The minor-limit age-one index is also explicit because the source passage
does not fully settle that boundary in the transcription reviewed.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

Gender = Literal["male", "female"]
Polarity = Literal["yin", "yang"]
DecadeStartVariant = Literal["classical_adjacent_palace", "suanqiu_ziwei_chart_0_1_0"]
MinorAgeVariant = Literal["age_one_at_start", "age_zero_at_start"]

# Branch indexes: Rat=0, Ox=1, Tiger=2, Rabbit=3, Dragon=4, Snake=5,
# Horse=6, Goat=7, Monkey=8, Rooster=9, Dog=10, Pig=11.
MINOR_START_BY_BIRTH_BRANCH_GROUP = {
    2: 4, 6: 4, 10: 4,   # Tiger/Horse/Dog -> Dragon
    8: 10, 0: 10, 4: 10, # Monkey/Rat/Dragon -> Dog
    5: 7, 9: 7, 1: 7,   # Snake/Rooster/Ox -> Goat
    11: 1, 3: 1, 7: 1,  # Pig/Rabbit/Goat -> Ox
}


@dataclass(frozen=True)
class ZiWeiCycleInput:
    life_palace: int
    gender: Gender
    birth_year_polarity: Polarity
    five_element_bureau: int
    birth_year_branch: int
    current_age: int
    current_year_branch: int
    decade_start_variant: DecadeStartVariant = "classical_adjacent_palace"
    minor_age_variant: MinorAgeVariant = "age_one_at_start"


@dataclass(frozen=True)
class ZiWeiCycleOutput:
    decade_start_palace: int
    decade_direction: int
    decade_index: int | None
    decade_palace: int | None
    years_into_decade: int | None
    dipper_phase: Literal["first_five_years", "last_five_years"] | None
    minor_start_palace: int
    minor_direction: int
    minor_palace: int
    tai_sui_palace: int
    decade_start_variant: DecadeStartVariant
    minor_age_variant: MinorAgeVariant


def _validate(data: ZiWeiCycleInput) -> None:
    if not 0 <= data.life_palace < 12:
        raise ValueError("life_palace must be in 0..11")
    if not 0 <= data.birth_year_branch < 12:
        raise ValueError("birth_year_branch must be in 0..11")
    if not 0 <= data.current_year_branch < 12:
        raise ValueError("current_year_branch must be in 0..11")
    if data.five_element_bureau not in {2, 3, 4, 5, 6}:
        raise ValueError("five_element_bureau must be 2..6")
    if data.current_age < 0:
        raise ValueError("current_age must be non-negative")
    if data.gender not in {"male", "female"}:
        raise ValueError("gender must be male or female")
    if data.birth_year_polarity not in {"yin", "yang"}:
        raise ValueError("birth_year_polarity must be yin or yang")
    if data.decade_start_variant not in {
        "classical_adjacent_palace", "suanqiu_ziwei_chart_0_1_0"
    }:
        raise ValueError("unknown decade_start_variant")
    if data.minor_age_variant not in {"age_one_at_start", "age_zero_at_start"}:
        raise ValueError("unknown minor_age_variant")


def decade_start_and_direction(
    life_palace: int,
    gender: Gender,
    birth_year_polarity: Polarity,
    variant: DecadeStartVariant = "classical_adjacent_palace",
) -> tuple[int, int]:
    """Return (first decade palace, direction) using a named source variant."""
    if not 0 <= life_palace < 12:
        raise ValueError("life_palace must be in 0..11")
    if gender not in {"male", "female"} or birth_year_polarity not in {"yin", "yang"}:
        raise ValueError("invalid gender or year polarity")
    # Yang male and Yin female move forward; Yin male and Yang female reverse.
    forward = (
        (gender == "male" and birth_year_polarity == "yang")
        or (gender == "female" and birth_year_polarity == "yin")
    )
    direction = 1 if forward else -1
    if variant == "classical_adjacent_palace":
        start = (life_palace - 1) % 12 if forward else (life_palace + 1) % 12
    elif variant == "suanqiu_ziwei_chart_0_1_0":
        start = life_palace
    else:
        raise ValueError("unknown decade start variant")
    return start, direction


def minor_start_and_direction(
    birth_year_branch: int,
    gender: Gender,
) -> tuple[int, int]:
    """Return the classical minor-limit starting palace and gender direction."""
    if birth_year_branch not in range(12):
        raise ValueError("birth_year_branch must be in 0..11")
    if gender not in {"male", "female"}:
        raise ValueError("gender must be male or female")
    start = MINOR_START_BY_BIRTH_BRANCH_GROUP[birth_year_branch]
    direction = 1 if gender == "male" else -1
    return start, direction


def calculate_cycles(data: ZiWeiCycleInput) -> ZiWeiCycleOutput:
    """Calculate current decade, minor-limit and annual Tai Sui palace indexes."""
    _validate(data)

    decade_start, decade_direction = decade_start_and_direction(
        data.life_palace,
        data.gender,
        data.birth_year_polarity,
        data.decade_start_variant,
    )
    if data.current_age < data.five_element_bureau:
        decade_index = None
        decade_palace = None
        years_into_decade = None
        dipper_phase = None
    else:
        elapsed = data.current_age - data.five_element_bureau
        decade_index = elapsed // 10
        decade_palace = (decade_start + decade_direction * decade_index) % 12
        years_into_decade = elapsed % 10
        dipper_phase = (
            "first_five_years" if years_into_decade < 5 else "last_five_years"
        )

    minor_start, minor_direction = minor_start_and_direction(
        data.birth_year_branch, data.gender
    )
    if data.minor_age_variant == "age_one_at_start":
        minor_offset = max(0, data.current_age - 1)
    else:
        minor_offset = data.current_age
    minor_palace = (minor_start + minor_direction * minor_offset) % 12

    return ZiWeiCycleOutput(
        decade_start_palace=decade_start,
        decade_direction=decade_direction,
        decade_index=decade_index,
        decade_palace=decade_palace,
        years_into_decade=years_into_decade,
        dipper_phase=dipper_phase,
        minor_start_palace=minor_start,
        minor_direction=minor_direction,
        minor_palace=minor_palace,
        tai_sui_palace=data.current_year_branch,
        decade_start_variant=data.decade_start_variant,
        minor_age_variant=data.minor_age_variant,
    )
