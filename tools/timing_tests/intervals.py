"""Interval-aware event scoring and conservative alert/quiet-window utilities.

All windows are inclusive. Every event receives equal weight regardless of
window width. Circular shifts move every window by the same offset, preserving
window widths and relative event clustering.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

import numpy as np


def normalize_windows(
    windows: Sequence[Mapping[str, Any]],
    date_index: Mapping[str, int],
    n_days: int,
) -> list[tuple[int, int]]:
    """Return (start_index, inclusive_length) pairs for dated event windows."""
    if not windows:
        raise ValueError("at least one event window is required")
    result: list[tuple[int, int]] = []
    for i, window in enumerate(windows):
        start = window.get("start") or window.get("date")
        end = window.get("end") or start
        if not isinstance(start, str) or not isinstance(end, str):
            raise ValueError(f"window {i} needs ISO start/end dates")
        if start > end:
            raise ValueError(f"window {i} starts after it ends")
        if start not in date_index or end not in date_index:
            raise ValueError(f"window {i} falls outside the daily table")
        lo, hi = int(date_index[start]), int(date_index[end])
        if lo < 0 or hi >= n_days or hi < lo:
            raise ValueError(f"window {i} has invalid daily-table bounds")
        result.append((lo, hi - lo + 1))
    return result


def event_window_means(
    activation: Sequence[float] | np.ndarray,
    windows: Sequence[tuple[int, int]],
) -> np.ndarray:
    """Mean activation in each event window; events are equally weighted later."""
    values = np.asarray(activation, dtype=float)
    if values.ndim != 1 or not np.isfinite(values).all():
        raise ValueError("activation must be a finite one-dimensional array")
    if not windows:
        raise ValueError("at least one event window is required")
    n_days = len(values)
    out = []
    for start, length in windows:
        if start < 0 or length < 1 or start + length > n_days:
            raise ValueError("event window is outside the activation array")
        out.append(float(values[start:start + length].mean()))
    return np.asarray(out, dtype=float)


def circular_shift_window_means(
    activation: Sequence[float] | np.ndarray,
    windows: Sequence[tuple[int, int]],
    shifts: Sequence[int] | np.ndarray,
) -> np.ndarray:
    """Return [shift, event] means after moving all windows by the same offset."""
    values = np.asarray(activation, dtype=float)
    shift_values = np.asarray(shifts, dtype=int)
    if values.ndim != 1 or not np.isfinite(values).all():
        raise ValueError("activation must be a finite one-dimensional array")
    if shift_values.ndim != 1:
        raise ValueError("shifts must be one-dimensional")
    if not windows:
        raise ValueError("at least one event window is required")
    n_days = len(values)
    starts = np.asarray([s for s, _ in windows], dtype=int)
    lengths = np.asarray([n for _, n in windows], dtype=int)
    if np.any(starts < 0) or np.any(lengths < 1) or np.any(starts + lengths > n_days):
        raise ValueError("event window is outside the activation array")
    if np.any(lengths > n_days):
        raise ValueError("event window cannot exceed the full daily table")
    if np.any(shift_values < 0) or np.any(shift_values >= n_days):
        raise ValueError("circular shifts must be within the daily table")

    doubled = np.concatenate((values, values))
    prefix = np.concatenate(([0.0], np.cumsum(doubled, dtype=float)))
    shifted_starts = (starts[None, :] + shift_values[:, None]) % n_days
    shifted_ends = shifted_starts + lengths[None, :]
    sums = prefix[shifted_ends] - prefix[shifted_starts]
    return sums / lengths[None, :]


def score_activation(
    activation: Sequence[float] | np.ndarray,
    windows: Sequence[tuple[int, int]],
    shifts: Sequence[int] | np.ndarray,
) -> dict[str, Any]:
    """Score equal-weight event-window activation against shared circular shifts."""
    observed_by_event = event_window_means(activation, windows)
    null_by_shift_event = circular_shift_window_means(activation, windows, shifts)
    observed = float(observed_by_event.mean())
    null = null_by_shift_event.mean(axis=1)
    null_mean = float(null.mean())
    null_sd = float(null.std())
    z = (observed - null_mean) / (null_sd if null_sd else 1e-9)
    null_z = (null - null_mean) / (null_sd if null_sd else 1e-9)
    return {
        "observed_mean": observed,
        "null_mean": null_mean,
        "null_sd": null_sd,
        "z": float(z),
        "raw_p": float((null >= observed).mean()),
        "event_window_means": observed_by_event.tolist(),
        "null_scores": null.tolist(),
        "null_z": null_z.tolist(),
    }


def alert_episodes(
    activation: Sequence[float] | np.ndarray,
    quantile: float,
) -> dict[str, Any]:
    """Turn a predeclared activation quantile into contiguous alert episodes.

    Constant curves produce no alerts. Ties at the threshold are retained and
    the realized alert-day fraction is reported rather than hidden.
    """
    values = np.asarray(activation, dtype=float)
    if values.ndim != 1 or not len(values) or not np.isfinite(values).all():
        raise ValueError("activation must be a non-empty finite one-dimensional array")
    if not 0.0 < quantile < 1.0:
        raise ValueError("quantile must be strictly between zero and one")
    threshold = float(np.quantile(values, quantile, method="higher"))
    if float(values.max()) == float(values.min()):
        mask = np.zeros(len(values), dtype=bool)
    else:
        mask = values >= threshold
    padded = np.concatenate(([False], mask, [False]))
    changes = np.diff(padded.astype(np.int8))
    starts = np.flatnonzero(changes == 1)
    ends = np.flatnonzero(changes == -1) - 1
    episodes = [(int(a), int(b)) for a, b in zip(starts, ends)]
    lengths = [b - a + 1 for a, b in episodes]
    return {
        "quantile": float(quantile),
        "threshold": threshold,
        "alert_days": int(mask.sum()),
        "alert_day_fraction": float(mask.mean()),
        "nominal_alert_day_fraction": float(1.0 - quantile),
        "alert_fraction_over_nominal": (
            float(mask.mean() / (1.0 - quantile)) if quantile < 1.0 else None
        ),
        "episode_count": len(episodes),
        "median_episode_days": float(np.median(lengths)) if lengths else 0.0,
        "longest_episode_days": max(lengths, default=0),
        "episodes": episodes,
        "mask": mask,
    }


def validate_quiet_windows(
    quiet_windows: Sequence[Mapping[str, Any]],
    date_index: Mapping[str, int],
    n_days: int,
    event_windows: Sequence[tuple[int, int]],
) -> list[tuple[int, int]]:
    """Accept only explicitly owner-confirmed quiet periods disjoint from events."""
    if not quiet_windows:
        return []
    result: list[tuple[int, int]] = []
    for i, window in enumerate(quiet_windows):
        if window.get("status") != "owner_confirmed_quiet":
            raise ValueError(f"quiet window {i} is not explicitly owner-confirmed")
        if window.get("confirmed_by") != "owner":
            raise ValueError(f"quiet window {i} must be confirmed by the owner")
        if not str(window.get("source", "")).strip():
            raise ValueError(f"quiet window {i} needs a recall/source note")
        start, end = window.get("start"), window.get("end")
        if not isinstance(start, str) or not isinstance(end, str) or start > end:
            raise ValueError(f"quiet window {i} needs valid ISO start/end dates")
        if start not in date_index or end not in date_index:
            raise ValueError(f"quiet window {i} falls outside the daily table")
        lo, hi = int(date_index[start]), int(date_index[end])
        if lo < 0 or hi >= n_days or hi < lo:
            raise ValueError(f"quiet window {i} has invalid bounds")
        if any(not (hi < e_start or lo > e_start + e_length - 1)
               for e_start, e_length in event_windows):
            raise ValueError(f"quiet window {i} overlaps a scored event window")
        if any(not (hi < q_start or lo > q_end) for q_start, q_end in result):
            raise ValueError(f"quiet window {i} overlaps another quiet window")
        result.append((lo, hi))
    return result


def quiet_alert_metrics(
    alert_mask: Sequence[bool] | np.ndarray,
    alert_episodes_: Sequence[tuple[int, int]],
    quiet_windows: Sequence[tuple[int, int]],
    event_windows: Sequence[tuple[int, int]] = (),
) -> dict[str, Any] | None:
    """Measure alert runs clipped to each owner-confirmed quiet interval.

    A global alert run that crosses an event does not erase alerts inside a
    separately confirmed quiet interval. Runs are counted within each quiet
    interval; event overlap is retained as a diagnostic, not used to excuse
    quiet-period alert days.
    """
    if not quiet_windows:
        return None
    mask = np.asarray(alert_mask, dtype=bool)
    if mask.ndim != 1:
        raise ValueError("alert mask must be one-dimensional")
    total_days = 0
    alert_days = 0
    intervals_hit = 0
    quiet_alert_runs = 0
    quiet_global_episode_indices: set[int] = set()
    event_global_episode_indices: set[int] = set()

    for lo, hi in quiet_windows:
        if lo < 0 or hi >= len(mask) or hi < lo:
            raise ValueError("quiet window is outside the alert mask")
        segment = mask[lo:hi + 1]
        total_days += len(segment)
        alert_days += int(segment.sum())
        if segment.any():
            intervals_hit += 1
        padded = np.concatenate(([False], segment, [False]))
        changes = np.diff(padded.astype(np.int8))
        quiet_alert_runs += int((changes == 1).sum())
        for i, (ep_lo, ep_hi) in enumerate(alert_episodes_):
            if not (ep_hi < lo or ep_lo > hi):
                quiet_global_episode_indices.add(i)

    for i, (ep_lo, ep_hi) in enumerate(alert_episodes_):
        if any(not (ep_hi < event_start or ep_lo > event_start + event_length - 1)
               for event_start, event_length in event_windows):
            event_global_episode_indices.add(i)

    quiet_event_spanning = quiet_global_episode_indices & event_global_episode_indices
    exposure_years = total_days / 365.2425
    return {
        "quiet_intervals": len(quiet_windows),
        "quiet_intervals_with_alert": intervals_hit,
        "quiet_interval_alert_fraction": intervals_hit / len(quiet_windows),
        "quiet_days": total_days,
        "quiet_days_with_alert": alert_days,
        "quiet_day_alert_fraction": alert_days / total_days if total_days else 0.0,
        "quiet_alert_episodes": quiet_alert_runs,
        "quiet_global_episodes_also_overlapping_scored_events": len(quiet_event_spanning),
        "quiet_exposure_years": exposure_years,
        "false_alert_episodes_per_confirmed_quiet_year": (
            quiet_alert_runs / exposure_years if exposure_years else None
        ),
    }


def compare_decoy_scores(
    person_scores: Sequence[float] | np.ndarray,
    decoy_scores: Sequence[Sequence[float]] | np.ndarray,
    names: Sequence[str],
    families: Sequence[str],
) -> dict[str, Any]:
    """Compare reference-chart method scores with matched decoy-chart scores.

    The best-of-all-methods statistic is compared with the decoys' own best
    score, so this comparison includes the method-search advantage.
    """
    person = np.asarray(person_scores, dtype=float)
    decoys = np.asarray(decoy_scores, dtype=float)
    if person.ndim != 1 or decoys.ndim != 2 or decoys.shape[1] != len(person):
        raise ValueError("decoy score dimensions do not match the reference scores")
    if len(names) != len(person) or len(families) != len(person):
        raise ValueError("method names/families do not match score columns")
    if not len(decoys) or not np.isfinite(person).all() or not np.isfinite(decoys).all():
        raise ValueError("decoy scores must be non-empty and finite")

    def metric(ref_value: float, values: np.ndarray) -> dict[str, float | int]:
        return {
            "person": float(ref_value),
            "decoy_mean": float(values.mean()),
            "decoy_median": float(np.median(values)),
            "decoy_95th_percentile": float(np.quantile(values, 0.95)),
            "share_of_decoys_at_or_above": float((values >= ref_value).mean()),
            "share_of_decoys_below": float((values < ref_value).mean()),
            "rank_among_person_and_decoys": int(1 + (values > ref_value).sum()),
        }

    per_family = {}
    for family in sorted(set(families)):
        columns = [i for i, value in enumerate(families) if value == family]
        ref = float(person[columns].mean())
        values = decoys[:, columns].mean(axis=1)
        per_family[family] = metric(ref, values)

    per_technique = []
    for i, name in enumerate(names):
        item = {"name": name, "family": families[i], **metric(float(person[i]), decoys[:, i])}
        per_technique.append(item)
    per_technique.sort(key=lambda x: (x["share_of_decoys_at_or_above"], -x["person"]))

    return {
        "decoys": int(len(decoys)),
        "mean_z_over_all_techniques": metric(float(person.mean()), decoys.mean(axis=1)),
        "best_single_technique": metric(float(person.max()), decoys.max(axis=1)),
        "best_single_technique_name": str(names[int(person.argmax())]),
        "techniques_over_z_1_645": metric(
            float((person > 1.645).sum()),
            (decoys > 1.645).sum(axis=1).astype(float),
        ),
        "by_family": per_family,
        "per_technique": per_technique,
    }
