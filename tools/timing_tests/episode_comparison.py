"""Compare event timing and sustained states without conflating their scores.

Each row is one daily series. Column zero of a shifted result is always
the recorded alignment. Replicate the entire search at every offset.
"""
from __future__ import annotations

import numpy as np
from scipy.stats import rankdata


def _matrix(x):
    a = np.asarray(x, dtype=float)
    if a.ndim != 2 or min(a.shape) == 0 or a.shape[1] < 2 or not np.isfinite(a).all():
        raise ValueError("finite nonempty candidate by date matrix required")
    return a


def daily_midrank(x):
    """Return percentiles with half the tied group below each observation."""
    a = _matrix(x)
    return (rankdata(a, axis=1, method="average") - .5) / a.shape[1]


def upper_count(x):
    """Count scores at least as large, including every tie and the score itself."""
    return rankdata(-_matrix(x), axis=1, method="max").astype(np.int64)


def alert_days(x, fraction):
    """Use at most the specified share of days. Never split a tied group."""
    if not 0 < fraction < 1:
        raise ValueError("fraction must be strictly between zero and one")
    a = _matrix(x)
    return upper_count(a) <= int(fraction * a.shape[1])


def shifted_means(x, windows):
    """Yield one matrix per inclusive (start index, length) input window."""
    a = _matrix(x)
    n = a.shape[1]
    if not windows:
        raise ValueError("at least one observation window required")
    sums = np.cumsum(np.concatenate([np.zeros((len(a), 1)), a, a], axis=1), axis=1)
    for start, length in windows:
        if (type(start) is not int or type(length) is not int or start < 0
                or length < 1 or start + length > n):
            raise ValueError("each unshifted window must lie inside the series")
        full = sums[:, length:length + n] - sums[:, :n]
        yield np.roll(full / length, -start, axis=1)


def weakest_contrast(x, high, low, comparisons=()):
    """Minimum high-minus-low across all pairs and named additional contrasts."""
    highs = np.minimum.reduce(list(shifted_means(x, high)))
    lows = np.maximum.reduce(list(shifted_means(x, low)))
    out = highs - lows
    for a, b in comparisons:
        left, right = shifted_means(x, [a, b])
        np.minimum(out, left - right, out=out)
    return out


def selection_count(x, decimals=10):
    """Smallest upper-tail count across candidates at each calendar offset.

    Use the elementwise minimum across batches. Count the offsets at most
    the observed minimum to assess the whole search. Rounding only affects
    the handling of numerical ties. No probability model is assumed.
    """
    if type(decimals) is not int or not 0 <= decimals <= 15:
        raise ValueError("specify a nonnegative decimal precision up to 15")
    return upper_count(np.round(_matrix(x), decimals=decimals)).min(axis=0)
