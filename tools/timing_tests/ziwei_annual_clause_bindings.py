"""Bind classical annual-branch clauses to existing generic chart coordinates.

This adapter composes the natal-core, cycle and annual-star engines. It reports
coordinate matches and candidate star occupancy only. It deliberately does not
score outcomes while the source leaves star layer, Miao/Xian lookup, and
star-group/birth-year associations unresolved.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ziwei_natal_core import NatalCore
from ziwei_classical_cycles import ZiWeiCycleOutput
from ziwei_annual_stars import AnnualStarBranches
from ziwei_quanshu_miao_status import per_star_dignity, compare_annual_heading_to_dignity

BRANCH_TO_INDEX = {
    "子": 0, "丑": 1, "寅": 2, "卯": 3, "辰": 4, "巳": 5,
    "午": 6, "未": 7, "申": 8, "酉": 9, "戌": 10, "亥": 11,
}


@dataclass(frozen=True)
class ZiWeiChartVariableSnapshot:
    birth_year_stem: int
    birth_year_branch: int
    natal_life_branch: int
    natal_body_branch: int
    natal_palace_branches: tuple[int, ...]
    natal_star_branches: tuple[tuple[str, int], ...]
    current_year_branch: int
    current_minor_limit_branch: int
    tai_sui_palace_index: int
    minor_limit_palace_index: int
    minor_tai_sui_same_palace: bool
    annual_star_branches: tuple[tuple[str, int | None], ...]

    @property
    def natal_star_occupancy_by_branch(self) -> dict[int, tuple[str, ...]]:
        result: dict[int, list[str]] = {branch: [] for branch in range(12)}
        for name, branch in self.natal_star_branches:
            result[branch].append(name)
        return {branch: tuple(names) for branch, names in result.items()}

    @property
    def annual_star_occupancy_by_branch(self) -> dict[int, tuple[str, ...]]:
        result: dict[int, list[str]] = {branch: [] for branch in range(12)}
        for name, branch in self.annual_star_branches:
            if branch is not None:
                result[branch].append(name)
        return {branch: tuple(names) for branch, names in result.items()}

    @property
    def natal_palace_by_branch(self) -> dict[int, int]:
        return {branch: index for index, branch in enumerate(self.natal_palace_branches)}


def build_chart_variable_snapshot(
    natal: NatalCore,
    cycles: ZiWeiCycleOutput,
    annual_stars: AnnualStarBranches | None = None,
) -> ZiWeiChartVariableSnapshot:
    """Expose the exact chart/cycle variables required by the source registry."""
    if len(natal.palace_branches) != 12 or set(natal.palace_branches) != set(range(12)):
        raise ValueError("NatalCore palace_branches must be a 12-branch permutation")
    branch_to_palace = {branch: index for index, branch in enumerate(natal.palace_branches)}
    if cycles.tai_sui_palace_index != branch_to_palace[cycles.tai_sui_branch]:
        raise ValueError("cycle Tai Sui palace index does not match the supplied natal palace map")
    if cycles.minor_palace_index != branch_to_palace[cycles.minor_branch]:
        raise ValueError("cycle minor-limit palace index does not match the supplied natal palace map")

    annual: list[tuple[str, int | None]] = []
    if annual_stars is not None:
        for name in (
            "tai_sui", "sangmen", "diaoke", "baihu", "guanfu", "tian_de",
            "yue_de", "jie_shen", "dou_jun", "liu_lu", "liu_yang", "liu_tuo",
        ):
            annual.append((name, getattr(annual_stars, name)))
        annual.extend((f"flying_three_killers_{i + 1}", branch)
                      for i, branch in enumerate(annual_stars.flying_three_killers))

    return ZiWeiChartVariableSnapshot(
        birth_year_stem=natal.year_stem,
        birth_year_branch=natal.year_branch,
        natal_life_branch=natal.life_branch,
        natal_body_branch=natal.body_branch,
        natal_palace_branches=natal.palace_branches,
        natal_star_branches=natal.star_branches,
        current_year_branch=cycles.tai_sui_branch,
        current_minor_limit_branch=cycles.minor_branch,
        tai_sui_palace_index=cycles.tai_sui_palace_index,
        minor_limit_palace_index=cycles.minor_palace_index,
        minor_tai_sui_same_palace=cycles.minor_tai_sui_same_palace,
        annual_star_branches=tuple(annual),
    )


def bind_annual_branch_clause_coordinates(
    clause: dict[str, Any],
    snapshot: ZiWeiChartVariableSnapshot,
) -> dict[str, Any]:
    """Return source-bound coordinates and non-predictive per-star diagnostics."""
    binding = clause["chart_binding"]
    target = binding["target_branch_index"]
    annual_match = snapshot.current_year_branch == target
    requires_minor = binding["period_scope"] == "annual_tai_sui_and_minor_limit_same_branch"
    minor_match = snapshot.current_minor_limit_branch == target if requires_minor else None
    role = binding["palace_relation_role"]

    if role in {
        "natal_life_and_current_limit_at_target_branch",
        "natal_life_palace_at_target_branch",
    }:
        life_branch_match: bool | None = snapshot.natal_life_branch == target
    else:
        life_branch_match = None

    natal_by_branch = snapshot.natal_star_occupancy_by_branch
    annual_by_branch = snapshot.annual_star_occupancy_by_branch
    life_stars = natal_by_branch[snapshot.natal_life_branch]

    coordinate_checks = [annual_match]
    if requires_minor:
        coordinate_checks.append(bool(minor_match))
    if life_branch_match is not None:
        coordinate_checks.append(life_branch_match)
    coordinates_match = all(coordinate_checks)

    palace_by_branch = snapshot.natal_palace_by_branch
    heading = (
        "favorable_in_temple" if binding.get("brightness_heading_state") == "source_heading_in_temple"
        else "adverse_not_in_temple" if binding.get("brightness_heading_state") == "source_heading_not_in_temple"
        else None
    )
    group_bindings = []
    miao_diagnostics = []
    for group in clause.get("source_groups", []):
        group_bindings.append({
            "group_id": group["group_id"],
            "group_role": group["group_role"],
            "stars_raw": group["stars_raw"],
            "birth_year_stems": group["birth_year_stems"],
            "birth_year_stem_subgroups": group["birth_year_stem_subgroups"],
            "birth_year_ganzhi_pairs": group["birth_year_ganzhi_pairs"],
            "birth_year_filter_status": group["birth_year_filter_status"],
            "association_status": group["association_status"],
            "source_notes": group.get("source_notes", []),
            "filter_match_evaluated": False,
        })
        for star_record in group.get("stars", []):
            raw_star = star_record["raw"]
            candidates = star_record.get("normalization_candidates") or [raw_star]
            for candidate in candidates:
                dignity = per_star_dignity(candidate, target)
                alignment = (
                    compare_annual_heading_to_dignity(candidate, target, heading)
                    if heading is not None else None
                )
                miao_diagnostics.append({
                    "group_id": group["group_id"],
                    "raw_star_token": raw_star,
                    "candidate_star": candidate,
                    "dignity": dignity,
                    "annual_heading_diagnostic": alignment,
                    "applied_to_outcome": False,
                })

    return {
        "clause_id": clause["clause_id"],
        "target_branch": binding["target_branch"],
        "target_natal_palace_index": palace_by_branch[target],
        "natal_life_palace_index": palace_by_branch[snapshot.natal_life_branch],
        "annual_tai_sui_palace_index": snapshot.tai_sui_palace_index,
        "minor_limit_palace_index": snapshot.minor_limit_palace_index,
        "annual_tai_sui_branch_match": annual_match,
        "minor_limit_branch_match": minor_match,
        "natal_life_branch_match": life_branch_match,
        "coordinate_binding_status": "COORDINATES_MATCH" if coordinates_match else "COORDINATES_DO_NOT_MATCH",
        "source_star_layer": "natal",
        "annual_star_layer_used_by_source_clause": False,
        "source_star_candidates_at_target_branch": natal_by_branch[target],
        "natal_star_candidates_at_target_branch": natal_by_branch[target],
        "natal_star_candidates_at_life_branch": life_stars,
        "annual_star_candidates_at_target_branch": annual_by_branch[target],
        "source_group_bindings": group_bindings,
        "birth_year_values_available": {
            "stem": snapshot.birth_year_stem,
            "branch": snapshot.birth_year_branch,
        },
        "source_brightness_state": binding.get("brightness_heading_state"),
        "per_star_dignity_lookup_id": binding.get("brightness_witness_id"),
        "per_star_dignity_diagnostics": miao_diagnostics,
        "per_star_dignity_applied_to_outcome": False,
        "brightness_value_available": None,
        "star_layer_selection_status": binding["star_layer_selection_status"],
        "birth_year_filter_association_status": binding["birth_year_filter_tokens"]["association_status"],
        "complete_source_condition_evaluated": False,
        "event_outcome": None,
        "score": None,
        "unresolved": list(binding["unresolved"]),
    }


def bind_all_annual_branch_clauses(
    registry: dict[str, Any],
    snapshot: ZiWeiChartVariableSnapshot,
) -> tuple[dict[str, Any], ...]:
    """Bind all 36 clauses to chart coordinates; never return a prediction."""
    return tuple(bind_annual_branch_clause_coordinates(clause, snapshot)
                 for clause in registry["branch_table_clauses"])


__all__ = [
    "BRANCH_TO_INDEX", "ZiWeiChartVariableSnapshot", "build_chart_variable_snapshot",
    "bind_annual_branch_clause_coordinates", "bind_all_annual_branch_clauses",
]
