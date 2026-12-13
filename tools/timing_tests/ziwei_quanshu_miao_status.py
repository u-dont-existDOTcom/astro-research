"""Read the Quanshu Vol III per-star dignity witness without scoring outcomes.

The annual table's binary 入庙/不入庙 headings are not automatically derived
from this lookup. The same source has counterexamples, so this helper returns
only the literal per-star category and a diagnostic comparison.
"""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

REGISTRY_PATH = Path(__file__).with_name("ziwei_classical_outcome_rules.json")
BRANCHES = tuple("子丑寅卯辰巳午未申酉戌亥")

def _load_witness() -> dict[str, Any]:
    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    return registry["miao_status_witnesses"]["quanshu_vol3_per_star_miao_status"]

def per_star_dignity(star: str, branch: str | int) -> dict[str, Any]:
    """Return the exact category reported by the same-volume witness."""
    if isinstance(branch, int):
        if not 0 <= branch < 12:
            raise ValueError("branch index must be in 0..11")
        branch_name = BRANCHES[branch]
    elif isinstance(branch, str) and branch in BRANCHES:
        branch_name = branch
    else:
        raise ValueError("branch must be a Chinese Earthly Branch or index 0..11")
    witness = _load_witness()
    row = next((x for x in witness["rules"] if x["star"] == star), None)
    if row is None:
        return {"star":star,"branch":branch_name,"reported_category":None,
                "miao_member":None,"status":"NOT_STATED_IN_THIS_WITNESS",
                "source_locator":witness["source_locator"]}
    categories = row["raw_categories"]
    category = next((name for name, values in categories.items()
                     if isinstance(values,list) and branch_name in values),None)
    return {"star":star,"branch":branch_name,"reported_category":category,
            "miao_member":branch_name in row["miao_branches"],
            "status":"MIAO" if branch_name in row["miao_branches"] else
                    "OTHER_REPORTED_CATEGORY" if category else "NOT_CLASSIFIED_IN_THIS_ENTRY",
            "source_locator":row["source_locator"],"raw_categories":categories}

def compare_annual_heading_to_dignity(star: str, branch: str | int, heading: str) -> dict[str, Any]:
    """Diagnostic only; never admits an annual outcome or score."""
    if heading not in {"favorable_in_temple","adverse_not_in_temple"}:
        raise ValueError("heading must be favorable_in_temple or adverse_not_in_temple")
    row=per_star_dignity(star,branch); category=row["reported_category"]
    if category is None: alignment="NOT_COMPARABLE"
    elif heading=="favorable_in_temple" and category=="庙": alignment="MIAO_CATEGORY_MATCH"
    elif heading=="favorable_in_temple" and category=="旺": alignment="WANG_IN_FAVORABLE_HEADING; possible broader 庙旺 or group-level rule"
    elif heading=="adverse_not_in_temple" and category=="庙": alignment="MIAO_CATEGORY_IN_ADVERSE_HEADING; same-witness tension"
    elif heading=="adverse_not_in_temple" and category=="旺": alignment="WANG_CATEGORY_IN_ADVERSE_HEADING; threshold meaning unresolved"
    else: alignment="NON_MIAO_CATEGORY_OR_UNCLASSIFIED; no outcome inferred"
    return {**row,"annual_heading":heading,"alignment_diagnostic":alignment,
            "scoring_status":"NOT_ADMITTED","event_outcome":None,"score":None}

__all__=["BRANCHES","per_star_dignity","compare_annual_heading_to_dignity"]
