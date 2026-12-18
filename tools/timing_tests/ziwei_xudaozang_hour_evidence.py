"""Source-separated hour landmarks, ordinal ke and limit-stage evidence.

Historical text metadata only: no modern clock boundaries, absolute ages,
palace-polarity defaults, star re-placement, scoring or outcome prediction.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
Polarity = Literal["yin", "yang"]


@dataclass(frozen=True)
class SourceLocator:
    shelf_volume: int
    pdf_pages_1_based: tuple[int, ...]
    raw_lines: tuple[int, ...]


@dataclass(frozen=True)
class HourLandmarkEvidence:
    candidate_branch: str
    printed_branch_glyph: str
    landmark_anchor: str
    normalized_branch: str | None
    locator: SourceLocator


# Vol I p11, 定時刻例. The 己-shaped glyph is not silently normalized.
_LANDMARK_LOCATOR = SourceLocator(167, (11,), (81, 83, 85, 87))
_HOUR_LANDMARKS = (
    ("子", "半夜"), ("丑", "雞鳴"), ("寅", "平旦"),
    ("卯", "日出"), ("辰", "食時"), ("己", "屬中"),
    ("午", "日中"), ("未", "日側"), ("申", "晡時"),
    ("酉", "日入"), ("戌", "黃昏"), ("亥", "睡"),
)


def _hour_index(value: int) -> int:
    if type(value) is not int or not 0 <= value < 12:
        raise ValueError("hour branch must be an integer index in 0..11")
    return value


def traditional_hour_landmark_evidence(hour_branch: int) -> HourLandmarkEvidence:
    """Look up a supplied traditional branch, not a modern clock reading.

    The 巳 slot is a contextual candidate only: p11 prints 己 in 屬中己.
    """
    idx = _hour_index(hour_branch)
    glyph, label = _HOUR_LANDMARKS[idx]
    branch = BRANCHES[idx]
    return HourLandmarkEvidence(
        branch, glyph, label, branch if glyph == branch else None,
        _LANDMARK_LOCATOR,
    )


@dataclass(frozen=True)
class HourPolarityEvidence:
    branch: str
    prose_polarity: Polarity
    prose_day_night: Literal["day", "night"]
    prose_locator: SourceLocator
    selected_diagram_polarity: Polarity | None
    diagram_raw_transcription_polarity: Polarity | None
    diagram_locator: SourceLocator | None
    disagreement: bool


def historical_hour_polarity_evidence(hour_branch: int) -> HourPolarityEvidence:
    """Return Vol II p5 prose classification and a separately checked anomaly.

    The day/night grouping is a historical label, not observed sunlight.
    The diagram check is deliberately partial (巳 p16 only).
    """
    idx = _hour_index(hour_branch)
    yang = 3 <= idx <= 8
    prose: Polarity = "yang" if yang else "yin"
    diagram: Polarity | None = "yin" if idx == 5 else None
    return HourPolarityEvidence(
        BRANCHES[idx], prose, "day" if yang else "night",
        SourceLocator(168, (5,), (1493, 1495)),
        diagram, "yang" if diagram else None,
        SourceLocator(168, (16,), (1707,)) if diagram else None,
        diagram is not None and diagram != prose,
    )


@dataclass(frozen=True)
class OrdinalKeEvidence:
    ordinal: int
    witness_group: Literal["first_four", "later_through_eight"]
    locator: SourceLocator


def ordinal_ke_evidence(ordinal: int) -> OrdinalKeEvidence:
    """Return only Vol II pp3–4 numbered-ke grouping.

    The text names 初一二三四刻 and 下四刻至八刻. Neither the
    number of modern minutes nor a complete day partition is implied.
    """
    if type(ordinal) is not int or not 1 <= ordinal <= 8:
        raise ValueError("ordinal must be an integer in 1..8 for this witness")
    return OrdinalKeEvidence(
        ordinal, "first_four" if ordinal <= 4 else "later_through_eight",
        SourceLocator(168, (3, 4), (1491,)),
    )


@dataclass(frozen=True)
class KeCountWitness:
    count: int
    count_scope: str
    short_anchor: str
    locator: SourceLocator


# Distinct scopes; no uniform partition or conversion is assumed.
KE_COUNT_WITNESSES = (
    KeCountWitness(8, "numbered-ke passage; not a day total",
                   "下四刻至八刻", SourceLocator(168, (3, 4), (1491,))),
    KeCountWitness(100, "twelve traditional double-hours",
                   "十二時中分為百刻", SourceLocator(168, (12,), (1621,))),
)


@dataclass(frozen=True)
class LimitStageEvidence:
    stage: str
    short_anchor: str
    source_context: str
    locator: SourceLocator


LIMIT_STAGE_EVIDENCE = (
    LimitStageEvidence(
        "initial_limit", "初限", "At-birth 紫紅貴 at Body/Life",
        SourceLocator(168, (23,), (1767,))),
    LimitStageEvidence(
        "initial_limit", "初限未能成", "天貴 natal 卯 branch verse",
        SourceLocator(168, (42,), (2017, 2019))),
    LimitStageEvidence(
        "middle_limit", "中限", "天刃 natal 辰 branch verse",
        SourceLocator(169, (41,), (2815, 2817))),
    LimitStageEvidence(
        "late_life", "晚年", "天貴 natal 卯 verse; not a numbered limit",
        SourceLocator(168, (42,), (2017, 2019))),
    LimitStageEvidence(
        "limit_entry", "限初交", "Named stage distinguished from 臨限",
        SourceLocator(168, (24, 25), (1771,))),
    LimitStageEvidence(
        "at_limit", "臨限", "Separate named stage; no elapsed-year threshold",
        SourceLocator(168, (24, 25), (1771,))),
    LimitStageEvidence(
        "near_major_limit_end", "大限將欲盡",
        "虛哭本宮 / 刑刃 and annual contact qualifiers in verse",
        SourceLocator(167, (45,), (361, 363))),
    LimitStageEvidence(
        "limit_throughness", "限若通",
        "Limit condition separately qualifies annual adverse encounter",
        SourceLocator(167, (44,), (351, 353, 355))),
)


def limit_stage_evidence(stage: str) -> tuple[LimitStageEvidence, ...]:
    """Return selected attestations, never compute ages or stage boundaries."""
    if not isinstance(stage, str):
        raise ValueError("stage must name an attested source stage")
    rows = tuple(row for row in LIMIT_STAGE_EVIDENCE if row.stage == stage)
    if not rows:
        raise ValueError("unknown source stage")
    return rows
