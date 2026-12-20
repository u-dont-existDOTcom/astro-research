"""Keep a daily sign clock fixed while changing which four signs are active."""
from itertools import combinations

import numpy as np

from .intervals import circular_shift_window_means
from .persian_firdaria import DOMICILES

SETS = tuple(combinations(range(12), 4))
CLASSICAL = tuple(i for i, ruler in enumerate(DOMICILES) if ruler in ("Mars", "Saturn"))
ROTATIONS = tuple(tuple(sorted((s+i) % 12 for s in CLASSICAL)) for i in range(12))


def sign_screen(signs, windows):
    """Enumerate all same-size subsets on all shifts, including shift zero.

    Accumulate the mean exposure for each sign first. This keeps memory
    linear in calendar length without a calendar by 495 score matrix.
    """
    x = np.asarray(signs)
    if (x.ndim != 1 or len(x) < 2 or not np.issubdtype(x.dtype, np.integer)
            or np.any((x < 0) | (x >= 12))):
        raise ValueError("one zero-based zodiacal sign per day required")
    shifts = np.arange(len(x))
    mean = np.array([circular_shift_window_means(x == s, windows, shifts).mean(axis=1)
                     for s in range(12)])
    if not np.allclose(mean.sum(axis=0), 1, rtol=0, atol=1e-12):
        raise ArithmeticError("window exposure did not partition by sign")
    tol = 64*np.finfo(float).eps*len(x)
    days = np.bincount(x.astype(int), minlength=12)
    rows = []
    for choice in SETS:
        ids = list(choice)
        curve = mean[ids].sum(axis=0)
        lower = int(np.count_nonzero(curve < curve[0]-tol))
        rows.append(dict(signs=list(choice), positive_days=int(days[ids].sum()),
                         mean_exposure=float(curve[0]), lower=lower, rank=lower/len(x),
                         tied_shifts=int(np.count_nonzero(abs(curve-curve[0]) <= tol))-1))
    return rows


def compare(scores):
    """Compare like ranks, excluding the target from all alternative counts."""
    a = np.asarray(scores, dtype=float)
    if a.shape != (len(SETS),) or not np.isfinite(a).all() or np.any((a < 0) | (a > 1)):
        raise ValueError("one finite rank per four-sign set required")
    target = a[SETS.index(CLASSICAL)]
    def count(choices):
        other = a[[SETS.index(x) for x in choices if x != CLASSICAL]]
        return dict(others=len(other), higher=int(np.sum(other > target)),
                    tied=int(np.sum(other == target)), at_least=int(np.sum(other >= target)))
    return dict(classical_signs=list(CLASSICAL), rank=float(target),
                rotations=count(ROTATIONS), all_subsets=count(SETS))


def paired_coverage(first, second, windows):
    """Decompose agreement, retaining each original window's equal weight."""
    from .intervals import event_window_means

    a, b = np.asarray(first), np.asarray(second)
    if (a.ndim != 1 or b.shape != a.shape or len(a) < 2 or not windows
            or not np.isin(a, [0, 1]).all() or not np.isin(b, [0, 1]).all()):
        raise ValueError("two aligned binary daily tables and event windows required")
    a, b = a.astype(bool), b.astype(bool)
    cells = {"neither": ~a & ~b, "first_only": a & ~b,
             "second_only": ~a & b, "both": a & b}
    if not np.all(sum(cells.values()) == 1):
        raise ArithmeticError("overlap partition failed")
    report = {}
    for label, values in {**cells, "first": a, "second": b, "either": a | b}.items():
        exposure = event_window_means(values, windows)
        baseline = float(values.mean())
        observed = float(exposure.mean())
        report[label] = dict(days=int(values.sum()), calendar_fraction=baseline,
                             event_fraction=observed, by_window=exposure.tolist(),
                             ratio=observed/baseline if baseline else None)
    return report


def paired_screen(first, second, windows):
    """Apply one common four-sign set to both clocks. Keep the rates separate."""
    a, b = np.asarray(first), np.asarray(second)
    if (a.ndim != 1 or b.shape != a.shape or len(a) < 2
            or any(not np.issubdtype(x.dtype, np.integer) or np.any((x < 0) | (x >= 12))
                   for x in (a, b))):
        raise ValueError("two aligned zero-based daily sign tables required")
    n = len(a)
    shifts = np.arange(n)
    pair = 12*a.astype(int)+b.astype(int)
    # The same shift applies to each clock on every replay.
    table = np.array([circular_shift_window_means(pair == j, windows, shifts).mean(axis=1)
                      for j in range(144)]).reshape(12, 12, n)
    if not np.allclose(table.sum(axis=(0, 1)), 1, rtol=0, atol=1e-12):
        raise ArithmeticError("invalid pair partition")
    left, right = table.sum(axis=1), table.sum(axis=0)
    rates = np.bincount(pair, minlength=144).reshape(12, 12)/n
    rows = []
    tol = 64*np.finfo(float).eps*n
    best = np.zeros(n)
    for signs in SETS:
        ids = list(signs)
        p = left[ids].sum(axis=0)
        q = right[ids].sum(axis=0)
        joint = table[np.ix_(ids, ids)].sum(axis=(0, 1))
        cp, cq = rates[ids].sum(), rates[:, ids].sum()
        cj = rates[np.ix_(ids, ids)].sum()
        # Subtract whole-calendar covariance to express the difference in proportions.
        extra = joint-p*q-(cj-cp*cq)
        ranks = np.searchsorted(np.sort(joint), joint-tol, side="left")/n
        best = np.maximum(best, ranks)
        rows.append(dict(signs=ids, calendar=float(cj), observed=float(joint[0]),
                         expected_product=float(p[0]*q[0]), calendar_product=float(cp*cq),
                         rank=float(ranks[0]), excess=float(extra[0]),
                         excess_rank=float(np.count_nonzero(extra < extra[0]-tol)/n)))
    target = rows[SETS.index(CLASSICAL)]
    return dict(rows=rows, target=target, overlap=compare([r["rank"] for r in rows]),
                excess=compare([r["excess_rank"] for r in rows]),
                shifted_best_ge_classical=int(np.count_nonzero(best[1:] >= target["rank"])),
                shifted_best_ge_best=int(np.count_nonzero(best[1:] >= best[0])),
                other_offsets=n-1)
