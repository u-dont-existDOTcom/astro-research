"""Ordinal source-occurrence retrieval for the 1607 birth-hour clauses.

Only explicit branch and ordinal labels are accepted. Literal opening markers
are classified for source comparison, never interpreted as event predictions.
No clock conversion, default segment, or resolution of duplicate wording.
"""
from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Literal

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
SegmentPosition = Literal["upper", "middle", "lower"]
OpeningMarker = Literal["mother_first_text", "father_first_text",
                        "no_conflict_text", "not_stated_in_opening"]
_REGISTRY = Path(__file__).with_name("ziwei_xudaozang_18_flying_stars.json")
_MARKERS: dict[str, OpeningMarker] = {
    "先刻母": "mother_first_text", "先剋母": "mother_first_text",
    "先刻父": "father_first_text", "先剋父": "father_first_text",
    "無剋破": "no_conflict_text",
    "兄弟三四": "not_stated_in_opening", "六親不得": "not_stated_in_opening",
}


@dataclass(frozen=True)
class BirthHourSourceOccurrence:
    record_id: str
    branch: int
    segment_position: SegmentPosition
    occurrence: int
    literal_time_label: str
    heading_context: str
    literal_opening_anchor: str
    opening_marker: OpeningMarker
    scan_source_id: str
    scan_pages: tuple[int, ...]
    opening_anchor_page: int
    raw_line: int


def birth_hour_segment_evidence(
    branch: int, segment_position: SegmentPosition
) -> tuple[BirthHourSourceOccurrence, ...]:
    """Retrieve every visually located occurrence for a supplied ordinal slot.

    The class is about the opening text, not lifetime parental outcomes.
    In particular, 無剋破 does not prove absence of bereavement; an opening
    without a marker is not a negative marker. Both 亥-upper records survive.
    Literal 刻 and 剋 remain different even when grouped by parent named.
    """
    if type(branch) is not int or not 0 <= branch < 12:
        raise ValueError("branch must be an integer in 0..11")
    if type(segment_position) is not str or segment_position not in ("upper", "middle", "lower"):
        raise ValueError("an explicit upper, middle or lower ordinal label is required")
    registry = json.loads(_REGISTRY.read_text(encoding="utf-8"))
    rows = []
    for row in registry["birth_hour_segment_outcomes"]:
        if row["branch"] != BRANCHES[branch] or row["segment_position"] != segment_position:
            continue
        loc = row["source_locator"]
        check = row["source_verification"]["opening_anchor_check"]
        anchor = row["source_anchor"]
        if (check["status"] != "visually_verified_on_primary_scan"
            or check["scan_reading_normalized"] != anchor
            or check["pdf_page_1_based"] not in loc["primary_scan_pdf_pages_1_based"]):
            raise ValueError("source occurrence lacks matching verified opening anchor")
        rows.append(BirthHourSourceOccurrence(
            row["record_id"], branch, segment_position, row["source_occurrence_for_slot"],
            row["raw_time_label"], row["raw_heading_context"], anchor, _MARKERS[anchor],
            loc["primary_scan_id"], tuple(loc["primary_scan_pdf_pages_1_based"]),
            check["pdf_page_1_based"], loc["raw_wikitext_line_1_based"],
        ))
    if not rows:
        raise ValueError("no registered source occurrence for this slot")
    return tuple(sorted(rows, key=lambda r: r.occurrence))
