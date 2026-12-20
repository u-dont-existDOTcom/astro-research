"""Travelling Horse branches, Moon-only BodyGraph crossings and the solar Pulse."""
from math import floor
import numpy as np

from .hd_gene_keys_comparison import SPHERES

EXTRA = {
    "attraction": ("design", "moon"), "iq": ("personality", "venus"),
    "eq": ("personality", "mars"), "sq": ("design", "venus"),
    "core_vocation": ("design", "mars"), "culture": ("design", "jupiter"),
    "pearl": ("personality", "jupiter"), "creativity": ("design", "uranus"),
    "relating": ("personality", "mercury"), "stability": ("design", "saturn"),
}
HORSES = (2, 11, 8, 5)  # indexed by natal branch modulo four, Rat = 0
RESPONSES = ((11, 3, 7, 2), (8, 0, 4, 11), (5, 9, 1, 8), (2, 6, 10, 5))
MODES = ("noon", "duration")


def horse(seed, transits):
    """Year anchor in the text. Day anchor is a separate sensitivity."""
    if seed not in range(12):
        raise ValueError("invalid branch")
    a = np.asarray(transits)
    if a.ndim != 2 or a.shape[0] != 3 or not np.isin(a, range(12)).all():
        raise ValueError("year, month and day branch vectors required")
    i = int(seed) % 4
    h = HORSES[i]
    tests = {"arrival": a == h, "partner": a == (1-h) % 12,
             "response": np.isin(a, RESPONSES[i])}
    out = {}
    for name, hits in tests.items():
        for layer, active in zip(("year", "month", "day"), hits, strict=True):
            out[name+"/"+layer] = active
        out[name+"/two_layers"] = hits.sum(axis=0) >= 2
    return out


def durations(edges, longitude, origin, sectors):
    """Time per sector, sampled between actual local midnights.

    Restricted to the prograde Sun and Moon. Bisect each interior crossing
    until the remaining time bracket is shorter than 0.09 seconds.
    """
    t = np.asarray(edges, dtype=float)
    if (t.ndim != 1 or len(t) < 2 or not np.isfinite(t).all()
            or np.any(np.diff(t) <= 0) or np.any(np.diff(t) > 2)
            or sectors not in (64, 384)):
        raise ValueError("increasing civil edges and a gate or line wheel required")
    width = 360 / sectors
    phase = np.array([(longitude(float(z))-origin) % 360 for z in t])
    motion = np.diff(phase) % 360
    if not np.isfinite(phase).all() or np.any((motion <= 0) | (motion > 40)):
        raise ValueError("unsupported daily motion")
    out = np.zeros((len(t)-1, sectors))
    for i, distance in enumerate(motion):
        a, b = t[i], t[i+1]
        start = phase[i]
        previous = a
        k = floor(start/width)
        while (k+1)*width < start+distance:
            target = (k+1)*width-start
            lo, hi = previous, b
            while hi-lo > 1e-6:
                mid = (lo+hi)/2
                moved = (longitude(float(mid))-origin-start) % 360
                if not np.isfinite(moved):
                    raise ValueError("invalid intermediate longitude")
                if moved < target:
                    lo = mid
                else:
                    hi = mid
            cut = (lo+hi)/2
            out[i, k % sectors] += (cut-previous)/(b-a)
            previous = cut
            k += 1
        out[i, k % sectors] += (b-previous)/(b-a)
    if np.any(out < 0) or not np.allclose(out.sum(axis=1), 1, rtol=0, atol=1e-12):
        raise ArithmeticError("elapsed time did not partition the day")
    return out


def moon_table(gates, channels, centers):
    """Score a single added gate. An already-defined center never counts twice."""
    n = set(gates)
    if not n.issubset(range(1, 65)):
        raise ValueError("invalid natal gate")
    defined = {c for a, b, x, y in channels if {a, b} <= n for c in (x, y)}
    flags = {c: np.zeros(65, dtype=int) for c in centers}
    count = np.zeros(65, dtype=int)
    for a, b, x, y in channels:
        if (a in n) == (b in n):
            continue
        missing = b if a in n else a
        count[missing] += 1
        for c in (x, y):
            if c not in defined:
                flags[c][missing] = 1
    return {**{"center/"+str(c): v for c, v in flags.items()},
            "channels": count, "any_channel": count > 0,
            "centers": sum(flags.values()), "natal_gate": np.isin(np.arange(65), list(n))}


def targets(activations):
    out = {}
    for sphere, (side, body) in (SPHERES | EXTRA).items():
        rows = [a for a in activations if (a["side"], a["body"]) == (side, body)]
        if len(rows) != 1 or rows[0]["gate"] not in range(1, 65) or rows[0]["line"] not in range(1, 7):
            raise ValueError("unique valid gate and line required for "+sphere)
        out[sphere] = (rows[0]["gate"], rows[0]["line"])
    return out


def roster(centers):
    return {
        "horse": [f"horse/{seed}/{test}/{layer}" for seed in ("year", "day")
                  for test in ("arrival", "partner", "response")
                  for layer in ("year", "month", "day", "two_layers")],
        "moon": [f"moon/{mode}/{k}" for mode in MODES
                 for k in moon_table([], [], centers)],
        "pulse": [f"pulse/{mode}/{s}/{k}" for mode in MODES
                  for s in (EXTRA if mode == "noon" else SPHERES | EXTRA)
                  for k in ("key", "key_line")],
    }

def build_engine(edges, noon, transits, cached, longitude, natal):
    from hdmatch.chart.bodygraph import CHANNELS, Center
    from hdmatch.chart.rave_mandala import (
        RAVE_GATE_ORDER, RAVE_MANDALA_START_DEGREES, longitude_to_gate_line,
    )
    centers = tuple(Center)
    channels = [(c.gate_a, c.gate_b, c.center_a, c.center_b) for c in CHANNELS]
    order = np.asarray(RAVE_GATE_ORDER, dtype=int)
    if len(centers) != 9 or sorted(order.tolist()) != list(range(1, 65)):
        raise ValueError("unexpected wheel or center order")
    origin = RAVE_MANDALA_START_DEGREES
    solar = [longitude_to_gate_line(longitude("sun", float(t))) for t in noon]
    sun_gate = np.array([x.gate for x in solar])
    sun_line = np.array([x.line for x in solar])
    moon_gate = np.array([longitude_to_gate_line(longitude("moon", float(t))).gate for t in noon])
    if not np.array_equal(np.column_stack((sun_gate, moon_gate)), cached[:, :2]):
        raise RuntimeError("carrier order or gate convention changed")
    lunar = durations(edges, lambda t: longitude("moon", t), origin, 64)
    lines = durations(edges, lambda t: longitude("sun", t), origin, 384).reshape(-1, 64, 6)
    keys = lines.sum(axis=2)
    index = {int(g): i for i, g in enumerate(order)}

    def evaluate(c):
        out = {}
        for i, seed in ((0, "year"), (2, "day")):
            tests = horse(c["bazi"]["branches"][i], transits)
            out.update({f"horse/{seed}/{k}": v for k, v in tests.items()})
        hd = natal(c["bdt"])["hd"]
        table = moon_table(hd["gates"], channels, centers)
        scores = lunar @ np.column_stack([v[order] for v in table.values()])
        for j, (k, lookup) in enumerate(table.items()):
            out["moon/noon/"+k] = lookup[moon_gate]
            out["moon/duration/"+k] = scores[:, j]
        for s, (gate, line) in targets(hd["activations"]).items():
            i = index[gate]
            if s in EXTRA:  # the four original noon matches already exist
                out[f"pulse/noon/{s}/key"] = sun_gate == gate
                out[f"pulse/noon/{s}/key_line"] = (sun_gate == gate) & (sun_line == line)
            out[f"pulse/duration/{s}/key"] = keys[:, i]
            out[f"pulse/duration/{s}/key_line"] = lines[:, i, line-1]
        return out

    return roster(centers), evaluate
