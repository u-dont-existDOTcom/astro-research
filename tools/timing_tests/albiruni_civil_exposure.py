"""Civil-day fractions for the existing al-Biruni §522 coordinate roster."""
from fractions import Fraction
import numpy as np

from .albiruni_revolutions import (
    CLASSES, CLOCKS, DAY_ORIGINS, DIRECTIONS, DOMICILES, LAYERS, SPHERES,
    SUB_PRINTED, sampled_roster, year_bounds,
)


def roster():
    return [k.replace("albiruni/", "biruni_fraction/", 1) for k in sampled_roster()]


def integrate(edges, boundaries, flags):
    """Mean of a piecewise constant indicator in each half-open bin."""
    e = np.asarray(edges, dtype=float)
    b = np.asarray(boundaries, dtype=float)
    x = np.asarray(flags, dtype=float)
    if (e.ndim != 1 or len(e) < 2 or not np.isfinite(e).all() or np.any(np.diff(e) <= 0)
            or b.ndim != 1 or len(b) < 2 or not np.isfinite(b).all() or np.any(np.diff(b) <= 0)
            or x.shape != (len(b)-1,) or not np.isin(x, (0, 1)).all()
            or e[0] < b[0] or e[-1] > b[-1]):
        raise ValueError("ordered, covered bins and one flag per interval required")
    idx = np.minimum(np.searchsorted(b, e, side="right")-1, len(x)-1)
    area = np.r_[0., np.cumsum(np.diff(b)*x)]
    result = np.diff(area[idx] + (e-b[idx])*x[idx]) / np.diff(e)
    # Same-interval bins have no fractional edges. Keep these exact.
    same = idx[:-1] == idx[1:]
    result[same] = x[idx[:-1][same]]
    if np.any((result < -1e-8) | (result > 1+1e-8)):
        raise ArithmeticError("invalid exposure")
    return np.clip(result, 0., 1.)


def nested(year_edges, clock):
    """Vectorized month/subperiod edges. Final subdivision takes any residual."""
    if clock not in CLOCKS:
        raise ValueError("unrecognized clock")
    y = np.asarray(year_edges, dtype=float)
    if (y.ndim != 1 or len(y) < 2 or not np.isfinite(y).all()
            or y[0] != 0 or np.any(np.diff(y) <= 0)):
        raise ValueError("annual intervals must start at birth")
    months = np.r_[(y[:-1,None] + np.diff(y)[:,None]*(np.arange(13)/13.)).ravel(), y[-1]]
    if clock == "printed_last_sub_reconciled":
        expected = float(year_bounds(0, clock)[1])
        if not np.allclose(np.diff(y), expected, rtol=0, atol=1e-9):
            raise ValueError("printed span required")
        width = float(SUB_PRINTED)
    else:
        width = np.diff(months)[:,None] / 13.
    subs = np.r_[(months[:-1,None] + width*np.arange(13)).ravel(), y[-1]]
    return months, subs


def curves(ascendant, elapsed_edges, *, returns=None):
    e = np.asarray(elapsed_edges, dtype=float)
    if (e.ndim != 1 or len(e) < 2 or not np.isfinite(e).all() or np.any(np.diff(e) <= 0)
            or not np.isfinite(ascendant) or not 0 <= ascendant < 360):
        raise ValueError("ordered elapsed-day edges and normalized ascendant required")
    out = dict.fromkeys(roster())
    if e[0] < 0:
        return out
    a = int(ascendant//30)
    dom = np.asarray(DOMICILES)
    seed = SPHERES.index(DOMICILES[a])

    def record(name, bounds, rulers):
        for key, members in CLASSES.items():
            out[f"biruni_fraction/{name}/{key}"] = integrate(e, bounds, np.isin(rulers, members))

    for clock in CLOCKS:
        if clock == "external_return_equal":
            if returns is None:
                continue
            if not all(type(t) in (int, Fraction) for t in returns):
                raise ValueError("exact return offsets required")
            y = np.asarray(returns, dtype=float)
        else:
            width = float(year_bounds(0, clock)[1])
            y = np.arange(int(e[-1]//width) + 2)*width
        months, subs = nested(y, clock)
        n = np.arange(len(y)-1)
        year = (a+n) % 12
        month = (np.repeat(year, 13) + np.tile(np.arange(13), len(n))) % 12
        sub = (np.repeat(month, 13) + np.tile(np.arange(13), len(month))) % 12
        for layer, bounds, actors in zip(LAYERS, (y, y, months, subs),
                (np.asarray(SPHERES)[(seed+n)%7], dom[year], dom[month], dom[sub]), strict=True):
            record(clock+"/"+layer, bounds, actors)

    days = np.arange(int(e[0]), int(e[-1])+2)
    q, r = divmod(days[:-1], 7)
    week = (a+q) % 12
    record("weekly_sign", days, dom[week])
    for origin in DAY_ORIGINS:
        for direction in DIRECTIONS:
            sign = (week if origin == "week_sign" else a) + (r if direction == "forward" else -r)
            record(f"daily_sign/{origin}/{direction}", days, dom[sign % 12])
    return out
