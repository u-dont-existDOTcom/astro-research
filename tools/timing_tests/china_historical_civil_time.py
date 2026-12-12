"""Evidence-indexed Chinese historical civil-clock candidates.

This module deliberately returns every matching historical rule. It does not
select an offset: the actual clock used by a birth record may have been civil,
railway, port, occupation, or customary local time.
"""
from __future__ import annotations

import json
from datetime import date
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

    Date bounds override year-only bounds. This resolves documented boundary
    dates such as Hong Kong's 1904-10-30 change, but does not resolve time-of-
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
        end_text = rule.get("end_date")
        start = date.fromisoformat(start_text) if start_text else (
            date(rule["start_year_min"], 1, 1) if rule.get("start_year_min") is not None else date.min
        )
        end = date.fromisoformat(end_text) if end_text else (
            date(rule["end_year_max"], 12, 31) if rule.get("end_year_max") is not None else date.max
        )
        if start <= birth_date <= end:
            matches.append(dict(rule))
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
