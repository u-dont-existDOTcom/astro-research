"""Bounded textual-overlap audit of a *modern* reconstruction of Quanshu.

Not an outcome algorithm. No real chart, score, empirical fit, or default
witness. Group/stem and named-star/stem expansions are counting conventions,
not evidence that stars in a group are interchangeable or jointly present.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ziwei_annual_stars import LU_CUN_BRANCH_BY_STEM
from ziwei_natal_core import MAIN_STARS
from ziwei_transit_stars import TRANSFORMATION_TABLES, TRANSFORMATIONS

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
STAR_NAMES = dict(zip("紫微 天机 太阳 武曲 天同 廉贞 天府 太阴 贪狼 巨门 天相 天梁 七杀 破军".split(),
                      MAIN_STARS))
CONTACT_OFFSETS = {
    "same_palace_only": frozenset({0}),
    "same_trines_opposition": frozenset({0, 4, 6, 8}),
}
ALIAS_POLICIES = ("literal_unresolved", "candidate_lian_zhen")
REGISTRY_PATH = Path(__file__).with_name("ziwei_classical_outcome_rules.json")
COMMENTARY = "https://ziwei.ist/ja/learn/classics/lun-liming-xingxian-ge"


def _any(values: tuple[bool | None, ...]) -> bool | None:
    return (True if any(v is True for v in values)
            else None if any(v is None for v in values) else False)


def _all(values: tuple[bool | None, ...]) -> bool | None:
    return (False if any(v is False for v in values)
            else None if any(v is None for v in values) else True)


def _normalize(name: str, alias_policy: str) -> str | None:
    if name == "廉侦" and alias_policy == "candidate_lian_zhen":
        return "Lian Zhen"
    return STAR_NAMES.get(name)


def mechanism_check(branch: str, stem: str, stars_raw: tuple[str, ...], direction: str, *,
                    transformation_witness: str, contact_model: str,
                    alias_policy: str) -> dict[str, Any]:
    """Compare one supplied branch/group/stem, not a chart or event."""
    if branch not in tuple(BRANCHES) or stem not in tuple(STEMS):
        raise ValueError("expected explicit single target branch and natal stem")
    if (not isinstance(stars_raw, tuple) or not stars_raw or
            any(not isinstance(s, str) or s not in {*STAR_NAMES, "廉侦"} for s in stars_raw)):
        raise ValueError("expected explicit named principal-star source tokens")
    if direction not in ("favorable", "adverse"):
        raise ValueError("neutral or unlabelled outcomes have no tested direction")
    if transformation_witness not in TRANSFORMATION_TABLES:
        raise ValueError("select an explicit complete transformation witness")
    if contact_model not in CONTACT_OFFSETS or alias_policy not in ALIAS_POLICIES:
        raise ValueError("select an explicit contact and alias convention")
    b, s = BRANCHES.index(branch), STEMS.index(stem)
    row = TRANSFORMATION_TABLES[transformation_witness][s]
    lu = LU_CUN_BRANCH_BY_STEM[s]
    placements = {"lu_cun": lu, "qing_yang": (lu + 1) % 12, "tuo_luo": (lu - 1) % 12}
    contact = {name: (v - b) % 12 in CONTACT_OFFSETS[contact_model] for name, v in placements.items()}
    positive_contact = contact["lu_cun"]
    adverse_contact = contact["qing_yang"] or contact["tuo_luo"]
    star_checks = []
    for raw in stars_raw:
        star = _normalize(raw, alias_policy)
        tags = tuple(k for k, target in zip(TRANSFORMATIONS, row) if target == star)
        pos_direct = None if star is None else any(k in tags for k in ("lu", "quan", "ke"))
        neg_direct = None if star is None else "ji" in tags
        pos_support = _any((pos_direct, positive_contact))
        neg_support = _any((neg_direct, adverse_contact))
        star_checks.append({
            "star_raw": raw, "star_candidate": star,
            "transformation_tags": tags,
            "favorable_direct": pos_direct, "adverse_direct": neg_direct,
            "favorable_support": pos_support, "adverse_support": neg_support,
        })

    opposite = "adverse" if direction == "favorable" else "favorable"
    direct = tuple(r[f"{direction}_direct"] for r in star_checks)
    support = tuple(r[f"{direction}_support"] for r in star_checks)
    contrary = tuple(r[f"{opposite}_support"] for r in star_checks)
    return {
        "branch": branch, "birth_year_stem": stem, "stars_raw": stars_raw,
        "source_direction": direction, "transformation_witness": transformation_witness,
        "contact_model": contact_model, "alias_policy": alias_policy,
        "star_checks": tuple(star_checks),
        "natal_auxiliary_star_branches": {k: BRANCHES[v] for k, v in placements.items()},
        "contacts": contact,
        "same_direction_contact": positive_contact if direction == "favorable" else adverse_contact,
        "same_direction_any_direct": _any(direct),
        "same_direction_any_named_star": _any(support),
        "same_direction_all_named_stars": _all(support),
        "opposite_direction_any_named_star": _any(contrary),
        "outcome_scoring": "not_admitted",
    }


def audit_table(*, transformation_witness: str, contact_model: str, alias_policy: str,
                registry: dict[str, Any] | None = None) -> dict[str, Any]:
    """Audit explicit adjacent groups, separately preserve exclusions.

    Evaluate all ten stems for each such named group, measuring unlisted
    generated atoms for selectivity (not treating unlisted atoms as false).
    """
    if (transformation_witness not in TRANSFORMATION_TABLES or
            contact_model not in CONTACT_OFFSETS or alias_policy not in ALIAS_POLICIES):
        raise ValueError("explicit recognized witness, contact model and alias policy required")
    if registry is None:
        registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    rows, excluded, unresolved = [], [], []
    declared_directions: dict[tuple[str, str, str], set[str]] = {}
    counts = {
        direction: dict(groups=0, possible_group_stems=0, listed_group_stems=0,
                        generated_group_stems=0, generated_unlisted_group_stems=0,
                        contact_only_test=0, direct_any_test=0, direct_any_unknown=0,
                        union_any=0, union_unknown=0, union_all=0, union_all_unknown=0,
                        listed_star_stems=0, supported_star_stems=0, unknown_star_stems=0,
                        opposite_any_on_listed=0, simultaneous_any_on_listed=0)
        for direction in ("favorable", "adverse")
    }
    for clause in registry["branch_table_clauses"]:
        if clause["clause_type"] == "annual_tai_sui_star_list":
            excluded.append({"clause_id": clause["clause_id"], "reason": "stem-free annual list"})
            continue
        for item in clause.get("unassigned_source_filters", ()):
            unresolved.append({"clause_id": clause["clause_id"], "unassigned": item})
        for group in clause["source_groups"]:
            direction = group["outcome_direction"]
            stems = tuple(group["birth_year_stems"])
            if (direction not in counts or not stems or
                    group["birth_year_filter_status"] != "explicit_filter"):
                excluded.append({"group_id": group["group_id"], "reason":
                    "neutral source direction" if direction not in counts else "no explicit stem filter"})
                continue
            if len(stems) != len(set(stems)) or not set(stems) <= set(STEMS):
                raise ValueError("malformed source stem group")
            stars = tuple(group["stars_raw"])
            branch = clause["annual_branch"]
            c = counts[direction]
            c["groups"] += 1
            for stem in STEMS:
                row = mechanism_check(branch, stem, stars, direction,
                                      transformation_witness=transformation_witness,
                                      contact_model=contact_model, alias_policy=alias_policy)
                listed = stem in stems
                row.update(clause_id=clause["clause_id"], group_id=group["group_id"],
                           source_locator=group["source_locator"],
                           source_heading=clause["clause_type"], listed_in_group=listed)
                rows.append(row)
                c["possible_group_stems"] += 1
                matched = row["same_direction_any_named_star"]
                c["generated_group_stems"] += matched is True
                c["generated_unlisted_group_stems"] += matched is True and not listed
                if not listed:
                    continue
                c["listed_group_stems"] += 1
                c["contact_only_test"] += row["same_direction_contact"]
                c["direct_any_test"] += row["same_direction_any_direct"] is True
                c["direct_any_unknown"] += row["same_direction_any_direct"] is None
                c["union_any"] += matched is True
                c["union_unknown"] += matched is None
                c["union_all"] += row["same_direction_all_named_stars"] is True
                c["union_all_unknown"] += row["same_direction_all_named_stars"] is None
                opposite = row["opposite_direction_any_named_star"] is True
                c["opposite_any_on_listed"] += opposite
                c["simultaneous_any_on_listed"] += opposite and matched is True
                for item in row["star_checks"]:
                    support = item[f"{direction}_support"]
                    c["listed_star_stems"] += 1
                    c["supported_star_stems"] += support is True
                    c["unknown_star_stems"] += support is None
                    key = (branch, stem, item["star_raw"])
                    declared_directions.setdefault(key, set()).add(direction)
    return {
        "scope": "modern_commentary_text_overlap_only", "commentary": COMMENTARY,
        "scoring_status": "not admitted", "transformation_witness": transformation_witness,
        "contact_model": contact_model, "alias_policy": alias_policy,
        "counts": counts, "rows": rows, "excluded": excluded,
        "unassigned_source_filters": unresolved,
        "source_expanded_double_direction_tokens": tuple(
            key for key, directions in declared_directions.items() if len(directions) > 1
        ),
    }


if __name__ == "__main__":
    for witness in TRANSFORMATION_TABLES:
        for relation in CONTACT_OFFSETS:
            for alias in ALIAS_POLICIES:
                result = audit_table(transformation_witness=witness, contact_model=relation,
                                     alias_policy=alias)
                print(json.dumps({k: v for k, v in result.items() if k != "rows"}, ensure_ascii=False))
