"""Source-specific Zi Wei Jielan star-brightness lookup.

Returns the raw category or categories from the per-star witness. It never
collapses Miao/Wang/De Di/Li/Ping/Fallen into a binary prediction because the
source contains overlapping categories and a separate grouped-palace witness.
"""
from __future__ import annotations

from typing import Any

STATUS_FIELDS = ("miao", "wang", "de_di", "li", "idle", "fallen")


def star_brightness_candidates(
    registry: dict[str, Any], star: str, branch: str
) -> dict[str, Any]:
    if branch not in "子丑寅卯辰巳午未申酉戌亥":
        raise ValueError(f"unknown earthly branch: {branch}")
    witness = next(
        (row for row in registry["brightness_lookup_witnesses"]
         if row["lookup_id"] == "jielan-per-star-branch-miao-xian"),
        None,
    )
    if witness is None:
        raise KeyError("Jielan per-star brightness witness not found")
    rule = next((row for row in witness["per_star_rules"] if row["star"] == star), None)
    if rule is None:
        raise KeyError(f"star not present in Jielan per-star table: {star}")
    states = [field for field in STATUS_FIELDS if branch in rule.get(field, [])]
    general = rule.get("fallen_or_unfavorable")
    if general and not states:
        states.append("fallen_or_unfavorable_general_statement")
    conflicts = list(rule.get("conflicts", []))
    if len(states) > 1:
        conflicts.append("branch appears in multiple raw status categories")
    return {
        "star": star,
        "branch": branch,
        "raw_status_candidates": states,
        "conflict": bool(conflicts),
        "conflict_notes": conflicts,
        "source_locator": rule.get("source_locator"),
        "lookup_witness": witness["lookup_id"],
        "binary_miao_decision": None,
        "outcome_score": None,
    }


__all__ = ["star_brightness_candidates"]
