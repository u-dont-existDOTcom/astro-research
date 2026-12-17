"""Literal birth-year/period branch comparisons from three digital Quanshu witnesses.

No period construction, star contact, combination logic, outcome or score.
The supplied coordinate names intentionally distinguish 歲限, 限 and 年.
"""
from __future__ import annotations

BRANCHES = tuple("子丑寅卯辰巳午未申酉戌亥")
WITNESSES = {
    "wikisource_vol3": {
        "url": "https://zh.wikisource.org/zh-hant/紫微斗數全書/卷三",
        "locator": "論大小限星辰過十二宮遇十二支所忌訣; lines 301–310 at retrieval",
        "wei_targets": "酉戌",
        "wei_mnemonic": "豬雞",
        "closing_avoid": "蛇",
        "yin_mao_raw": "巳亥",
    },
    "shidian_vol5": {
        "url": "https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm",
        "locator": "論大小限星辰過十二宮遇十二夫人所忌訣; lines 82–102 at retrieval",
        "wei_targets": "酉亥",
        "wei_mnemonic": "豬雞",
        "closing_avoid": "陀",
        "yin_mao_raw": "己亥",
    },
    "nanyang_vol5": {
        "url": "https://www.chenshupaipan.com/books/1/3287.html",
        "locator": "Vol. V, 論（五）, section 52, original-text line 6",
        "wei_targets": "酉亥",
        "wei_mnemonic": "猪鷄",
        "closing_avoid": "陀",
        "yin_mao_raw": "己亥",
        "witness_relationship": "labelled Nanyang Hall; near-identical displayed prose to Shidian; independence unestablished",
    },
}

# Each tuple is a separate clause atom, not a compound trigger or event rule.
_COMMON = {
    "子": (("sui_limit_branch", "寅申", "子命"),),
    "丑": (("sui_limit_branch", "丑午", "丑午生人"),),
    "寅": (("sui_limit_branch", "巳亥", "寅卯之人"),),
    "卯": (("sui_limit_branch", "巳亥", "寅卯之人"),),
    "辰": (("annual_year_branch", "辰", "辰生人"),
          ("limit_branch", "辰", "天羅"),
          ("limit_branch", "戌", "地網")),
    "巳": (("annual_year_branch", "巳", "巳生人"),
          ("limit_branch", "巳", "巳限")),
    "午": (("sui_limit_branch", "丑午", "丑午生人"),),
    "未": (),
    "申": (("annual_year_branch", "寅", "寅年沖"),),
    "酉": (("limit_branch", "卯", "卯宮限"),
          ("annual_year_branch", "卯", "卯年歲君")),
    "戌": (("sui_limit_branch", "戌", "地網"),
          ("sui_limit_branch", "辰", "天羅")),
    "亥": (),
}

_UNRESOLVED = {
    "子": ("子午歲限相衝: opposition referent/coordinate relation",),
    "丑": ("七殺 encounter: star layer/contact",),
    "寅": ("卯酉寅申相衝: opposition referent/coordinate relation",),
    "卯": ("卯酉寅申相衝: opposition referent/coordinate relation",),
    "辰": (),
    "巳": (),
    "午": ("七殺 encounter: star layer/contact",),
    "未": ("擎羊 in 四墓宮: star layer and exact palace interpretation",),
    "申": ("火鈴 encounter: star layer/contact and combination",),
    "酉": ("羊陀歲限 encounter: star layer/contact and combination",),
    "戌": ("羊陀 encounter: star layer/contact and combination",
          "closing verse: edition-specific avoid token; axis not specified"),
    "亥": ("羊陀 encounter: star layer/contact and combination",
          "closing verse: edition-specific avoid token; axis not specified"),
}


def _branch(value: int, name: str) -> str:
    if type(value) is not int or not 0 <= value < 12:
        raise ValueError(f"{name} must be an integer branch index 0..11")
    return BRANCHES[value]


def compare_birth_branch_taboos(
    birth_branch: int, *, witness: str,
    sui_limit_branch: int | None = None,
    limit_branch: int | None = None,
    annual_year_branch: int | None = None,
) -> dict:
    """Return individual clause comparisons, requiring explicit source and axes.

    None for a comparison means that the named coordinate was not supplied.
    A false match is not an absence of adverse outcome or even of other clauses.
    Generic 限 is not assigned to major/minor; 歲限 cannot be substituted
    from 年 or 限. The historical birth-year convention is external.
    """
    birth = _branch(birth_branch, "birth_branch")
    if not isinstance(witness, str) or witness not in WITNESSES:
        raise ValueError("explicit recognized witness is required")
    edition = WITNESSES[witness]
    supplied = {name: None if value is None else _branch(value, name)
                for name, value in {
                    "sui_limit_branch": sui_limit_branch,
                    "limit_branch": limit_branch,
                    "annual_year_branch": annual_year_branch,
                }.items()}
    atoms = _COMMON[birth]
    if birth == "未":
        atoms = (("sui_limit_branch", edition["wei_targets"], "未生人"),)
    comparisons = []
    for axis, targets, anchor in atoms:
        observed = supplied[axis]
        comparisons.append({
            "axis": axis,
            "targets": tuple(targets),
            "anchor": anchor,
            "observed": observed,
            "match": None if observed is None else observed in targets,
            "normalization": (
                "己 interpreted contextually as 巳; retain diplomatic form"
                if birth in "寅卯" and witness in {"shidian_vol5", "nanyang_vol5"} else
                "contextual branch normalization in 巳/辰 passage; inspect raw glyphs"
                if birth in "辰巳" and witness in {"shidian_vol5", "nanyang_vol5"} else
                "literal branch tokens"
            ),
        })
    return {
        "birth_branch": birth, "witness": witness,
        "source": dict(edition), "supplied_coordinates": supplied,
        "comparisons": comparisons,
        "unresolved": _UNRESOLVED[birth],
        "coverage": "PARTIAL_COORDINATE_ATOMS" if comparisons else "NO_ADMITTED_COORDINATE_ATOM",
        "scoring_status": "NOT_ADMITTED",
        "event_outcome": None, "score": None,
    }


__all__ = ["BRANCHES", "WITNESSES", "compare_birth_branch_taboos"]
