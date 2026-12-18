"""Bounded directional exposure diagnostic using invented outcome windows.

Reuses fractional-day union exposure and the common circular-shift definition
from kalachakra_event_scoring. Unknown source support remains separate from
absence; the polarity channels are never collapsed or treated as exhaustive.
"""
from __future__ import annotations

from datetime import datetime, timezone
import numpy as np

from kalachakra_event_scoring import daily_exposure, quiet_burden
from ziwei_quanshu_annual_financial_candidate import (
    AXIS_FIELDS, CONTACT_HYPOTHESIS, DIRECTIONS, WITNESS,
)

CHANNELS = tuple(DIRECTIONS.values())
OTHER = "out_of_domain"


def _utc(value):
    if not isinstance(value, datetime) or value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("timezone-aware partition required")
    return value.astimezone(timezone.utc)


def partition_exposures(evaluated):
    """Bind one exact evaluated partition to a whole number of UTC day bins.

    The axis origin is the precise partition start, not a civil-date midpoint.
    The result is valid only for the specified bounded source interpretation.
    """
    start, end = _utc(evaluated["start_utc"]), _utc(evaluated["end_utc"])
    seconds = (end - start).total_seconds()
    if seconds <= 0 or seconds % 86400:
        raise ValueError("positive whole-UTC-day observation horizon required")
    n_days = int(seconds / 86400)
    if set(evaluated["calendar_arm"]) != set(AXIS_FIELDS):
        raise ValueError("explicit complete calendar arm required")
    intervals = {direction: {"active": [], "unknown": []} for direction in CHANNELS}
    cursor = start
    for segment in evaluated["segments"]:
        left, right = _utc(segment["start_utc"]), _utc(segment["end_utc"])
        if left != cursor or right <= left or right > end:
            raise ValueError("noncontiguous or invalid partition")
        row = segment["result"]
        arms = row["arms"]
        if (row["witness"] != WITNESS or row["contact_hypothesis"] != CONTACT_HYPOTHESIS
                or row["source_scope"] != "annual_tai_sui_branch_only"
                or tuple(arm["direction"] for arm in arms) != CHANNELS):
            raise ValueError("unsupported source or incomplete directions")
        span = ((left - start).total_seconds() / 86400,
                (right - start).total_seconds() / 86400)
        for arm in arms:
            condition = arm["bounded_condition"]
            if condition is True:
                intervals[arm["direction"]]["active"].append(span)
            elif condition is None:
                intervals[arm["direction"]]["unknown"].append(span)
            elif condition is not False:
                raise ValueError("not a ternary bounded condition")
        cursor = right
    if cursor != end:
        raise ValueError("partition must cover the full horizon")
    return n_days, intervals


def _validate_windows(events, quiet_windows, n_days):
    groups = {direction: [] for direction in CHANNELS}
    excluded = 0
    event_spans = []
    for direction, start, length in events:
        if (direction not in (*CHANNELS, OTHER) or type(start) is not int
                or type(length) is not int or start < 0 or length < 1
                or start + length > n_days):
            raise ValueError("invalid frozen endpoint or event window")
        event_spans.append((start, start + length))
        if direction == OTHER:
            excluded += 1
        else:
            groups[direction].append((start,length))
    previous = 0
    for a,b in quiet_windows:
        if not np.isfinite([a,b]).all() or not 0 <= a < b <= n_days or a < previous:
            raise ValueError("invalid, unsorted or overlapping quiet windows")
        if any(a < right and b > left for left,right in event_spans):
            raise ValueError("event and quiet windows must not overlap")
        previous = b
    return groups, excluded


def _shifted_windows(values, windows):
    """Same common circular offsets as shifted_event_scores, keeping rows."""
    prefix = np.concatenate(([0], np.cumsum(np.tile(values, 2))))
    shifts = np.arange(len(values), dtype=int)
    rows = []
    for start, length in windows:
        s = (shifts + start) % len(values)
        rows.append((prefix[s + length] - prefix[s]) / length)
    return np.asarray(rows)


def _direction_events(active, unknown, windows, n_days):
    a = daily_exposure(active, n_days)
    u = daily_exposure(unknown, n_days)
    out = {"event_count": len(windows), "horizon_active_fraction": float(a.mean()),
           "horizon_unknown_fraction": float(u.mean()),
           "observed": None, "mean_exposure": None, "excess": None,
           "z": None, "shift_exceedance_fraction": None, "supported_shifts": None,
           "event_coverage": None}
    if not windows:
        return dict(out, status="ABSTAIN_NO_MATCHING_ENDPOINTS")
    by_event = _shifted_windows(a, windows)
    by_unknown = _shifted_windows(u, windows)
    # Integral day-support test, not a small-fraction tolerance. Any day
    # containing positive unknown duration makes that shifted window ineligible.
    complete = np.all(_shifted_windows((u > 0).astype(np.int64), windows) == 0, axis=0)
    scores = by_event.mean(axis=0)
    bounds = np.clip(by_event[:,0] + by_unknown[:,0], 0, 1)
    out.update(event_coverage=[
        {"active_lower": float(low), "active_upper": float(high),
         "known_fraction": float(np.clip(1-unk,0,1))}
        for low,high,unk in zip(by_event[:,0],bounds,by_unknown[:,0])],
        supported_shifts=int(complete.sum()),
        observed_lower=float(scores[0]), observed_upper=float(bounds.mean()))
    if not complete[0]:
        return dict(out, status="ABSTAIN_OBSERVED_PARTIAL_SUPPORT")
    diag = scores[complete]
    out["observed"] = float(scores[0])
    if len(diag) < 2:
        return dict(out, status="ABSTAIN_INSUFFICIENT_SUPPORTED_SHIFTS")
    mean, sd = float(diag.mean()), float(diag.std())
    out.update(mean_exposure=mean, excess=float(scores[0]-mean))
    if sd < 1e-12:
        return dict(out, status="UNRANKABLE_CONSTANT_SHIFT_EXPOSURE")
    return dict(out, status="DESCRIPTIVE_COMMON_SHIFT_COMPARISON",
                z=float((scores[0]-mean)/sd),
                shift_exceedance_fraction=float(np.mean(diag >= scores[0]-1e-10)))


def score_financial_exposure(evaluated, events, quiet_windows):
    """One source/calendar arm, independent favorable and adverse diagnostics.

    Events are (frozen direction or out_of_domain, start bin, integer length).
    Quiet windows use (fractional-day start,end) and must be explicitly
    confirmed financial quiet, not an unobserved remainder of the horizon.
    A circular shift is retained only if all windows of that polarity have
    known support. Shift zero is observed and included in the diagnostic.
    """
    n_days, intervals = partition_exposures(evaluated)
    quiet_windows = tuple(quiet_windows)
    groups, excluded = _validate_windows(events, quiet_windows, n_days)
    output = {}
    for direction, spans in intervals.items():
        active, unknown = spans["active"], spans["unknown"]
        scored = _direction_events(active, unknown, groups[direction], n_days)
        lower = quiet_burden(active, quiet_windows, n_days)
        missing = quiet_burden(unknown, quiet_windows, n_days)
        upper = quiet_burden(active + unknown, quiet_windows, n_days)
        quiet = None if lower is None else {
            "quiet_days": lower["quiet_days"], "known_active_days": lower["active_days"],
            "unknown_days": missing["active_days"],
            "known_active_fraction": lower["active_fraction"],
            "possible_active_upper_fraction": upper["active_fraction"],
            "known_active_episodes": lower["episodes"],
            "known_active_episodes_per_quiet_year": lower["episodes_per_quiet_year"],
        }
        output[direction] = dict(events=scored, quiet=quiet)
    return {"calendar_arm": dict(evaluated["calendar_arm"]), "witness": WITNESS,
            "contact_hypothesis": CONTACT_HYPOTHESIS, "n_days": n_days,
            "out_of_domain_events_excluded": excluded, "directions": output,
            "net_direction": None, "empirical_validation": False}
