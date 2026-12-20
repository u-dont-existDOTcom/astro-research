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
