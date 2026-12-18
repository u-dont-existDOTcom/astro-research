"""Frozen timing-only pilot: same supplied modern angular arcs, six clock keys.

No event interpretation, legacy registry mutation, or implicit private input.
"""
from __future__ import annotations

import math
import numpy as np

from .lilly_primary_direction_keys import (
    MAGINUS_CELLS, NAIBOD_ARCSECONDS, maginus_table_key,
    maginus_annual_key,
)
from .intervals import event_window_means, circular_shift_window_means

YEAR_DAYS = 365.24219
SIGMA_DAYS = 45.0
MARGIN_DAYS = 200.0
CANDIDATES = (
    "pd_ptolemy_modern_clock", "pd_naibod_legacy_clock",
    "pd_naibod_3548_seconds", "pd_maginus_direct_ra",
    "pd_maginus_p711_full", "pd_maginus_p711_truncated",
)


def _degrees(value):
    value = float(value)
    if not math.isfinite(value) or not 0 <= value < 360:
        raise ValueError("finite degree coordinate in [0, 360) required")
    return value


def rate_candidates(sun_longitude, sun_ra_birth, sun_ra_next_same_hour):
    """Degrees/nominal year; input coordinates in degrees.

    Modern explicit conventions: floor ecliptic arcminutes, nearest
    whole RA arcsecond (half up), modulo wrap after quantization.
    None means unresolved source cell or unavailable RA input, not zero.
    """
    rates = dict.fromkeys(CANDIDATES)
    rates[CANDIDATES[0]] = 1.0
    rates[CANDIDATES[1]] = 0.98564733
    rates[CANDIDATES[2]] = NAIBOD_ARCSECONDS / 3600
    if sun_ra_birth is not None and sun_ra_next_same_hour is not None:
        a, b = (math.floor(_degrees(x) * 3600 + .5) % (360 * 3600)
                for x in (sun_ra_birth, sun_ra_next_same_hour))
        rates[CANDIDATES[3]] = maginus_annual_key(a, b) / 3600
    if sun_longitude is not None:
        sign, arcminutes = divmod(math.floor(_degrees(sun_longitude) * 60), 1800)
        degree, minute = divmod(arcminutes, 60)
        if (sign, degree + (minute > 30)) in MAGINUS_CELLS:
            for ident, omit in zip(CANDIDATES[4:], (False, True)):
                rates[ident] = maginus_table_key(sign, arcminutes, omit_seconds=omit) / 3600
    return rates


def activation_curve(arcs, birth_jd, day_jd, rate):
    """Same Gaussian, horizon filter, calendar scale as legacy pd()."""
    if rate is None:
        return None
    arcs = np.asarray(arcs, dtype=float)
    days = np.asarray(day_jd, dtype=float)
    if (arcs.ndim != 1 or not np.isfinite(arcs).all()
            or np.any((arcs < 0) | (arcs >= 360))
            or days.ndim != 1 or not len(days) or not np.isfinite(days).all()
            or np.any(np.diff(days) <= 0) or not math.isfinite(birth_jd)
            or not math.isfinite(rate) or rate <= 0):
        raise ValueError("invalid arc, day grid, birth or rate")
    dates = birth_jd + arcs / rate * YEAR_DAYS
    dates = dates[(dates > days[0] - MARGIN_DAYS) & (dates < days[-1] + MARGIN_DAYS)]
    return np.exp(-.5 * ((days[:, None] - dates[None, :]) / SIGMA_DAYS)**2).sum(axis=1)


def score_curve(curve, windows, shifts):
    """Descriptive common-shift score, not an exchangeability-calibrated p-value.

    Center and scale before prefix sums. A flat curve or degenerate null
    cannot be ranked. The tolerance addresses floating-point cancellation.
    """
    if curve is None:
        return {"status": "source_unavailable"}
    values = np.asarray(curve, dtype=float)
    shifts = np.asarray(shifts)
    if (values.ndim != 1 or not len(values) or not np.isfinite(values).all()
            or shifts.ndim != 1 or len(shifts) < 2
            or not np.issubdtype(shifts.dtype, np.integer)
            or np.any(shifts <= 0) or np.any(shifts >= len(values))
            or len(np.unique(shifts)) != len(shifts)):
        raise ValueError("finite curve and distinct nonzero shared shifts required")
    observed_abs = float(event_window_means(values, windows).mean())
    scale = float(np.max(np.abs(values)))
    if scale == 0:
        return {"status": "constant_curve", "observed_mean": observed_abs,
                "excess_mean": 0.0, "null_excess": [0.0] * len(shifts)}
    centered = values / scale
    centered -= centered[0]
    tolerance = 64 * np.finfo(float).eps * len(values)
    if float(np.ptp(centered)) <= tolerance:
        return {"status": "constant_curve", "observed_mean": observed_abs,
                "excess_mean": 0.0, "null_excess": [0.0] * len(shifts)}
    obs = float(event_window_means(centered, windows).mean())
    null = circular_shift_window_means(centered, windows, shifts).mean(axis=1)
    mean, sd = float(null.mean()), float(null.std())
    # Raw excess remains defined when no standardized score exists.
    # Use unscaled activation units; identical number of direction arcs
    # is a prerequisite for this comparison across charts.
    excess = float((obs - mean) * scale)
    null_excess = ((null - mean) * scale).tolist()
    raw = {"observed_mean": observed_abs, "excess_mean": excess, "null_excess": null_excess}
    if sd <= tolerance:
        return {"status": "degenerate_shift_distribution", **raw}
    z = (obs - mean) / sd
    return {"status": "rankable", **raw,
            "z": z, "shift_exceedance": float(np.mean(null >= obs - tolerance)),
            "null_z": ((null - mean) / sd).tolist()}


def compare_charts(curve_rows, windows, shifts):
    """Complete rectangular comparison; report every excluded cell.

    Each row uses the exact same named candidate set and event shifts.
    The standardized diagnostic requires a rectangular rankable subset;
    raw excess additionally retains flat curves for source-complete arms.
    All curves must use the same geometry, arc count and activation scale.
    """
    if len(curve_rows) < 2 or any(set(row) != set(CANDIDATES) for row in curve_rows):
        raise ValueError("reference and decoys must supply all frozen candidates")
    scores = [{key: score_curve(row[key], windows, shifts) for key in CANDIDATES}
              for row in curve_rows]
    eligible = [key for key in CANDIDATES
                if all(row[key]["status"] == "rankable" for row in scores)]
    available = [key for key in CANDIDATES
                 if all(row[key]["status"] != "source_unavailable" for row in scores)]
    result = {"eligible": eligible, "source_complete": available, "scores": scores}
    if eligible:
        max_z = [max(row[key]["z"] for key in eligible) for row in scores]
        reference_null_max = np.max([scores[0][key]["null_z"] for key in eligible], axis=0)
        result.update(standardized_status="compared", max_z_by_chart=max_z,
                      reference_max_shift_exceedance=float(np.mean(reference_null_max >= max_z[0] - 1e-10)),
                      decoy_max_at_least_reference=sum(x >= max_z[0] - 1e-10 for x in max_z[1:]))
    else:
        result["standardized_status"] = "no_common_rankable_candidate"
    if not available:
        result["status"] = "no_common_source_candidate"
        return result
    # A zero/flat curve contributes exactly zero raw excess instead of
    # invalidating the entire arm across charts. Never manufacture a z.
    # Unlike the standardized diagnostic, this common-source statistic
    # retains empty (no activation within horizon) charts.
    maxima = [max(row[key]["excess_mean"] for key in available) for row in scores]
    null_max = np.max([scores[0][key]["null_excess"] for key in available], axis=0)
    result.update(status="compared", max_excess_by_chart=maxima,
                  reference_max_excess_shift_exceedance=float(np.mean(null_max >= maxima[0] - 1e-10)),
                  decoy_max_excess_at_least_reference=sum(x >= maxima[0] - 1e-10 for x in maxima[1:]))
    return result
