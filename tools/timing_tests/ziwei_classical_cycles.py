"""Source-based Zi Wei Dou Shu decade/minor-limit/Tai Sui cycle indexing.

This module keeps the two coordinate systems distinct:
- palace indexes follow the twelve natal-palace order, anchored at Life;
- branch indexes follow Rat=0 through Pig=11.

A natal palace-to-branch map is required to compare decade, minor-limit and
annual Tai Sui positions. This avoids treating a branch index as though it
were automatically a natal-palace index.

The module calculates period positions only. It does not calculate stars,
brightness, transformations, aspects, palace strength or event predictions.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

Gender = Literal["male", "female"]
Polarity = Literal["yin", "yang"]
DecadeStartVariant = Literal["classical_adjacent_palace", "suanqiu_ziwei_chart_0_1_0", "jielan_edited_life_start"]
DecadeProgression = Literal["branch_order", "legacy_palace_index"]

# Branch indexes: Rat=0, Ox=1, Tiger=2, Rabbit=3, Dragon=4, Snake=5,
# Horse=6, Goat=7, Monkey=8, Rooster=9, Dog=10, Pig=11.
BRANCH_NAMES = (
    "Rat", "Ox", "Tiger", "Rabbit", "Dragon", "Snake",
    "Horse", "Goat", "Monkey", "Rooster", "Dog", "Pig",
)

# Palace indexes are relative to the natal Life Palace and follow the
# traditional twelve-palace order in the source.
PALACE_NAMES = (
    "Life", "Siblings", "Spouse", "Children", "Wealth", "Health",
    "Travel", "Servants", "Career", "Property", "Fortune", "Parents",
)

# Birth-year branch trines -> starting branch for Minor Limit (Xiao Xian).
MINOR_START_BY_BIRTH_BRANCH_GROUP = {
    2: 4, 6: 4, 10: 4,   # Tiger/Horse/Dog -> Dragon
    8: 10, 0: 10, 4: 10, # Monkey/Rat/Dragon -> Dog
    5: 7, 9: 7, 1: 7,   # Snake/Rooster/Ox -> Goat
    11: 1, 3: 1, 7: 1,  # Pig/Rabbit/Goat -> Ox
}


@dataclass(frozen=True)
class ZiWeiCycleInput:
    # Branch occupied by each palace in PALACE_NAMES order; all 12 branches
    # must occur exactly once.
    natal_palace_branches: tuple[int, ...]
    gender: Gender
    birth_year_polarity: Polarity
    five_element_bureau: int
    birth_year_branch: int
    current_nominal_age: int
    current_year_branch: int
    decade_start_variant: DecadeStartVariant = "classical_adjacent_palace"
    decade_progression: DecadeProgression = "branch_order"


@dataclass(frozen=True)
class ZiWeiCycleOutput:
    decade_start_palace_index: int
    decade_direction: int
    decade_index: int | None
    decade_palace_index: int | None
    decade_palace_branch: int | None
    years_into_decade: int | None
    dipper_phase: Literal["first_five_years", "last_five_years"] | None
    minor_start_branch: int
    minor_direction: int
    minor_branch: int
    minor_palace_index: int
    tai_sui_branch: int
    tai_sui_palace_index: int
    decade_minor_same_palace: bool | None
    decade_tai_sui_same_palace: bool | None
    minor_tai_sui_same_palace: bool
    decade_start_variant: DecadeStartVariant
    decade_progression: DecadeProgression


def decade_start_and_direction(
    gender: Gender,
    birth_year_polarity: Polarity,
    variant: DecadeStartVariant = "classical_adjacent_palace",
) -> tuple[int, int]:
    """Return (first decade palace index, branch-count direction)."""
    if gender not in {"male", "female"} or birth_year_polarity not in {"yin", "yang"}:
        raise ValueError("invalid gender or year polarity")
    forward = (
        (gender == "male" and birth_year_polarity == "yang")
        or (gender == "female" and birth_year_polarity == "yin")
    )
    direction = 1 if forward else -1
    if variant == "classical_adjacent_palace":
        # Life=0, Siblings=1, ..., Parents=11.
        start = 11 if forward else 1
    elif variant in {"suanqiu_ziwei_chart_0_1_0", "jielan_edited_life_start"}:
        # Independent provenance arms with equal start arithmetic: modern package
        # and edited Jielan Vol I (五), #zwjl-6-45..47 (1581 collation pending).
        start = 0
    else:
        raise ValueError("unknown decade start variant")
    return start, direction


def minor_start_and_direction(
    birth_year_branch: int,
    gender: Gender,
) -> tuple[int, int]:
    """Return the source-defined Minor Limit start branch and direction."""
    if not isinstance(birth_year_branch, int) or isinstance(birth_year_branch, bool) or birth_year_branch not in range(12):
        raise ValueError("birth_year_branch must be an integer in 0..11")
    if gender not in {"male", "female"}:
        raise ValueError("gender must be male or female")
    start = MINOR_START_BY_BIRTH_BRANCH_GROUP[birth_year_branch]
    direction = 1 if gender == "male" else -1
    return start, direction


def _validate(data: ZiWeiCycleInput) -> None:
    if len(data.natal_palace_branches) != 12:
        raise ValueError("natal_palace_branches must contain 12 branch indexes")
    if any(
        not isinstance(branch, int) or isinstance(branch, bool) or branch not in range(12)
        for branch in data.natal_palace_branches
    ):
        raise ValueError("each natal palace branch must be an integer in 0..11")
    if len(set(data.natal_palace_branches)) != 12:
        raise ValueError("natal_palace_branches must be a permutation of 0..11")
    if (
        not isinstance(data.birth_year_branch, int)
        or isinstance(data.birth_year_branch, bool)
        or data.birth_year_branch not in range(12)
    ):
        raise ValueError("birth_year_branch must be an integer in 0..11")
    if (
        not isinstance(data.current_year_branch, int)
        or isinstance(data.current_year_branch, bool)
        or data.current_year_branch not in range(12)
    ):
        raise ValueError("current_year_branch must be an integer in 0..11")
    if data.five_element_bureau not in {2, 3, 4, 5, 6}:
        raise ValueError("five_element_bureau must be 2..6")
    if (
        not isinstance(data.current_nominal_age, int)
        or isinstance(data.current_nominal_age, bool)
        or data.current_nominal_age < 1
    ):
        raise ValueError("current_nominal_age must be an integer >= 1")
    if data.gender not in {"male", "female"}:
        raise ValueError("gender must be male or female")
    if data.birth_year_polarity not in {"yin", "yang"}:
        raise ValueError("birth_year_polarity must be yin or yang")
    if data.decade_start_variant not in {
        "classical_adjacent_palace", "suanqiu_ziwei_chart_0_1_0", "jielan_edited_life_start"
    }:
        raise ValueError("unknown decade_start_variant")
    if data.decade_progression not in {"branch_order", "legacy_palace_index"}:
        raise ValueError("unknown decade progression")
    if data.decade_start_variant == "jielan_edited_life_start" and data.decade_progression != "branch_order":
        raise ValueError("edited Jielan example specifies branch-order progression")


def calculate_cycles(data: ZiWeiCycleInput) -> ZiWeiCycleOutput:
    """Calculate current decade, minor-limit and annual Tai Sui positions.

    Age is traditional nominal age (xusui): age one at birth, incremented at
    the traditional year boundary. It is not completed Western age.
    """
    _validate(data)
    branch_to_palace = {
        branch: palace_index
        for palace_index, branch in enumerate(data.natal_palace_branches)
    }

    decade_start, decade_direction = decade_start_and_direction(
        data.gender,
        data.birth_year_polarity,
        data.decade_start_variant,
    )
    # The Five Elements Bureau number supplies the first nominal age of the
    # major decade. The classical text's palace-start formula is separate.
    if data.current_nominal_age < data.five_element_bureau:
        decade_index = None
        decade_palace_index = None
        decade_palace_branch = None
        years_into_decade = None
        dipper_phase = None
    else:
        elapsed = data.current_nominal_age - data.five_element_bureau
        decade_index = elapsed // 10
        if data.decade_progression == "branch_order":
            # Source forward/reverse are Earthly Branch counts. Normal
            # Life/Siblings/... palace order runs in the opposite direction.
            start_branch = data.natal_palace_branches[decade_start]
            decade_palace_branch = (start_branch + decade_direction * decade_index) % 12
            decade_palace_index = branch_to_palace[decade_palace_branch]
        else:
            # Preserve pre-2026-12-10 arithmetic only for reproduction.
            decade_palace_index = (decade_start + decade_direction * decade_index) % 12
            decade_palace_branch = data.natal_palace_branches[decade_palace_index]
        years_into_decade = elapsed % 10
        dipper_phase = (
            "first_five_years" if years_into_decade < 5 else "last_five_years"
        )

    minor_start_branch, minor_direction = minor_start_and_direction(
        data.birth_year_branch, data.gender
    )
    minor_branch = (
        minor_start_branch + minor_direction * (data.current_nominal_age - 1)
    ) % 12
    minor_palace_index = branch_to_palace[minor_branch]

    tai_sui_branch = data.current_year_branch
    tai_sui_palace_index = branch_to_palace[tai_sui_branch]

    return ZiWeiCycleOutput(
        decade_start_palace_index=decade_start,
        decade_direction=decade_direction,
        decade_index=decade_index,
        decade_palace_index=decade_palace_index,
        decade_palace_branch=decade_palace_branch,
        years_into_decade=years_into_decade,
        dipper_phase=dipper_phase,
        minor_start_branch=minor_start_branch,
        minor_direction=minor_direction,
        minor_branch=minor_branch,
        minor_palace_index=minor_palace_index,
        tai_sui_branch=tai_sui_branch,
        tai_sui_palace_index=tai_sui_palace_index,
        decade_minor_same_palace=(
            None if decade_palace_index is None
            else decade_palace_index == minor_palace_index
        ),
        decade_tai_sui_same_palace=(
            None if decade_palace_index is None
            else decade_palace_index == tai_sui_palace_index
        ),
        minor_tai_sui_same_palace=minor_palace_index == tai_sui_palace_index,
        decade_start_variant=data.decade_start_variant,
        decade_progression=data.decade_progression,
    )
