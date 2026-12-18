"""1607 Xudaozang numbered functional-house headings and qualitative groups.

Source evidence is kept separate from hypothetical spatial assignment. These
are not modern Zi Wei house assignments, timing, weights or predictions.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
Direction = Literal["forward_consecutive", "reverse_consecutive"]


@dataclass(frozen=True)
class SourceLocator:
    shelf_volume: int
    pdf_pages_1_based: tuple[int, ...]
    raw_lines: tuple[int, ...]


@dataclass(frozen=True)
class FunctionalHouseEvidence:
    number: int
    house: str                 # simplified canonical lookup key
    heading: str               # scan reading, not a modern name substitution
    raw_heading: str           # pinned transcription as printed there
    locator: SourceLocator


_HOUSE_ROWS = (
    (1, "命宫", "一命宮", "－命宮", 45, 367),
    (2, "财帛", "二財帛宮", "二財帛宮", 49, 423),
    (3, "兄弟", "三兄弟宮", "三兄弟宮", 53, 495),
    (4, "田宅", "四田宅宮", "四田宅宮", 56, 557),
    (5, "男女", "五男女宮", "五男女宮", 57, 573),
    (6, "奴仆", "六奴僕宮", "六奴仆宮", 59, 607),
    (7, "妻妾", "七妻妾宮", "七妻妾宮", 60, 623),
    (8, "疾厄", "八疾厄宮", "八疾厄宮", 62, 647),
    (9, "迁移", "九遷移宮", "九遷移宮", 64, 683),
    (10, "官禄", "十官祿宮", "十官祿宮", 66, 701),
    (11, "福德", "十一福德宮", "十一福德宮", 67, 725),
    (12, "相貌", "十二相貌宮", "十二相貌宮", 68, 745),
)

FUNCTIONAL_HOUSE_EVIDENCE = tuple(
    FunctionalHouseEvidence(number, house, heading, raw, SourceLocator(167, (page,), (line,)))
    for number, house, heading, raw, page, line in _HOUSE_ROWS
)


@dataclass(frozen=True)
class HouseStrengthGroupEvidence:
    heading: str
    category: str
    member_house_numbers: tuple[int, ...]
    source_label: str
    locator: SourceLocator


# Vol I pp41–42, raw 317–323. The second heading actually says 五強宮
# although every listed house receives a weak/less adverse qualifier.
# Preserve the headings and descriptive labels without assigning numeric weights.
HOUSE_STRENGTH_GROUPS = (
    HouseStrengthGroupEvidence("七強宮", "high_strong", (1, 4, 7, 10), "高強",
                               SourceLocator(167, (41,), (317, 319))),
    HouseStrengthGroupEvidence("七強宮", "next_strong", (5, 11), "次強",
                               SourceLocator(167, (41,), (317, 319))),
    HouseStrengthGroupEvidence("七強宮", "near_strong", (2,), "近強",
                               SourceLocator(167, (41,), (317, 319))),
    HouseStrengthGroupEvidence("五強宮", "adverse_weak_and_sunken", (12, 6), "惡弱又陷之地",
                               SourceLocator(167, (41,), (321, 323))),
    HouseStrengthGroupEvidence("五強宮", "half_sunken_idle", (3,), "半陷宮又為閑極宮",
                               SourceLocator(167, (41, 42), (321, 323))),
    HouseStrengthGroupEvidence("五強宮", "next_adverse", (8, 9), "次惡",
                               SourceLocator(167, (42,), (321, 323))),
)


@dataclass(frozen=True)
class HouseRelationWitness:
    heading: str
    short_anchor: str
    named_house_numbers: tuple[int, ...]
    locator: SourceLocator


# The p44 verse names the 5th and 9th houses with 三合, but does not
# unambiguously identify a third named term. Its other descriptive words are
# not silently merged with the pp41–42 classification.
HOUSE_TRINE_WITNESS = HouseRelationWitness(
    "精粹限歌斷", "男女遷合三合方", (5, 9), SourceLocator(167, (44,), (341,))
)
ANGULAR_HOUSE_WITNESS = HouseRelationWitness(
    "四正", "田宅、妻妾、官祿、命宮", (4, 7, 10, 1),
    SourceLocator(168, (27,), (1805, 1807, 1809, 1811)),
)


def functional_house_evidence(house_number: int) -> FunctionalHouseEvidence:
    if type(house_number) is not int or not 1 <= house_number <= 12:
        raise ValueError("house number must be an integer in 1..12")
    return FUNCTIONAL_HOUSE_EVIDENCE[house_number - 1]


def functional_house_candidate(life_branch: int, direction: Direction) -> dict[str, int]:
    """Map the twelve numbered headings assuming consecutive branch positions.

    Direction is an explicit caller choice, not a selected historical rule.
    """
    if type(life_branch) is not int or not 0 <= life_branch < 12:
        raise ValueError("life_branch must be an integer branch index in 0..11")
    if direction not in ("forward_consecutive", "reverse_consecutive"):
        raise ValueError("direction must be forward_consecutive or reverse_consecutive")
    sign = 1 if direction == "forward_consecutive" else -1
    return {
        row.house: (life_branch + sign * (row.number - 1)) % 12
        for row in FUNCTIONAL_HOUSE_EVIDENCE
    }


def functional_house_geometry_candidates(life_branch: int) -> dict[str, object]:
    """Expose both coordinate hypotheses and groups, not a direction default.

    The Life/Children/Movement group of three is a geometric consequence
    of the consecutive-house assumption, not an unambiguous textual triad.
    """
    maps = {
        direction: functional_house_candidate(life_branch, direction)
        for direction in ("forward_consecutive", "reverse_consecutive")
    }
    groups = {
        direction: {
            "source_named_angular_branches": tuple(sorted(
                branches[functional_house_evidence(num).house]
                for num in ANGULAR_HOUSE_WITNESS.named_house_numbers
            )),
            "source_named_trine_pair_branches": tuple(sorted(
                branches[functional_house_evidence(num).house]
                for num in HOUSE_TRINE_WITNESS.named_house_numbers
            )),
            "candidate_trine_completion_branches": tuple(sorted(
                [life_branch] + [
                    branches[functional_house_evidence(num).house]
                    for num in HOUSE_TRINE_WITNESS.named_house_numbers
                ]
            )),
            "source_qualitative_group_branches": {
                group.category: tuple(sorted(
                    branches[functional_house_evidence(num).house]
                    for num in group.member_house_numbers
                )) for group in HOUSE_STRENGTH_GROUPS
            },
        } for direction, branches in maps.items()
    }
    return {
        "status": "SOURCE_NUMBERED_HOUSES_CONSECUTIVE_BRANCH_HYPOTHESES",
        "branch_map_candidates": maps,
        "group_candidates": groups,
        "source_house_direction": None,
        "source_consecutiveness_attested": False,
        "source_named_trine_completion": None,
        "prediction_default": None,
        "numeric_strength_weights": None,
    }
