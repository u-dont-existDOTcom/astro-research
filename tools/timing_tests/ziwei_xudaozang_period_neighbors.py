"""Bounded coordinates and polarity diagnostics from the 1607 primary scan.

The source's adjacent-palace clauses are deliberately kept separate from
complete star placements or timing cycles. No default orientation, term
binding, calendar placement, palace parity, or prediction is supplied.
"""
from __future__ import annotations

from collections import Counter
from typing import Literal

from tools.timing_tests.ziwei_xudaozang_18 import BRANCH_INDEX
from tools.timing_tests.ziwei_xudaozang_hour_evidence import (
    SourceLocator, historical_hour_polarity_evidence,
)

Tri = bool | None
Polarity = Literal["yin", "yang"]

_NEIGHBOR_LOCATOR = SourceLocator(167, (110, 111), (1475,))
_MONTH_LOCATOR = SourceLocator(167, (111,), (1475,))
_POLARITY_LOCATOR = SourceLocator(168, (5,), (1493, 1495))

# The fourth and tenth labels are both 羊. The eighth is 豬 in the image,
# not 堵 in the digital witness. No silent repair/reordering.
PRINTED_MONTH_ANIMAL_LABELS = (
    "雞", "蛇", "馬", "羊", "虎", "兔",
    "龍", "豬", "犬", "羊", "猴", "鼠",
)
# Explicit comparison convention, not an attested rule connecting the
# source's month-list wording to any particular actor or period.
CONVENTIONAL_BRANCH_ANIMALS = (
    "鼠", "牛", "虎", "兔", "龍", "蛇",
    "馬", "羊", "猴", "雞", "犬", "豬",
)


def _branch_or_none(value: int | None) -> int | None:
    if value is not None and (type(value) is not int or not 0 <= value < 12):
        raise ValueError("branch must be an integer index in 0..11 or None")
    return value


def _neighbors(anchor: int | None, relation: Literal["front", "back"]) -> dict[str, int | None]:
    """Both readings of 前/後, independent of star layout direction."""
    offset = 1 if relation == "front" else -1
    return {
        "front_in_increasing_branch_order": None if anchor is None else (anchor + offset) % 12,
        "front_in_decreasing_branch_order": None if anchor is None else (anchor - offset) % 12,
    }


def period_neighbor_candidates(
    *, tai_sui_branch: int | None, body_branch: int | None,
) -> dict[str, object]:
    """Identify candidate coordinates for *relative phrases*, not named stars.

    Tai Sui and Body are explicit caller inputs. The 申 phrase is conditional
    on reading the printed character as a branch reference. The roles of
    小哭, 輔甫 and 三日, and any common 前/後 orientation, are unresolved.
    """
    tai_sui = _branch_or_none(tai_sui_branch)
    body = _branch_or_none(body_branch)
    return {
        "locator": _NEIGHBOR_LOCATOR,
        "tai_sui_front_phrase": {
            "anchor": tai_sui, "text": "流年太歲前一宮",
            "coordinate_candidates": _neighbors(tai_sui, "front"),
        },
        "literal_shen_front_phrase": {
            "anchor": BRANCH_INDEX["申"], "text": "申前一宮為輔甫",
            "coordinate_candidates": _neighbors(BRANCH_INDEX["申"], "front"),
            "literal_branch_binding_selected": None,
        },
        "body_back_phrase": {
            "anchor": body, "text": "身後一宮三日住",
            "coordinate_candidates": _neighbors(body, "back"),
        },
        "common_orientation_selected": None,
        "placement_actor_bindings_selected": None,
    }


def month_label_evidence(month_ordinal: int) -> dict[str, object]:
    """Read the printed sequence index, not a computed lunar date."""
    if type(month_ordinal) is not int or not 1 <= month_ordinal <= 12:
        raise ValueError("month ordinal must be an integer in 1..12")
    label = PRINTED_MONTH_ANIMAL_LABELS[month_ordinal - 1]
    return {
        "locator": _MONTH_LOCATOR,
        "month_ordinal": month_ordinal,
        "printed_label": label,
        "raw_transcription_label": "堵" if month_ordinal == 8 else label,
        "conventional_zodiac_coordinate_candidate": CONVENTIONAL_BRANCH_ANIMALS.index(label),
        "coordinate_rule_selected": None,
    }


def month_label_permutation_diagnostic() -> dict[str, object]:
    """Check whether the printed labels form one conventional 12-animal cycle."""
    counts = Counter(PRINTED_MONTH_ANIMAL_LABELS)
    duplicates = {
        animal: tuple(i for i, label in enumerate(PRINTED_MONTH_ANIMAL_LABELS, 1)
                      if label == animal)
        for animal, count in counts.items() if count > 1
    }
    missing = tuple(animal for animal in CONVENTIONAL_BRANCH_ANIMALS if animal not in counts)
    return {
        "locator": _MONTH_LOCATOR,
        "distinct_label_count": len(counts),
        "repeated_label_ordinals": duplicates,
        "missing_conventional_zodiac_labels": missing,
        "is_conventional_zodiac_permutation": not duplicates and not missing,
        "repair_selected": None,
    }


def palace_polarity_evidence(
    *, palace_scope: str, palace_polarity: Polarity | None,
    star_polarity: Polarity | None, birth_hour_branch: int | None,
) -> dict[str, object]:
    """Separate p5's star/palace match from birth-hour/palace mismatch.

    The caller supplies the palace scope/polarity and star polarity. The
    traditional hour branch selects only the p5 prose day/night witness.
    Its 巳 diagram discrepancy is retained, not turned into a day/night rule.
    No natal palace choice, dignity, ke balance, or prediction is inferred.
    """
    if not isinstance(palace_scope, str) or not palace_scope.strip():
        raise ValueError("explicit palace scope label required")
    for polarity in (palace_polarity, star_polarity):
        if polarity not in ("yin", "yang", None):
            raise ValueError("polarity must be yin, yang, or None")
    hour = _branch_or_none(birth_hour_branch)
    hour_witness = None if hour is None else historical_hour_polarity_evidence(hour)
    hour_polarity = None if hour_witness is None else hour_witness.prose_polarity
    match: Tri = (
        None if palace_polarity is None or star_polarity is None
        else palace_polarity == star_polarity
    )
    birth_mismatch: Tri = (
        None if palace_polarity is None or hour_polarity is None
        else palace_polarity != hour_polarity
    )
    return {
        "locator": _POLARITY_LOCATOR,
        "palace_scope": palace_scope,
        "palace_polarity": palace_polarity,
        "star_polarity": star_polarity,
        "star_palace_de_di_as_polarity_match": match,
        "birth_palace_day_night_avoidance_clause": birth_mismatch,
        "birth_hour_prose_witness": hour_witness,
        "palace_assignment_rule_selected": None,
        "polarity_as_general_dignity_selected": None,
    }
