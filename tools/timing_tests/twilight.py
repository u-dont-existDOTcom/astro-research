"""Birth-phase bridges for the Kaala and Chakra sequences of BPHS 46.44–51."""
from fractions import Fraction as F

import numpy as np

from .albiruni_hour_return import horizon_bracket
from .bphs_kaala_dasha import build_kaala_dasha
from .bphs_chakra_dasha import build_chakra_dasha, start_sign_for_birth_phase
from .persian_firdaria import DOMICILES

HORIZONS = ("apparent_center", "geometric_center", "apparent_upper_limb")
SCALES = ("fixed_24min", "seasonal_half")
CLOCKS = {"savana_360": 360., "julian_36525": 365.25}
CLASSES = {"benefic": ("Jupiter", "Venus"), "malefic": ("Mars", "Saturn")}
FAMILIES = ("kaala", "chakra_forward", "chakra_reverse")


def phase(birth, bracket, scale):
    """Return the phase and elapsed ghatis. None means overlapping twilights.

    The day and night labels here follow Sharma. The multiplier is the
    same for both. Durations above the printed maxima are never clipped.
    """
    if scale not in SCALES:
        raise ValueError("explicit elapsed-time convention required")
    rise, setting, following = map(F, bracket)
    b = F(birth)
    if not rise < setting < following or not rise <= b < following:
        raise ValueError("birth must lie in the sunrise-to-sunrise interval")
    if b < setting:
        start, end, labels = rise, setting, ("khanda", "purna", "sudha")
    else:
        start, end, labels = setting, following, ("sudha", "mugdha", "khanda")
    rate = F(60) if scale == "fixed_24min" else F(30)/(end-start)
    length = (end-start)*rate
    if length < 10:
        return None
    x = (b-start)*rate
    if x < 5:
        return labels[0], 5+x
    if x >= length-5:
        return labels[2], x-(length-5)
    return labels[1], x-5


def roster():
    return [f"twilight/{family}/{horizon}/{scale}/{clock}/{kind}"
            for family in FAMILIES for horizon in HORIZONS for scale in SCALES
            for clock in CLOCKS for kind in CLASSES]


def assign(out, prefix, planets, lengths, ages, *, clocks=CLOCKS):
    """Sample complete single rotations only, in half-open periods."""
    stop = np.cumsum(np.asarray(lengths, dtype=float))
    if len(stop) != len(planets) or not len(stop) or not np.isfinite(stop).all():
        raise ValueError("one finite duration per actor required")
    if stop[0] <= 0 or np.any(np.diff(stop) <= 0):
        raise ValueError("durations must be positive")
    for key,days in clocks.items():
        index = np.searchsorted(stop*days, ages, side="right")
        if index[-1] >= len(stop):
            continue
        active = np.asarray(planets)[index]
        for kind,members in CLASSES.items():
            out[f"{prefix}/{key}/{kind}"] = np.isin(active, members)


def evaluate(birth_jd, ages, sidereal, brackets):
    a = np.asarray(ages, dtype=float)
    if (a.ndim != 1 or not len(a) or not np.isfinite(a).all()
            or np.any(np.diff(a) <= 0) or set(brackets) != set(HORIZONS)
            or any(not 0 <= v < 360 for v in sidereal.values())):
        raise ValueError("ordered samples, complete horizon keys and normalized coordinates required")
    values = dict.fromkeys(roster())
    evidence = {}
    if a[0] < 0:
        return values, {"coverage": "prebirth"}
    lagna = int(sidereal["ASC"]//30)
    lord = int(sidereal[DOMICILES[lagna]]//30)
    for h, bracket in brackets.items():
        for scale in SCALES:
            suffix = f"{h}/{scale}"
            info = None if bracket is None else phase(birth_jd, bracket, scale)
            if info is None:
                evidence[suffix] = {"coverage": "no_horizon" if bracket is None else "overlap"}
                continue
            tag, ghatis = info
            mode = {"purna":"day", "mugdha":"night"}.get(tag, "sandhya")
            first = start_sign_for_birth_phase(mode, lagna_sign=lagna, lagna_lord_sign=lord,
                                               second_house_sign=(lagna+1)%12)
            for direction in ("forward","reverse"):
                seq = build_chakra_dasha(first, direction=direction)
                assign(values, f"twilight/chakra_{direction}/{suffix}",
                       [DOMICILES[p.sign_index] for p in seq], [p.years for p in seq], a)
            row = dict(phase=tag, elapsed=float(ghatis), first_sign=first)
            evidence[suffix] = row
            if not 0 < ghatis <= (10 if mode == "sandhya" else 20):
                row["kaala"] = "zero_span" if ghatis == 0 else "beyond_printed_span"
                continue
            kaala = build_kaala_dasha(tag, float(ghatis))
            row["kaala"] = kaala.total_years
            assign(values, "twilight/kaala/"+suffix, [p.planet for p in kaala.periods],
                   [p.years for p in kaala.periods], a)
    return values, evidence


def brackets(jd, lat, lon):
    return {h: horizon_bracket(jd, lat, lon, h) for h in HORIZONS}
