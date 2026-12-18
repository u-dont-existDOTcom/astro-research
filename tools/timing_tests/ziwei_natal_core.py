"""Bounded scalar natal placement core for Zi Wei transformation targets.

Uses explicit calendar coordinates, not a Gregorian-to-lunar converter.
Matches the retained AstroHD principal-star arithmetic, with an independent
Na Yin/bureau formula from iztro's placement manual. No event interpretation.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

LeapPolicy = Literal["same", "next", "split15"]
MAIN_STARS = (
    "Zi Wei", "Tian Ji", "Tai Yang", "Wu Qu", "Tian Tong", "Lian Zhen",
    "Tian Fu", "Tai Yin", "Tan Lang", "Ju Men", "Tian Xiang", "Tian Liang",
    "Qi Sha", "Po Jun",
)
AUXILIARY_TARGETS = ("Wen Chang", "Wen Qu", "Zuo Fu", "You Bi")
TARGET_STARS = MAIN_STARS + AUXILIARY_TARGETS


def index(value: int, count: int, label: str) -> int:
    if type(value) is not int or not 0 <= value < count:
        raise ValueError(f"{label} must be an integer in 0..{count - 1}")
    return value


def validate_ganzhi(stem: int, branch: int) -> None:
    index(stem, 10, "stem")
    index(branch, 12, "branch")
    if stem % 2 != branch % 2:
        raise ValueError("stem and branch do not form a sexagenary pair")


def effective_month(signed_month: int, day: int, policy: LeapPolicy) -> int:
    """Negative month marks an intercalary month, never a negative position.

    The next arm uses the following month for the placement count, not for
    changing the actual lunar year or day. Month 12 wraps to 1.
    """
    if type(signed_month) is not int or not 1 <= abs(signed_month) <= 12:
        raise ValueError("signed lunar month must be +/-1..12")
    if type(day) is not int or not 1 <= day <= 30:
        raise ValueError("lunar day must be 1..30")
    if policy not in ("same", "next", "split15"):
        raise ValueError("unknown leap month policy")
    m = abs(signed_month)
    if signed_month < 0 and (policy == "next" or (policy == "split15" and day > 15)):
        m = m % 12 + 1
    return m


def palace_stem(year_stem: int, branch: int) -> int:
    """Five Tigers seed at Tiger, then count increasing branch order."""
    index(year_stem, 10, "year stem")
    index(branch, 12, "palace branch")
    return (2 * (year_stem % 5) + 2 + (branch - 2) % 12) % 10


def element_bureau(stem: int, branch: int) -> int:
    """Na Yin shortcut: five stem pairs and three branch pairs."""
    validate_ganzhi(stem, branch)
    element_index = (stem // 2 + (branch % 6) // 2 + 1) % 5
    return (3, 4, 2, 6, 5)[element_index]


def principal_star_branches(bureau: int, lunar_day: int) -> tuple[tuple[str, int], ...]:
    if type(bureau) is not int or not 2 <= bureau <= 6:
        raise ValueError("bureau must be an integer in 2..6")
    if type(lunar_day) is not int or not 1 <= lunar_day <= 30:
        raise ValueError("lunar day must be 1..30")
    pad = (-lunar_day) % bureau
    ziwei = (1 + (lunar_day + pad) // bureau + (-pad if pad % 2 else pad)) % 12
    tianfu = (4 - ziwei) % 12
    return tuple((name, (seed + offset) % 12)
                 for names, seed, offsets in (
                     (MAIN_STARS[:6], ziwei, (0, -1, -3, -4, -5, -8)),
                     (MAIN_STARS[6:], tianfu, (0, 1, 2, 3, 4, 5, 6, 10)),
                 ) for name, offset in zip(names, offsets))


@dataclass(frozen=True)
class NatalCore:
    year_stem: int
    year_branch: int
    signed_lunar_month: int
    lunar_day: int
    hour_branch: int
    leap_policy: LeapPolicy
    placement_month: int
    life_branch: int
    body_branch: int
    bureau: int
    palace_branches: tuple[int, ...]
    star_branches: tuple[tuple[str, int], ...]


def natal_core(year_stem: int, year_branch: int, signed_lunar_month: int,
               lunar_day: int, hour_branch: int, *, leap_policy: LeapPolicy) -> NatalCore:
    validate_ganzhi(year_stem, year_branch)
    index(hour_branch, 12, "birth hour branch")
    m = effective_month(signed_lunar_month, lunar_day, leap_policy)
    life = (1 + m - hour_branch) % 12
    body = (1 + m + hour_branch) % 12
    bureau = element_bureau(palace_stem(year_stem, life), life)
    placements = principal_star_branches(bureau, lunar_day) + (
        ("Wen Chang", (10 - hour_branch) % 12),
        ("Wen Qu", (4 + hour_branch) % 12),
        ("Zuo Fu", (3 + m) % 12),
        ("You Bi", (11 - m) % 12),
    )
    return NatalCore(year_stem, year_branch, signed_lunar_month, lunar_day,
                     hour_branch, leap_policy, m, life, body, bureau,
                     tuple((life - i) % 12 for i in range(12)), placements)
