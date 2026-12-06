"""Estimate alert burden and, only with confirmed quiet periods, false alerts.

Usage:
  ASTRO_PERSON=private_person.json ASTRO_EPHE=/path/to/ephe \
    python range_alerts.py --output private_alert_burden.json

The default 95th and 99th percentiles are fixed sensitivity thresholds. An
unmatched alert outside the recorded event windows is NOT automatically a
false alarm. False-alert metrics are withheld unless every supplied quiet
interval is explicitly owner-confirmed and disjoint from scored event windows.
The person JSON and output are private inputs/outputs and must not be committed.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from base import IDX, ISO, JD, ND, POS, SPD, P, REF, gauss
from intervals import (
    alert_episodes,
    normalize_windows,
    quiet_alert_metrics,
    validate_quiet_windows,
)
from techniques import TECHS, TECHS1, WEEKDAY, _EC, _LU, _ST, bi, chart_of

ALL = TECHS1 + TECHS
QUANTILES = (0.95, 0.99)


def all_methods():
    methods = list(TECHS1 + TECHS)
    values = np.zeros(ND)
    for event in _LU:
        values += gauss(np.abs(JD - event["jd"]), 1.0)
    methods.append(("Any New or Full Moon (a day either side)", "sky only", False,
                    lambda chart, a=values: a))
    values = np.zeros(ND)
    for event in _EC:
        values += gauss(np.abs(JD - event["jd"]), 10.0)
    methods.append(("Any eclipse (about 10 days either side)", "sky only", False,
                    lambda chart, a=values: a))
    values = np.zeros(ND)
    for event in _ST:
        values += gauss(np.abs(JD - event["jd"]), 4.0)
    methods.append(("Any planet turning retrograde or direct (within about 4 days)", "sky only", False,
                    lambda chart, a=values: a))
    for mover in ("Mercury", "Venus", "Mars"):
        values = (SPD[:, bi[mover]] < 0).astype(float)
        methods.append((mover + " retrograde", "sky only", False,
                        lambda chart, a=values: a))
    values = (((POS[:, bi["Moon"]] - POS[:, bi["Sun"]]) % 360) < 180).astype(float)
    methods.append(("Waxing Moon (New to Full)", "sky only", False,
                    lambda chart, a=values: a))
    values = (WEEKDAY >= 5).astype(float)
    methods.append(("Control: weekend", "controls", False,
                    lambda chart, a=values: a))
    return methods


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--include-supplementary", action="store_true")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    event_rows = list(P.get("ranges") or P.get("events") or [])
    if args.include_supplementary:
        event_rows += list(P.get("supplementary", []))
    event_coords = normalize_windows(event_rows, IDX, ND)

    raw_quiet = list(P.get("quiet_intervals", []))
    quiet_coords = validate_quiet_windows(raw_quiet, IDX, ND, event_coords)
    quiet_status = (
        "OWNER_CONFIRMED_QUIET_INTERVALS_AVAILABLE"
        if quiet_coords else
        "NOT_TESTED_NO_OWNER_CONFIRMED_QUIET_INTERVALS"
    )

    chart = chart_of(REF)
    methods = []
    registry = all_methods()
    for name, family, time_sensitive, fn in registry:
        activation = np.asarray(fn(chart), dtype=float)
        for quantile in QUANTILES:
            alerts = alert_episodes(activation, quantile)
            episodes = alerts["episodes"]
            event_matched = sum(
                1 for lo, hi in episodes
                if any(not (hi < event_lo or lo > event_lo + event_len - 1)
                       for event_lo, event_len in event_coords)
            )
            events_hit = sum(
                1 for event_lo, event_len in event_coords
                if any(not (hi < event_lo or lo > event_lo + event_len - 1)
                       for lo, hi in episodes)
            )
            unmatched = len(episodes) - event_matched
            quiet_metrics = quiet_alert_metrics(alerts["mask"], episodes, quiet_coords, event_coords)
            methods.append({
                "name": name,
                "family": family,
                "birth_time_sensitive": bool(time_sensitive),
                "quantile": quantile,
                "threshold": alerts["threshold"],
                "alert_days": alerts["alert_days"],
                "alert_day_fraction": alerts["alert_day_fraction"],
                "nominal_alert_day_fraction": alerts["nominal_alert_day_fraction"],
                "alert_fraction_over_nominal": alerts["alert_fraction_over_nominal"],
                "episode_count": alerts["episode_count"],
                "median_episode_days": alerts["median_episode_days"],
                "longest_episode_days": alerts["longest_episode_days"],
                "event_matched_episodes": event_matched,
                "event_windows_with_any_alert": events_hit,
                "event_window_hit_fraction": events_hit / len(event_coords),
                "unmatched_episodes_not_classed_as_false_alarms": unmatched,
                "false_alarm_status": quiet_status,
                "confirmed_quiet_metrics": quiet_metrics,
                "episodes": [
                    {"start": ISO[lo], "end": ISO[hi]}
                    for lo, hi in episodes
                ],
            })

    output = {
        "status": "ALERT_BURDEN_EXECUTED",
        "event_count": len(event_coords),
        "event_window_width_days": [length for _, length in event_coords],
        "method_count": len(registry),
        "threshold_quantiles": list(QUANTILES),
        "threshold_definition": (
            "per-method quantiles of that method's full daily activation curve; "
            "ties at threshold are retained and realized alert-day fraction reported"
        ),
        "quiet_interval_status": quiet_status,
        "quiet_intervals_supplied": len(raw_quiet),
        "false_alarm_rule": (
            "Only alerts overlapping explicitly owner-confirmed quiet intervals "
            "are counted as false alerts. Unreported dates and unmatched alerts "
            "are not treated as quiet or false alarms."
        ),
        "methods": methods,
    }
    Path(args.output).write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": output["status"],
        "methods": len(registry),
        "thresholds": list(QUANTILES),
        "quiet_interval_status": quiet_status,
        "false_alarm_metrics_computed": bool(quiet_coords),
    }, indent=2))


if __name__ == "__main__":
    main()
