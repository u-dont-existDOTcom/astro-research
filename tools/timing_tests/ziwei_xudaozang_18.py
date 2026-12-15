"""Coordinate-only calculations for the 1607 Xudaozang 18-Flying-Stars text.

This is a separate historical method, not the modern 14-major-star Zi Wei
engine. Ambiguous source rules remain explicit variants; this module does not
produce event outcomes or scores.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
BRANCH_INDEX = {name: i for i, name in enumerate(BRANCHES)}

YEAR_SEQUENCE_VERSE = (
    "紫微", "天虚", "天贵", "天印", "天寿", "天空",
    "红鸾", "天库", "天贯", "文昌", "天福", "天禄",
)
YEAR_SEQUENCE_PROSE = (
    "紫微", "虚", "实", "印", "寿", "空",
    "鸾", "库", "贯", "文", "福", "禄",
)
ANNUAL_SEQUENCE_A = (
    "太岁", "太阳", "丧门", "太阴", "官符", "死符",
    "岁破", "龙德", "白虎", "福星", "吊客", "病符",
)
ANNUAL_SEQUENCE_B = (
    "太岁", "太阳", "丧门", "大阴", "官符", "死符",
    "岁破", "龙德", "白虎", "福星", "吊客", "病符",
)

# Conventional 六合 pairs. The text gives 子丑 as its example but does not
# enumerate all twelve branches; this map is a separately declared convention.
LIUHE_PARTNER = {
    0: 1, 1: 0, 2: 11, 11: 2, 3: 10, 10: 3,
    4: 9, 9: 4, 5: 8, 8: 5, 6: 7, 7: 6,
}

Gender = Literal["male", "female"]
Polarity = Literal["yin", "yang"]
YearSequenceVariant = Literal["verse", "prose"]


def _branch(value: int, label: str) -> int:
    if type(value) is not int or not 0 <= value < 12:
        raise ValueError(f"{label} must be an integer branch index in 0..11")
    return value


def _month(value: int) -> int:
    if type(value) is not int or not 1 <= value <= 12:
        raise ValueError("birth_lunar_month must be an integer in 1..12")
    return value



STEMS = ("甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸")

def stem_polarity_variants(stem: int) -> dict[str, str | None]:
    """Expose the 1607 text's reversed/ambiguous stem-polarity readings.

    The NLC scan p.32 prints 甲丙戊庚王 as Yin and 乙丁己辛癸 as Yang. 王 may be
    壬; the standard Heavenly-Stem polarity table is the opposite. No default
    is selected for the timing engine.
    """
    if type(stem) is not int or not 0 <= stem < 10:
        raise ValueError("stem must be an integer in 0..9")
    name = STEMS[stem]
    source_raw = (
        "yin" if name in {"甲", "丙", "戊", "庚"}
        else "yang" if name in {"乙", "丁", "己", "辛", "癸"}
        else None
    )
    source_if_wang_is_ren = "yin" if name == "壬" else source_raw
    standard = "yang" if name in {"甲", "丙", "戊", "庚", "壬"} else "yin"
    return {
        "source_literal_raw": source_raw,
        "source_literal_if_王_is_壬": source_if_wang_is_ren,
        "conventional_standard": standard,
    }

def year_based_star_positions(
    birth_year_branch: int,
    *,
    sequence_variant: YearSequenceVariant = "verse",
) -> tuple[tuple[str, int], ...]:
    """Place the 12 year-based names from 未-as-子 to the natal year branch.

    The text says to place 紫微 at the branch reached by counting forward from
    未, then reverse-place the remaining names one per branch. The verse uses
    天贵; the prose 起紫微例 uses 实. Both arms are retained.
    """
    year = _branch(birth_year_branch, "birth_year_branch")
    if sequence_variant == "verse":
        names = YEAR_SEQUENCE_VERSE
    elif sequence_variant == "prose":
        names = YEAR_SEQUENCE_PROSE
    else:
        raise ValueError("sequence_variant must be 'verse' or 'prose'")
    ziwei_branch = (BRANCH_INDEX["未"] + year) % 12
    return tuple((name, (ziwei_branch - offset) % 12)
                 for offset, name in enumerate(names))


def month_based_star_positions(
    birth_lunar_month: int,
) -> tuple[tuple[str, int], ...]:
    """Place Tian Zhang/Yi/Mao/Ren, Tian Xing and Tian Yao by lunar month."""
    month = _month(birth_lunar_month)
    tianzhang = (BRANCH_INDEX["子"] - (month - 1)) % 12
    return (
        ("天杖", tianzhang),
        ("天异", (tianzhang - 1) % 12),
        ("毛头", (tianzhang - 2) % 12),
        ("天刃", (tianzhang - 3) % 12),
        ("天刑", (BRANCH_INDEX["酉"] + month - 1) % 12),
        ("天姚", (BRANCH_INDEX["丑"] + month - 1) % 12),
    )


def tian_ku_branch(birth_year_branch: int) -> int:
    """Return the 六合 partner branch for Tian Ku, preserving the source scope."""
    year = _branch(birth_year_branch, "birth_year_branch")
    return LIUHE_PARTNER[year]


def life_palace_branch(
    tianzhang_branch: int,
    birth_hour_branch: int,
) -> int:
    """Implement the Volume I verse's forward counting rule.

    Assign the natal double-hour label to Tian Zhang's palace, then count
    forward in both palace and hour labels until the hour label 卯 is reached.
    NLC 167 PDF p.29 states the anchor/direction/target; p.31's worked count
    places 申 at 子 and reaches 卯 at 未. The preceding 印時 glyph is printed
    as such, not silently normalized to 寅. This coordinate rule follows the
    verse and explicit count, and does not resolve raw historical clock inputs.
    """
    start = _branch(tianzhang_branch, "tianzhang_branch")
    hour = _branch(birth_hour_branch, "birth_hour_branch")
    return (start + BRANCH_INDEX["卯"] - hour) % 12


def body_palace_branch(
    tianzhang_branch: int,
    lunar_day: int,
    birth_hour_branch: int,
) -> int:
    """Return the source-composed Body-palace branch from Tian Zhang.

    One palace is counted backward per 2.5 lunar days. On days 3, 8, 13, 18,
    23 and 28, the transition occurs at 未 rather than 午. Branch indexes use
    Rat=0, Horse=6, Goat=7. This is a historical branch/ke rule, not a modern
    minute conversion.
    """
    start = _branch(tianzhang_branch, "tianzhang_branch")
    hour = _branch(birth_hour_branch, "birth_hour_branch")
    if type(lunar_day) is not int or not 1 <= lunar_day <= 30:
        raise ValueError("lunar_day must be an integer in 1..30")
    half_day_after_noon = 1 if hour >= BRANCH_INDEX["未"] else 0
    palace_steps = (2 * (lunar_day - 1) + half_day_after_noon) // 5
    return (start - palace_steps) % 12


def major_limit_branch(
    life_branch: int,
    gender: Gender,
    birth_year_polarity: Polarity,
    decade_index: int,
) -> int:
    """Place the 10-year major limit from the 1607 source's two directions.

    Yang male/Yin female: Life palace forward. Yin male/Yang female: fixed Shen
    branch backward. The caller supplies polarity explicitly because the text's
    printed ten-stem polarity list conflicts with the conventional classification.
    decade_index=0 denotes the starting palace; the age boundary is not inferred.
    """
    life = _branch(life_branch, "life_branch")
    if gender not in ("male", "female"):
        raise ValueError("gender must be 'male' or 'female'")
    if birth_year_polarity not in ("yin", "yang"):
        raise ValueError("birth_year_polarity must be 'yin' or 'yang'")
    if type(decade_index) is not int or decade_index < 0:
        raise ValueError("decade_index must be a non-negative integer")
    forward = ((gender == "male" and birth_year_polarity == "yang")
               or (gender == "female" and birth_year_polarity == "yin"))
    if forward:
        start, direction = life, 1
    else:
        start, direction = BRANCH_INDEX["申"], -1
    return (start + direction * decade_index) % 12


def small_fortune_contract(
    gender: Gender,
    birth_year_polarity: Polarity,
    life_branch: int,
    body_branch: int,
) -> dict[str, object]:
    """Return the source's 小运 rule without inventing the ambiguous second arm."""
    life = _branch(life_branch, "life_branch")
    body = _branch(body_branch, "body_branch")
    if gender not in ("male", "female"):
        raise ValueError("gender must be 'male' or 'female'")
    if birth_year_polarity not in ("yin", "yang"):
        raise ValueError("birth_year_polarity must be 'yin' or 'yang'")
    first_arm = ((gender == "male" and birth_year_polarity == "yang")
                 or (gender == "female" and birth_year_polarity == "yin"))
    if first_arm:
        return {
            "status": "SOURCE_RULE_MAPPED",
            "start_branch": BRANCH_INDEX["申"],
            "direction": -1,
            "resolution": "one palace per year",
            "life_branch": life,
            "body_branch": body,
        }
    return {
        "status": "UNRESOLVED_SOURCE_WORDING",
        "start_branch_candidates": {"Life": life, "Body": body},
        "direction": None,
        "resolution": "one palace per year",
        "raw_source_phrase": "从命宫身，数，一年一宫",
    }


def annual_star_sequence(variant: Literal["太阴", "大阴"] = "太阴") -> tuple[str, ...]:
    """Return the source's ordered annual-star names; placement anchor unresolved."""
    if variant == "太阴":
        return ANNUAL_SEQUENCE_A
    if variant == "大阴":
        return ANNUAL_SEQUENCE_B
    raise ValueError("variant must be '太阴' or '大阴'")


__all__ = [
    "BRANCHES", "BRANCH_INDEX", "YEAR_SEQUENCE_VERSE", "YEAR_SEQUENCE_PROSE",
    "ANNUAL_SEQUENCE_A", "ANNUAL_SEQUENCE_B", "year_based_star_positions",
    "month_based_star_positions", "tian_ku_branch", "life_palace_branch", "body_palace_branch",
    "major_limit_branch", "small_fortune_contract", "annual_star_sequence",
    "stem_polarity_variants",
]
