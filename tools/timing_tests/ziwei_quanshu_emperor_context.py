"""Bounded coordinate evidence surrounding Quanshu's Emperor cross-reference.

These separate named sections of the Ming Nanyang print, juan 3, scans 80–81
do not identify the two reverse numbers. Never treat their output as the
Bamboo-limit algorithm or as a life-event, longevity or health prediction.
"""
from __future__ import annotations

from tools.timing_tests.ziwei_classical_cycles import PALACE_NAMES

SOURCE_URL = ("https://changxianyi.com/guji/ziwei/"
              "nanyang-ming-seven-volumes-20261112/juan-03/")
IMAGE_SHA256 = {
    80: "04b311cd63ec196a045366990c81bb30dc519643ff109adabb9705e97a3a6990",
    81: "60d8ec0ebfd8e0064c8d31c13adc97a1d32e92f1bdbd24aac971a0800222597b",
}

# Rat through Pig. Named actors, not automatically star coordinates.
LIFE_RULER = (
    "Tan Lang", "Ju Men", "Lu Cun", "Wen Qu", "Lian Zhen", "Wu Qu",
    "Po Jun", "Wu Qu", "Lian Zhen", "Wen Qu", "Lu Cun", "Ju Men",
)
BODY_RULER = (
    ("Huo Xing", "Ling Xing"), ("Tian Xiang",), ("Tian Liang",),
    ("Tian Tong",), ("Wen Chang",), ("Tian Ji",),
    ("Huo Xing", "Ling Xing"), ("Tian Xiang",), ("Tian Liang",),
    ("Tian Tong",), ("Wen Chang",), ("Tian Ji",),
)
# Relative functional palace names (not absolute zodiac branch indices).
MALE_STRONG = frozenset({"Wealth", "Career", "Fortune", "Travel", "Property"})
MALE_WEAK = frozenset({"Children", "Servants", "Siblings", "Parents"})
FEMALE_STRONG = frozenset({"Spouse", "Children", "Wealth", "Property", "Fortune"})


def _branch(value: int, name: str) -> None:
    if type(value) is not int or not 0 <= value < 12:
        raise ValueError(f"{name} must be an integer branch index 0..11")


def ruler_actor_diagnostics(*, life_branch: int, birth_year_branch: int) -> dict:
    """Separate Life-palace-indexed actor and birth-year-indexed Body actor(s).

    The printed Rat/Horse Body entry is a compound Fire/Bell entry; neither
    actor selection nor combined geometry is inferred. Actor branches would
    require their separately supplied placements under a named method.
    """
    _branch(life_branch, "life_branch")
    _branch(birth_year_branch, "birth_year_branch")
    return {
        "life_ruler_actor": LIFE_RULER[life_branch],
        "body_ruler_actors": BODY_RULER[birth_year_branch],
        "life_actor_branch": None,
        "body_actor_branches": None,
        "moving_ruler_rule": None,
        "emperor_reverse_numbers": None,
        "outcome": None,
    }


def functional_strength(*, gender: str, palace: str) -> str | None:
    """Recover the source's categorical strong/weak lists, not a score.

    The male clause names five strong and four weak palaces and does not
    classify the remaining three. The female clause states that all others
    are weak; do not retrospectively import that exhaustiveness into male.
    """
    if gender not in ("male", "female") or palace not in PALACE_NAMES:
        raise ValueError("recognized source gender and relative palace required")
    if gender == "female":
        return "strong" if palace in FEMALE_STRONG else "weak"
    if palace in MALE_STRONG:
        return "strong"
    if palace in MALE_WEAK:
        return "weak"
    return None


def gold_lock_ordinal_candidate(*, year_branch: int, month_ordinal: int,
                                day_ordinal: int, hour_branch: int) -> dict:
    """Four-stage natal ordinal coordinate; explicitly inclusive starts.

    The year starts on Dog at Rat and runs forward. Month moves backward,
    day forward, hour backward. Use regular effective lunar ordinals:
    month 1 and day 1 are zero movement under this named convention.
    A historical calendar/leap-month/day-boundary/clock conversion is not
    supplied by this passage; these are explicit caller-supplied labels.
    """
    _branch(year_branch, "year_branch")
    _branch(hour_branch, "hour_branch")
    if type(month_ordinal) is not int or not 1 <= month_ordinal <= 12:
        raise ValueError("month_ordinal must be in 1..12")
    if type(day_ordinal) is not int or not 1 <= day_ordinal <= 30:
        raise ValueError("day_ordinal must be in 1..30")
    y = (10 + year_branch) % 12
    m = (y - (month_ordinal - 1)) % 12
    d = (m + (day_ordinal - 1)) % 12
    h = (d - hour_branch) % 12
    return {
        "year_anchor": y, "month_anchor": m, "day_anchor": d, "hour_anchor": h,
        "counting_convention": "year_hour_zero_based_branch_month_day_one_based_inclusive",
        "source_terminal_group": ("ox_goat" if h in (1, 7) else
                                  "dragon_dog" if h in (4, 10) else None),
        "is_bamboo_algorithm": False,
        "emperor_reverse_numbers": None,
        "calendar_policy": None,
        "event_outcome": None,
        "score": None,
    }
