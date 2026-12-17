"""Source-mapped Jielan annual Qi Sha and Three Killers positions.

This is a coordinate-only implementation of the annual branch-group mappings
in the Jielan Vol. II source. It returns star positions, not event outcomes.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
DEFAULT_REGISTRY = Path(__file__).with_name("ziwei_jielan_competing_systems.json")


def _branch_token(value: int | str) -> str:
    if type(value) is int:
        if not 0 <= value < 12:
            raise ValueError("year branch index must be in 0..11")
        return BRANCHES[value]
    if not isinstance(value, str) or len(value) != 1 or value not in BRANCHES:
        raise ValueError(f"unknown earthly branch: {value}")
    return value


def load_jielan_registry(path: str | Path | None = None) -> dict[str, Any]:
    target = Path(path) if path is not None else DEFAULT_REGISTRY
    return json.loads(target.read_text(encoding="utf-8"))


def annual_jielan_auxiliary_positions(
    year_branch: int | str,
    registry: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Return annual Qi Sha's three-branch group and three killer star positions."""
    year = _branch_token(year_branch)
    data = registry if registry is not None else load_jielan_registry()
    qi_sha = next(x for x in data["other_timing_rules"] if x["rule_id"] == "jielan-annual-qi-sha-directional-map")
    killers = next(x for x in data["other_timing_rules"] if x["rule_id"] == "jielan-annual-three-killers-directional-map")
    qi_row = next((x for x in qi_sha["cycle_group_mapping"] if year in x["year_branches"]), None)
    killer_row = next((x for x in killers["cycle_group_mapping"] if year in x["year_branches"]), None)
    if qi_row is None or killer_row is None:
        raise ValueError(f"no Jielan annual mapping for year branch {year}")
    return {
        "year_branch": year,
        "flow_qi_sha_branches": tuple(qi_row["annual_qi_sha_branches"]),
        "three_killer_branch_group": tuple(killer_row["three_killer_branch_group"]),
        "three_killer_star_to_branch_assignment": None,
        "source_status": "coordinate mapping only; the source gives the three-branch group but does not assign each named star to one branch",
        "event_outcome": None,
        "score": None,
    }


# Modern 2025 edited witness, pending physical facsimile comparison.
JIELAN_SOURCE = "https://shixingji.club/public/ziweidoushujielan"
JIELAN_FLOW_CHANG = (5, 6, 8, 9, 8, 9, 11, 0, 2, 3)
JIELAN_NATAL_TAI_SUI = ("太岁","太阳","丧门","太阴","官符","死符",
                         "岁破","龙德","白虎","福德","吊客","病符")
JIELAN_CHILDHOOD_LITERAL = {1:0, 2:4, 3:5, 4:2, 5:10, 6:8}


def jielan_annual_wen_chang(current_year_stem: int) -> dict:
    """Current-year stem, not birth-year stem; no Wen Qu inferred."""
    if type(current_year_stem) is not int or not 0 <= current_year_stem < 10:
        raise ValueError("current_year_stem must be in 0..9")
    return {"wen_chang_branch": JIELAN_FLOW_CHANG[current_year_stem],
            "wen_qu_branch": None,
            "source_locator": JIELAN_SOURCE + "#zwjl-6-58",
            "event_outcome": None, "score": None}


def jielan_natal_tai_sui_positions(birth_year_branch: int | str) -> dict:
    """The explicitly natal twelve-star list, not the similarly named annual layer."""
    index = BRANCHES.index(_branch_token(birth_year_branch))
    return {"natal_positions": {star: (index+i)%12 for i,star in enumerate(JIELAN_NATAL_TAI_SUI)},
            "annual_positions": None,
            "source_locator": JIELAN_SOURCE + "#zwjl-6-35",
            "score": None}


def jielan_ordinal_subperiods(*, annual_branch: int, birth_month: int,
                             birth_hour_branch: int, effective_target_month: int,
                             lunar_day: int, hour_branch: int) -> dict:
    from ziwei_transit_stars import ordinal_subperiod_geometry
    return {"geometry": ordinal_subperiod_geometry(annual_branch, birth_month, birth_hour_branch,
                effective_target_month=effective_target_month, lunar_day=lunar_day, hour_branch=hour_branch),
            "source_locator": JIELAN_SOURCE + "#zwjl-6-55",
            "calendar_or_leap_policy": None, "event_outcome": None, "score": None}


def jielan_childhood_placement(age_ordinal: int) -> dict:
    """Explicit ages 1–6; source-composed sequential branch hypothesis for 7–9."""
    if type(age_ordinal) is not int or age_ordinal < 1:
        raise ValueError("positive age ordinal required")
    literal = JIELAN_CHILDHOOD_LITERAL.get(age_ordinal)
    # Direction here is increasing branch coordinate, not increasing palace index.
    # The named natal-house sequence is reverse from branch order.
    candidate = (8-(age_ordinal-6))%12 if 7 <= age_ordinal <= 9 else literal
    return {"literal_named_house_index": literal, "forward_branch_candidate_house_index": candidate,
            "source_locator": JIELAN_SOURCE + "#zwjl-6-51",
            "actual_age_boundary": None, "event_outcome": None, "score": None}


__all__ = ["BRANCHES", "load_jielan_registry", "annual_jielan_auxiliary_positions",
           "jielan_annual_wen_chang","jielan_natal_tai_sui_positions",
           "jielan_ordinal_subperiods","jielan_childhood_placement"]
