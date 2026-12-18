"""Source-neutral exposure/burden diagnostics for fixed-denominator Lilly curves.

All dates are discrete daily-bin indices. The statistical object is descriptive
mean activation or realized alert occupancy, not a calibrated probability or an
event-specific, historical, or causal judgment.
"""
from __future__ import annotations

from numbers import Integral
import numpy as np

from .intervals import (
    alert_episodes, event_window_means, normalize_windows,
    quiet_alert_metrics, validate_quiet_windows,
)

QUANTILES = (0.95, 0.99)


def _check_pairs(windows, n_days, *, event_length=False):
    """Validate exact integer pairs; convert to inclusive endpoint coordinates."""
    result = []
    for left, second in windows:
        if any(not isinstance(v, Integral) or isinstance(v, (bool, np.bool_))
               for v in (left, second)):
            raise ValueError("daily windows need integer coordinates")
        left, second = int(left), int(second)
        right = left + second - 1 if event_length else second
        if left < 0 or right < left or right >= n_days:
            raise ValueError("window falls outside the daily curve")
        result.append((left, right))
    return result


def _mask(spans, n_days, *, disjoint=False):
    mask = np.zeros(n_days, dtype=bool)
    for lo, hi in spans:
        if disjoint and mask[lo:hi + 1].any():
            raise ValueError("overlapping quiet or uncertain intervals")
        mask[lo:hi + 1] = True
    return mask


def _day_exposure(curve, mask):
    n = int(mask.sum())
    return {
        "days": n,
        "activation_day_equivalents": float(curve[mask].sum()) if n else None,
        "mean_activation": float(curve[mask].mean()) if n else None,
    }


def _minus(a, b):
    return None if a is None or b is None else a - b


def curve_quiet_exposure(activation, event_windows, quiet_windows=(), uncertain_windows=(),
                         *, quantiles=QUANTILES):
    """Descriptive exposure for explicitly disjoint event, quiet, and uncertain bins.

    Events use (start, length); confirmed quiet and explicit uncertain windows use
    inclusive (start, end). Event overlap is allowed: each event is weighted equally
    and the separate day metric counts each date once. Quiet and uncertain windows
    must be individually disjoint, and all three categories mutually disjoint.
    This coordinate-level function assumes quiet windows were already confirmed;
    use record_curve_quiet_exposure to validate owner-confirmed dated inputs.
    """
    curve = np.asarray(activation, dtype=float)
    if (curve.ndim != 1 or not len(curve) or not np.isfinite(curve).all()
            or np.any(curve < 0) or np.any(curve > 1)):
        raise ValueError("finite normalized activation in [0,1] required")
    n = len(curve)
    # Tuples are materialized once so generators work for both validation and scoring.
    events = _check_pairs(event_windows, n, event_length=True)
    quiet = _check_pairs(quiet_windows, n)
    uncertain = _check_pairs(uncertain_windows, n)
    if not events:
        raise ValueError("at least one event window required")
    em = _mask(events, n)
    qm = _mask(quiet, n, disjoint=True)
    um = _mask(uncertain, n, disjoint=True)
    if (em & qm).any() or (em & um).any() or (qm & um).any():
        raise ValueError("event, confirmed quiet and explicit uncertain ranges must be disjoint")
    remainder = ~(em | qm | um)
    q = tuple(quantiles)
    if (any(not np.isfinite(x) or not 0 < x < 1 for x in q)
            or len(set(q)) != len(q)):
        raise ValueError("distinct quantiles strictly inside (0,1) required")
    e_coords = [(a, b-a+1) for a, b in events]
    q_coords = [(a, b-a+1) for a, b in quiet]
    e_means = event_window_means(curve, e_coords)
    q_means = event_window_means(curve, q_coords) if quiet else None
    e_mean = float(e_means.mean())
    q_mean = float(q_means.mean()) if q_means is not None else None
    e_days = _day_exposure(curve, em)
    q_days = _day_exposure(curve, qm)
    out = {
        "n_days": n,
        "event": {"count": len(events), "per_window_mean": e_means.tolist(),
                  "equal_window_mean": e_mean, **e_days},
        "confirmed_quiet": ({"count": len(quiet), "per_window_mean": q_means.tolist(),
                            "equal_window_mean": q_mean, **q_days} if quiet else None),
        "explicit_uncertain": _day_exposure(curve, um),
        "unrecorded": _day_exposure(curve, remainder),
        "event_equal_window_minus_quiet_day_mean": _minus(e_mean, q_days["mean_activation"]),
        "event_equal_window_minus_quiet_equal_window_mean": _minus(e_mean, q_mean),
        "event_union_day_minus_quiet_day_mean": _minus(e_days["mean_activation"], q_days["mean_activation"]),
        "alert_diagnostics": [],
    }
    for quantile in q:
        a = alert_episodes(curve, float(quantile))
        mask = a.pop("mask")
        ew = event_window_means(mask.astype(float), e_coords)
        qm_alerts = quiet_alert_metrics(mask, a["episodes"], quiet, e_coords)
        out["alert_diagnostics"].append({
            **a,
            "event_windows_with_alert": int((ew > 0).sum()),
            "event_window_hit_fraction": float((ew > 0).mean()),
            "event_equal_window_alert_fraction": float(ew.mean()),
            "event_union_day_alert_fraction": float(mask[em].mean()),
            "confirmed_quiet_metrics": qm_alerts,
            "event_window_alert_fraction_minus_quiet_day_fraction": _minus(
                float(ew.mean()), None if qm_alerts is None else qm_alerts["quiet_day_alert_fraction"]),
            "explicit_uncertain_alert_days": int(mask[um].sum()),
            "unrecorded_alert_days": int(mask[remainder].sum()),
        })
    return out


def record_curve_quiet_exposure(activation, date_index, event_rows, quiet_rows=(),
                                uncertain_rows=(), *, quantiles=QUANTILES):
    """Validate dated record ranges; no implicit quiet from dates without events.

    Quiet rows must pass the existing owner-confirmation/source-note checks.
    Explicit uncertain rows are merely excluded ranges, not evidence of quiet
    or event occurrence. They use the same inclusive start/end date structure.
    """
    curve = np.asarray(activation, dtype=float)
    if curve.ndim != 1 or not len(curve):
        raise ValueError("nonempty one-dimensional curve required")
    n = len(curve)
    events = normalize_windows(event_rows, date_index, n)
    quiet = validate_quiet_windows(quiet_rows, date_index, n, events)
    uncertain = [(a, a+k-1) for a,k in normalize_windows(uncertain_rows, date_index,n)] if uncertain_rows else []
    return curve_quiet_exposure(curve, events, quiet, uncertain, quantiles=quantiles)
