"""Diagnostics for a fixed daily rule and an existing event chronology.

The sampling unit in the main replay is an event window. A single
long interval always contributes one mean, never a success for overlap.
"""
from collections import Counter
from fractions import Fraction
from math import comb
from numbers import Integral

import numpy as np

from .intervals import circular_shift_window_means


def _count(n):
    if isinstance(n, (bool, np.bool_)) or not isinstance(n, Integral) or n < 0:
        raise ValueError("expected a nonnegative integer")
    return int(n)


def hit_counts(days, marked, events):
    """Integer weights for the distribution of hits under uniform subsets."""
    n, m, k = map(_count, (days, marked, events))
    if m > n or k > n:
        raise ValueError("counts exceed days")
    return [comb(m, i)*comb(n-m, k-i) for i in range(k+1)]


def pattern(days, marked, events, hits):
    """One-sided conditional tail. Only meaningful for fully reported days."""
    w = hit_counts(days, marked, events)
    h = _count(hits)
    if h >= len(w) or w[h] == 0:
        raise ValueError("impossible hit count")
    return dict(configurations=sum(w), exact=w[h], at_least=sum(w[h:]),
                probability=sum(w[h:])/sum(w))


def _binary(series):
    x = np.asarray(series)
    if x.ndim != 1 or len(x) < 2 or not np.isin(x, (0, 1)).all():
        raise ValueError("expected a complete binary daily calendar")
    return x.astype(int)


def _indices(values, n):
    ids = [_count(i) for i in values]
    if not ids or max(ids) >= n or len(ids) != len(set(ids)):
        raise ValueError("nonempty distinct in-range dates required")
    return sorted(ids)


def stratified_tail(series, event_indices, strata):
    """Condition on the number of event dates in each stratum, without replacement."""
    x = _binary(series)
    ids = _indices(event_indices, len(x))
    if len(strata) != len(x):
        raise ValueError("one stratum per date required")
    total = Counter(strata)
    marked = Counter(s for s, hit in zip(strata, x, strict=True) if hit)
    selected = Counter(strata[i] for i in ids)
    mass = [1]
    expected = Fraction()
    for group, k in selected.items():
        n, m = total[group], marked[group]
        expected += Fraction(m*k, n)
        block = hit_counts(n, m, k)
        # Python integers avoid overflow of the combinatorial denominator.
        acc = [0]*(len(mass)+k)
        for j, weight in enumerate(mass):
            for i, v in enumerate(block):
                acc[j+i] += weight*v
        mass = acc
    h = int(x[ids].sum())
    return dict(strata_used=len(selected), events=len(ids), hits=h, expected=float(expected),
                masses=mass, configurations=sum(mass), at_least=sum(mass[h:]),
                probability=sum(mass[h:])/sum(mass))


def linked_weights(event_indices, gap):
    """Each chain of consecutive gaps at most gap days gets one total vote."""
    gap = _count(gap)
    groups = []
    for i, v in enumerate(event_indices):
        t = _count(v)
        if i and t <= event_indices[i-1]:
            raise ValueError("strictly increasing unique dates required")
        if not i or t-event_indices[i-1] > gap:
            groups.append([])
        groups[-1].append(i)
    if not groups:
        raise ValueError("no dates")
    weights = np.zeros(len(event_indices))
    for g in groups:
        weights[g] = 1/len(g)
    return weights


def shifted(series, windows, weights=None):
    """Exact circular replay. All shifts include the original at offset zero."""
    x = np.asarray(series, dtype=float)
    if x.ndim != 1 or len(x) < 2 or not np.isfinite(x).all():
        raise ValueError("one finite daily series required")
    w = np.ones(len(windows)) if weights is None else np.asarray(weights, dtype=float)
    if (not windows or w.shape != (len(windows),) or not np.isfinite(w).all()
            or np.any(w < 0) or w.sum() <= 0):
        raise ValueError("nonnegative weights with positive total required")
    table = circular_shift_window_means(x, windows, np.arange(len(x)))
    values = table @ (w/w.sum())
    tol = 64*np.finfo(float).eps*len(x)*max(1., float(np.max(abs(x))))
    higher = int((values > values[0]+tol).sum())
    ties = int((abs(values-values[0]) <= tol).sum())
    return dict(mean=float(values[0]), daily_mean=float(x.mean()), higher=higher,
                ties_including_observed=ties, at_least=higher+ties, offsets=len(x),
                tail=(higher+ties)/len(x), by_window=table[0].tolist())


def removal_bounds(events, hits, deleted):
    """Identification bounds if the number removed is known but their identity is not."""
    n, h, k = map(_count, (events, hits, deleted))
    if h > n or k >= n:
        raise ValueError("must keep at least one date")
    return dict(kept=n-k, minimum_hits=max(0, h-k), maximum_hits=min(h, n-k))


def importance_contrast(series, indices, ratings):
    """Compare higher- and lower-importance exact dates. Keep unrated dates out of both.

    Ratings are True (substantial impact), False (less impact) or None (unknown).
    Preserve the pairing between ratings and event dates in the supplied order.
    """
    x = _binary(series)
    ids = list(indices)
    _indices(ids, len(x))
    if len(ratings) != len(ids) or any(v is not None and type(v) is not bool for v in ratings):
        raise ValueError("supply a boolean or unknown per original date")
    groups = [[i for i, v in zip(ids, ratings, strict=True) if v is tag] for tag in (True, False)]
    totals = [len(g) for g in groups]
    hits = [int(x[g].sum()) for g in groups]
    r = dict(high=totals[0], lower=totals[1], unknown=len(ids)-sum(totals),
             high_hits=hits[0], lower_hits=hits[1], difference=None)
    if not all(totals):
        return r
    # Multiply the rate difference by the two denominators to compare integers.
    shifts = np.arange(len(x))
    counts = [sum(x[(shifts+i) % len(x)] for i in g) for g in groups]
    delta = counts[0]*totals[1]-counts[1]*totals[0]
    r.update(difference=float(delta[0]/(totals[0]*totals[1])),
             offsets_at_least=int((delta >= delta[0]).sum()), offsets=len(x),
             random_label_tail=pattern(sum(totals), sum(hits), totals[0], hits[0])["probability"])
    return r
