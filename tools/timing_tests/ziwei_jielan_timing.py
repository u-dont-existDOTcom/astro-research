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
    if isinstance(value, int):
        if not 0 <= value < 12:
            raise ValueError("year branch index must be in 0..11")
        return BRANCHES[value]
    if value not in BRANCHES:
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


__all__ = ["BRANCHES", "load_jielan_registry", "annual_jielan_auxiliary_positions"]
