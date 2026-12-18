"""Bounded Quanshu annual financial-direction candidate (not validated).

Only individual, literal principal-star encounters at the annual Tai Sui
palace are admitted. One encounter sufficing is a named interpretation,
not a recovered general combination rule. No net polarity or event forecast.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from ziwei_natal_core import MAIN_STARS, NatalCore, index
from ziwei_period_axes import split_event_interval_with_axes
from ziwei_period_intervals import PeriodSegment

WITNESS = "quanshu_volume_3"
CONTACT_HYPOTHESIS = "individual_principal_star_same_palace_encounter"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
# Exact simplified spellings in this specific digital witness. No inferred
# normalization of 廉真, no expansion of abbreviations or nonprincipal stars.
SOURCE_TO_NATAL = dict(zip(
    ("紫微", "天机", "太阳", "武曲", "天同", "廉贞", "天府",
     "太阴", "贪狼", "巨门", "天相", "天梁", "七杀", "破军"), MAIN_STARS))
REGISTRY = Path(__file__).with_name("ziwei_classical_outcome_rules.json")
DIRECTIONS = {"favorable": "financial_favor", "adverse": "financial_adversity"}
# Ox favorable prose is generic success, not an explicit financial assertion.
FINANCIAL_FAVOR_BRANCHES = frozenset(range(12)) - {1}


def _require_arm(witness: str, contact_hypothesis: str) -> None:
    if witness != WITNESS or contact_hypothesis != CONTACT_HYPOTHESIS:
        raise ValueError("explicit supported witness and encounter hypothesis required")


def _placements(natal_star_branches):
    placements = {}
    if natal_star_branches is None:
        return placements
    for name, branch in natal_star_branches:
        if not isinstance(name, str) or not name:
            raise ValueError("star placement requires a name")
        if name in placements:
            raise ValueError("duplicate star placement")
        if branch is not None:
            index(branch, 12, "natal star branch")
        placements[name] = branch
    return placements


def evaluate_annual_financial_candidate(
    *, witness: str, contact_hypothesis: str,
    annual_branch: int | None,
    natal_star_branches: tuple[tuple[str, int | None], ...] | None,
) -> dict:
    """Return bounded directional hypotheses; False means only subset absent.

    A positive hit is a candidate source exposure, not a predicted event.
    Missing placements cannot be converted to absent encounters. Unmapped
    tokens are reported, and never implicitly assigned to a physical star.
    """
    _require_arm(witness, contact_hypothesis)
    positions = _placements(natal_star_branches)
    base = dict(witness=witness, contact_hypothesis=contact_hypothesis,
                annual_branch=annual_branch, source_scope="annual_tai_sui_branch_only",
                net_direction=None, complete_source_condition_evaluated=False,
                event_outcome=None, score=None)
    if annual_branch is None:
        return dict(base, clause_id=None, source_locator=None, source_url=None,
                    qualifier=None, witness_variants=(), arms=(),
                    status="ABSTAIN_UNKNOWN_ANNUAL_BRANCH")
    index(annual_branch, 12, "annual branch")
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    clause_id = f"v3-{BRANCHES[annual_branch]}-annual_tai_sui_star_list"
    clause = next(c for c in registry["branch_table_clauses"] if c["clause_id"] == clause_id)
    binding = clause["chart_binding"]
    if (binding["period_scope"] != base["source_scope"] or
            binding["target_branch_index"] != annual_branch or
            binding["brightness_heading_state"] != "not_stated_in_this_heading" or
            binding["palace_relation_role"] != "annual_tai_sui_palace"):
        raise ValueError("source binding no longer matches the frozen candidate scope")
    groups = clause["source_groups"]
    if tuple(g["group_role"] for g in groups) != tuple(DIRECTIONS):
        raise ValueError("source group roles no longer match the frozen candidate")
    arms = []
    for group in groups:
        role = group["group_role"]
        if (group["birth_year_filter_status"] != "no_filter_stated" or
                group["birth_year_stems"] or group["birth_year_ganzhi_pairs"]):
            raise ValueError("source group no longer has the frozen filter-free scope")
        domain_admitted = role == "adverse" or annual_branch in FINANCIAL_FAVOR_BRANCHES
        source_tokens = group["stars_raw"]
        mapped = tuple((t, SOURCE_TO_NATAL[t]) for t in source_tokens if t in SOURCE_TO_NATAL)
        excluded = tuple(t for t in source_tokens if t not in SOURCE_TO_NATAL)
        hits = tuple(t for t, name in mapped if positions.get(name) == annual_branch)
        unknown = tuple(t for t, name in mapped if positions.get(name) is None)
        condition = (True if hits else None if unknown else False) if domain_admitted else None
        status = ("ABSTAIN_NO_EXPLICIT_FINANCIAL_CLAIM" if not domain_admitted else
                  "CANDIDATE_EXPOSED" if condition is True else
                  "ABSTAIN_MISSING_PLACEMENTS" if condition is None else
                  "NO_BOUNDED_ENCOUNTER")
        arms.append(dict(source_group_id=group["group_id"], direction=DIRECTIONS[role],
                         financial_domain_bound=domain_admitted, bounded_condition=condition,
                         full_source_group_completeness=False,
                         status=status, encountered_source_tokens=hits,
                         missing_placement_tokens=unknown, excluded_source_tokens=excluded,
                         admitted_source_tokens=tuple(t for t, _ in mapped),
                         statement=("annual financial favor" if role == "favorable"
                                    else "annual financial adversity") if domain_admitted else None))
    exposed = tuple(a["direction"] for a in arms if a["bounded_condition"] is True)
    status = ("BOTH_DIRECTIONAL_CANDIDATES" if len(exposed) == 2 else
              "DIRECTIONAL_CANDIDATE_EXPOSURE" if exposed else
              "ABSTAIN_NO_BOUNDED_CANDIDATE")
    return dict(base, clause_id=clause_id, source_locator=clause["source_locator"],
                source_url=registry["source_witnesses"][WITNESS]["url"],
                qualifier=clause["qualifier"], witness_variants=tuple(
                    v for v in registry["branch_table_witness_variants"]
                    if v["clause_id"] == clause_id),
                arms=tuple(arms), status=status)


def _utc(value: datetime) -> datetime:
    if not isinstance(value, datetime) or value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("timezone-aware window endpoints required")
    return value.astimezone(timezone.utc)


AXIS_FIELDS = (
    "calendar_provider", "boundary_provider", "clock_basis", "zone_name",
    "year_mode", "late_zi", "leap_policy", "calendar_meridian", "instant_time_scale",
)


def _arm_key(s):
    return tuple(getattr(s, field) for field in AXIS_FIELDS)


def evaluate_partition(
    start: datetime, end: datetime, natal: NatalCore,
    segments: tuple[PeriodSegment, ...], *, witness: str, contact_hypothesis: str,
) -> dict:
    """Consume one exact contiguous time partition; do not mix calendar arms."""
    _require_arm(witness, contact_hypothesis)
    start, end = _utc(start), _utc(end)
    if end <= start or not segments:
        raise ValueError("nonempty positive-duration complete partition required")
    cursor = start
    key = _arm_key(segments[0].state)
    output = []
    # Cache once per annual branch, but never bridge different segment intervals.
    by_branch = {}
    exposure = {direction: {"exposed_seconds": 0.0, "not_exposed_seconds": 0.0,
                            "unknown_seconds": 0.0} for direction in DIRECTIONS.values()}
    for segment in segments:
        left, right = _utc(segment.start_utc), _utc(segment.end_utc)
        state = segment.state
        if left != cursor or right <= left or right > end or _arm_key(state) != key:
            raise ValueError("noncontiguous, invalid or mixed-arm partition")
        if state.calendar_status != "determinate":
            raise ValueError("calendar ambiguity must be evaluated separately")
        if state.annual_life_branch != state.year_branch:
            raise ValueError("annual Tai Sui and supplied year branch disagree")
        branch = state.year_branch
        if branch not in by_branch:
            by_branch[branch] = evaluate_annual_financial_candidate(
                witness=witness, contact_hypothesis=contact_hypothesis,
                annual_branch=branch, natal_star_branches=natal.star_branches)
        row = by_branch[branch]
        seconds = (right - left).total_seconds()
        for arm in row["arms"]:
            condition = arm["bounded_condition"]
            column = ("exposed_seconds" if condition is True else
                      "not_exposed_seconds" if condition is False else "unknown_seconds")
            exposure[arm["direction"]][column] += seconds
        output.append(dict(start_utc=left, end_utc=right, year_label=state.year_label,
                           result=row))
        cursor = right
    if cursor != end:
        raise ValueError("partition must cover entire requested window")
    return dict(start_utc=start, end_utc=end, calendar_arm=dict(zip(AXIS_FIELDS,key)), segments=tuple(output),
                directional_exposure_seconds=exposure, net_direction=None,
                complete_source_condition_evaluated=False, event_outcome=None, score=None)


def evaluate_window(
    start: datetime, end: datetime, natal: NatalCore, *, witness: str,
    contact_hypothesis: str, birthplace_zone: str | None, clock_basis: str,
    calendar_meridian: str, late_zi: str, year_mode: str, leap_policy: str,
    calendar_provider: str, boundary_provider: str, instant_time_scale: str,
    birthplace_longitude: float | None = None, fixed_offset_minutes: float | None = None,
) -> dict:
    """Run calendar/clock arm and source candidate across a real time window."""
    _require_arm(witness, contact_hypothesis)
    segments = split_event_interval_with_axes(
        start, end, natal, birthplace_zone=birthplace_zone, clock_basis=clock_basis,
        calendar_meridian=calendar_meridian, late_zi=late_zi, year_mode=year_mode,
        leap_policy=leap_policy, calendar_provider=calendar_provider,
        boundary_provider=boundary_provider, instant_time_scale=instant_time_scale,
        birthplace_longitude=birthplace_longitude, fixed_offset_minutes=fixed_offset_minutes)
    return evaluate_partition(start, end, natal, segments, witness=witness,
                              contact_hypothesis=contact_hypothesis)

