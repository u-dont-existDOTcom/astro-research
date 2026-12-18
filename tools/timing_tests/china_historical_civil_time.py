"""Evidence-indexed Chinese historical civil-clock candidates.

This module deliberately returns every matching historical rule. It does not
select an offset: the actual clock used by a birth record may have been civil,
railway, port, occupation, or customary local time.
"""
from __future__ import annotations

import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

_DATA_PATH = Path(__file__).with_name("china_historical_civil_time_standards.json")


def load_registry() -> dict[str, Any]:
    """Load the public evidence registry."""
    return json.loads(_DATA_PATH.read_text(encoding="utf-8"))


def _year_matches(rule: dict[str, Any], year: int) -> bool:
    start = rule.get("start_year_min")
    end = rule.get("end_year_max")
    return (start is None or year >= start) and (end is None or year <= end)


def rules_for_region(region: str, year: int) -> list[dict[str, Any]]:
    """Return all clock-standard records matching an exact region token/year.

    The returned list may contain several candidates by design. In particular,
    Xinjiang can return both Beijing Time and Xinjiang local time; wartime
    regions can return both a national rule and a local-authority rule.
    """
    if not isinstance(region, str) or not region.strip():
        raise ValueError("region must be a non-empty canonical region token")
    if not isinstance(year, int) or isinstance(year, bool):
        raise TypeError("year must be an integer")
    registry = load_registry()
    return [
        dict(rule)
        for rule in registry["rules"]
        if region in rule["region_scope"] and _year_matches(rule, year)
    ]



def rules_for_date(region: str, birth_date: date | str) -> list[dict[str, Any]]:
    """Return every region rule that can apply on an exact calendar date.

    Exact date bounds override year-only bounds. A start_not_before bound
    excludes dates before the earliest source-supported portion of a year
    (for example, a source saying “latter half of 1960”) without pretending
    that the lower-bound date is the exact transition day. Returned rows carry
    start/end date-resolution metadata. This still does not resolve time-of-
    day transitions or institution-specific clock use.
    """
    if not isinstance(region, str) or not region.strip():
        raise ValueError("region must be a non-empty canonical region token")
    if isinstance(birth_date, str):
        birth_date = date.fromisoformat(birth_date)
    if not isinstance(birth_date, date):
        raise TypeError("birth_date must be a datetime.date or ISO YYYY-MM-DD string")
    registry = load_registry()
    matches: list[dict[str, Any]] = []
    for rule in registry["rules"]:
        if region not in rule["region_scope"]:
            continue
        start_text = rule.get("start_date")
        start_not_before = rule.get("start_not_before")
        end_text = rule.get("end_date")
        if start_text:
            start = date.fromisoformat(start_text)
            start_resolution = "exact_day"
        elif start_not_before:
            start = date.fromisoformat(start_not_before)
            start_resolution = "not_before_day"
        elif rule.get("start_year_min") is not None:
            start = date(rule["start_year_min"], 1, 1)
            start_resolution = "year_only"
        else:
            start = date.min
            start_resolution = "unbounded"
        if end_text:
            end = date.fromisoformat(end_text)
            end_resolution = "exact_day"
        elif rule.get("end_year_max") is not None:
            end = date(rule["end_year_max"], 12, 31)
            end_resolution = "year_only"
        else:
            end = date.max
            end_resolution = "unbounded"
        if start <= birth_date <= end:
            row = dict(rule)
            row["start_date_resolution"] = start_resolution
            row["end_date_resolution"] = end_resolution
            matches.append(row)
    return matches


def dst_overlays_for_region(region: str, year: int) -> list[dict[str, Any]]:
    """Return possible DST overlays without applying them to a clock record.

    An overlay can be conditional or institution-dependent. The caller must
    establish that the recorded clock actually observed it before adding the
    offset delta.
    """
    if not isinstance(region, str) or not region.strip():
        raise ValueError("region must be a non-empty canonical region token")
    if not isinstance(year, int) or isinstance(year, bool):
        raise TypeError("year must be an integer")
    registry = load_registry()
    return [
        dict(overlay)
        for overlay in registry["dst_overlays"]
        if region in overlay["region_scope"] and _year_matches(overlay, year)
    ]


def dst_overlays_for_date(region: str, local_date: date | str) -> list[dict[str, Any]]:
    """Return possible DST overlays for an exact local date without applying them.

    Mainland dates with published start/end days are classified as an interior
    date or a transition date requiring time-of-day evidence. Overlays without
    year-specific dates remain possible candidates, not confirmed clock shifts.
    """
    if not isinstance(region, str) or not region.strip():
        raise ValueError("region must be a non-empty canonical region token")
    if isinstance(local_date, str):
        local_date = date.fromisoformat(local_date)
    if not isinstance(local_date, date):
        raise TypeError("local_date must be a datetime.date or ISO YYYY-MM-DD string")
    registry = load_registry()
    matches: list[dict[str, Any]] = []
    for overlay in registry["dst_overlays"]:
        if region not in overlay["region_scope"] or not _year_matches(overlay, local_date.year):
            continue
        bounds = overlay.get("dates_by_year", {}).get(str(local_date.year))
        row = dict(overlay)
        if not bounds:
            row["date_status"] = "possible_overlay_but_exact_dates_not_in_registry"
        else:
            start = date.fromisoformat(bounds["start"])
            end = date.fromisoformat(bounds["end"])
            if local_date in (start, end):
                row["date_status"] = "transition_date_requires_time_of_day"
            elif start < local_date < end:
                row["date_status"] = "within_published_dst_interval"
            else:
                continue
        matches.append(row)
    return matches


__all__ = ["load_registry", "rules_for_region", "rules_for_date", "dst_overlays_for_region", "dst_overlays_for_date"]



def _official_transition_diagnostic(local_clock: datetime | str, transition_id: str) -> dict[str, Any]:
    """Conditional check around the exact 1936–37 official-standard clock jump.

    Only the two transition-adjacent civil dates are supported. This does not
    select the clock that a particular record used or rule out another basis.
    """
    if isinstance(local_clock,str):
        # datetime.fromisoformat accepts a date-only string as midnight;
        # refusing that is essential for an exact transition diagnostic.
        if len(local_clock)<16 or local_clock[10] not in ("T"," ") or local_clock[13]!=":":
            raise ValueError("explicit local clock hour and minute required")
        local_clock=datetime.fromisoformat(local_clock)
    if not isinstance(local_clock,datetime) or local_clock.tzinfo is not None:
        raise ValueError("supply a naive local date-time")
    if local_clock.date() not in (date(1936,12,31),date(1937,1,1)):
        raise ValueError("diagnostic limited to the two adjacent transition dates")
    rule=next(r for r in load_registry()["official_clock_transition_candidates"]
              if r["transition_id"]==transition_id)
    old=datetime.fromisoformat(rule["old_local_at_jump"])
    new=datetime.fromisoformat(rule["new_local_at_jump"])
    offset=(rule["old_offset_seconds"] if local_clock<old else
            rule["new_offset_seconds"] if local_clock>=new else None)
    utc=None if offset is None else (local_clock-timedelta(seconds=offset)).replace(tzinfo=timezone.utc)
    return {"transition_id":rule["transition_id"],"official_standard_gap":offset is None,
            "candidate_offset_seconds":offset,"candidate_utc":utc,
            "actual_record_clock_basis":None,"default_eligible":False,
            "source_ids":tuple(rule["source_ids"])}

def manchukuo_official_transition_diagnostic(local_clock: datetime | str) -> dict[str, Any]:
    """Check the separately documented Manchukuo general standard."""
    return _official_transition_diagnostic(local_clock, "manchukuo-1936-1937-general-standard")


def kwantung_official_transition_diagnostic(local_clock: datetime | str) -> dict[str, Any]:
    """Check only the Kwantung leased/SMR attached territory standard."""
    return _official_transition_diagnostic(local_clock, "kwantung-1936-1937-territorial-standard")


def northeast_liberated_1947_winter_noon_hypothesis(local_clock: datetime | str) -> dict[str, Any]:
    """Conditional noon-switch interpretation with conditional absolute UTC candidates.

    November 7 winter notice gives old noon = new 11:00 on that date, but does
    not literally state the switching instant. The offsets depend on a separate
    retrospective 120°E base-standard report. No actual
    clock basis is selected and the railway fixed-clock exception is excluded.
    """
    if isinstance(local_clock,str):
        if len(local_clock)<16 or local_clock[10] not in ("T"," ") or local_clock[13]!=":":
            raise ValueError("explicit local clock hour and minute required")
        local_clock=datetime.fromisoformat(local_clock)
    if not isinstance(local_clock,datetime) or local_clock.tzinfo is not None:
        raise ValueError("supply a naive local date-time")
    if local_clock.date()!=date(1947,11,7):
        raise ValueError("diagnostic limited to the documented winter transition date")
    rule=next(r for r in load_registry()["conditional_clock_transition_candidates"]
              if r["transition_id"]=="northeast-liberated-1947-winter-noon-hypothesis")
    old=datetime.fromisoformat(rule["old_local_correspondence"])
    new=datetime.fromisoformat(rule["new_local_correspondence"])
    candidates=[]
    if local_clock<old:
        candidates.append(("summer",rule["conditional_old_offset_seconds"]))
    if local_clock>=new:
        candidates.append(("winter",rule["conditional_new_offset_seconds"]))
    return {"transition_id":rule["transition_id"],"conditional_fold_if_change_at_noon":new<=local_clock<old,
            "conditional_utc_candidates":tuple(
                {"season":season,"offset_seconds":offset,
                 "utc":(local_clock-timedelta(seconds=offset)).replace(tzinfo=timezone.utc)}
                for season,offset in candidates),
            "absolute_offset_status":rule["absolute_offset_status"],
            "actual_record_clock_basis":None,"default_eligible":False,
            "source_ids":tuple(rule["source_ids"])}


def macau_wartime_transition_hypothesis(
        local_clock: datetime | str, *, assume_prechange_label: bool,
        assume_compiled_offsets: bool) -> dict[str, Any]:
    """Interpret directly dated Macau wartime clock-change orders.

    A relative gap/fold depends on the pre-change label convention. Numerical
    UTC candidates additionally require the separate offset compilation.
    No claim about a person's actual clock follows even if both are chosen.
    """
    if type(assume_prechange_label) is not bool or type(assume_compiled_offsets) is not bool:
        raise ValueError("explicit boolean assumptions required")
    if isinstance(local_clock, str):
        if len(local_clock) < 16 or local_clock[10] not in ("T", " ") or local_clock[13] != ":":
            raise ValueError("explicit local clock hour and minute required")
        local_clock = datetime.fromisoformat(local_clock)
    if not isinstance(local_clock, datetime) or local_clock.tzinfo is not None:
        raise ValueError("supply a naive local date-time")
    matches = [
        r for r in load_registry()["conditional_clock_transition_candidates"]
        if r["transition_id"].startswith("macau-") and local_clock.date() in
        (datetime.fromisoformat(r["old_local_correspondence"]).date(),
         datetime.fromisoformat(r["new_local_correspondence"]).date())
    ]
    if len(matches) != 1:
        raise ValueError("diagnostic limited to a unique local transition-adjacent date")
    rule = matches[0]
    old = datetime.fromisoformat(rule["old_local_correspondence"])
    new = datetime.fromisoformat(rule["new_local_correspondence"])
    labels = None
    gap = fold = None
    utc_candidates = None
    if assume_prechange_label:
        labels = tuple(label for label, condition in
                       (("prechange", local_clock < old), ("postchange", local_clock >= new))
                       if condition)
        gap, fold = len(labels) == 0, len(labels) == 2
        if assume_compiled_offsets:
            utc_candidates = tuple(
                {"side": label, "offset_seconds": offset,
                 "utc": (local_clock - timedelta(seconds=offset)).replace(tzinfo=timezone.utc)}
                for label, offset in (("prechange", rule["conditional_old_offset_seconds"]),
                                      ("postchange", rule["conditional_new_offset_seconds"]))
                if label in labels)
    return {"transition_id": rule["transition_id"], "conditional_gap": gap,
            "conditional_fold": fold, "relative_clock_labels": labels,
            "conditional_utc_candidates": utc_candidates,
            "assume_prechange_label": assume_prechange_label,
            "assume_compiled_offsets": assume_compiled_offsets,
            "actual_record_clock_basis": None, "default_eligible": False,
            "source_ids": tuple(rule["source_ids"])}


def shanghai_1949_midnight_rollback_hypotheses(
        local_clock: datetime | str, *, assume_nominal_beiping_continuity: bool) -> dict[str, Any]:
    """Both midnight-label conventions, conditional on the reported city clock.

    The original newspaper establishes the one-hour rollback, and the city
    notice establishes a zero-hour reference, not the old/new label pair.
    Absolute UTC requires the separate approximate July reference anchor.
    """
    if type(assume_nominal_beiping_continuity) is not bool:
        raise ValueError("explicit boolean offset assumption required")
    if isinstance(local_clock, str):
        if len(local_clock) < 16 or local_clock[10] not in ("T", " ") or local_clock[13] != ":":
            raise ValueError("explicit local clock hour and minute required")
        local_clock = datetime.fromisoformat(local_clock)
    if not isinstance(local_clock, datetime) or local_clock.tzinfo is not None:
        raise ValueError("supply a naive local date-time")
    if local_clock.date() not in (date(1949, 5, 31), date(1949, 6, 1)):
        raise ValueError("diagnostic limited to the two candidate transition dates")
    arms = {}
    for rule in load_registry()["conditional_clock_transition_candidates"]:
        if not rule["transition_id"].startswith("shanghai-1949-06-01-"):
            continue
        old = datetime.fromisoformat(rule["old_local_correspondence"])
        new = datetime.fromisoformat(rule["new_local_correspondence"])
        options = tuple((side, offset) for side, offset, condition in (
            ("prechange", rule["conditional_old_offset_seconds"], local_clock < old),
            ("postchange", rule["conditional_new_offset_seconds"], local_clock >= new))
            if condition)
        arms[rule["transition_id"]] = {
            "relative_clock_labels": tuple(side for side, _ in options),
            "conditional_fold": len(options) == 2,
            "conditional_utc_candidates": tuple(
                {"side": side, "offset_seconds": offset,
                 "utc": (local_clock - timedelta(seconds=offset)).replace(tzinfo=timezone.utc)}
                for side, offset in options) if assume_nominal_beiping_continuity else None,
            "source_ids": tuple(rule["source_ids"])}
    return {"candidates": arms, "selected_arm": None,
            "actual_record_clock_basis": None, "default_eligible": False}


def clock_adoption_observations_for_region(region: str) -> list[dict[str, Any]]:
    """Dated reporting snapshots, NOT conversion-date bounds or clock rules.

    An exception to general adoption does not specify a particular local
    offset or rule out use by some institutions. Publication date is not
    an effective date. A local offset must remain unknown unless printed.
    """
    if not isinstance(region, str) or not region.strip():
        raise ValueError("region must be a non-empty canonical region token")
    return [dict(row) for row in load_registry().get("clock_adoption_observations", [])
            if region in row["region_scope"]]
