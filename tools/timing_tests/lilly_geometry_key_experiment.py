"""Primary-direction geometry x key experiment with explicit fixed rosters.

No private imports. Position circles and all six clocks are reused from the
source-qualified modules; tested families are modern arithmetic hypotheses.
"""
from __future__ import annotations

from itertools import product
import numpy as np

from .lilly_position_circle import ecliptic_to_equatorial, position_coordinate, fixed_pole_arc, regiomontanus_signed_pole
from .lilly_key_comparison import CANDIDATES, activation_curve, score_curve

NONANGULAR = tuple(
    f"nonangular_{pole}_{latitude}_{direction}"
    for pole, latitude, direction in product(
        ("equatorial", "regiomontanus"), ("body", "zero_latitude"), ("forward", "converse")
    )
)
GEOMETRIES = ("angular_legacy10", "angular_strict7") + NONANGULAR
ARMS = tuple(f"{g}/{k}" for g in GEOMETRIES for k in CANDIDATES)
EXPECTED = dict.fromkeys(NONANGULAR, 19) | {"angular_legacy10": 40, "angular_strict7": 28}
MISSING = {"geometry_unavailable", "clock_unavailable", "geometry_and_clock_unavailable"}


def geometry_arcs(ra, declination, longitude, *, armc, geographic_latitude, obliquity, fortune):
    """Fixed ten-body order Sun Moon Mercury Venus Mars Jupiter Saturn Uranus Neptune Pluto.

    Nonangular significators Sun, Moon, Fortune; all seven classical
    bodily conjunction promittors excluding self for luminaries. Actual
    significator coordinates are constant across all arms, including the
    zero-ecliptic-latitude promittor variant; Fortune is a zodiacal point.
    """
    r, d, l = (np.asarray(x, dtype=float) for x in (ra, declination, longitude))
    if (any(x.shape != (10,) or not np.isfinite(x).all() for x in (r,d,l))
            or np.any(np.abs(d) >= 90)
            or not np.isfinite([armc, geographic_latitude, obliquity, fortune]).all()
            or not -90 < geographic_latitude < 90 or not 0 <= obliquity < 90):
        raise ValueError("finite ten-body geometry and terrestrial latitude required")
    phi = np.radians(geographic_latitude)
    p = np.tan(np.radians(d)) * np.tan(phi)
    ad = np.degrees(np.arcsin(np.clip(p, -1, 1)))
    old = np.concatenate(((r-armc)%360,(r-armc-180)%360,
                          (r-ad-armc-90)%360,(r+ad-armc-270)%360))
    result = {}

    def save(name, values, *, clipped=0):
        count = EXPECTED[name]
        if len(values) > count:
            raise RuntimeError("roster count exceeded")
        result[name] = {"expected": count, "valid": len(values),
                        "clipped_crossings": clipped,
                        "arcs": np.asarray(values, dtype=float) if len(values)==count else None}

    # Legacy control retains its actual clipping (one count per horizon arc).
    save("angular_legacy10", old, clipped=2*int(np.sum(np.abs(p) >= 1)))
    # Direct classical angles, without clipping; both meridians exist
    # even if a body has no horizon crossing.
    strict = list((r[:7]-armc)%360) + list((r[:7]-armc-180)%360)
    for i in range(7):
        for pole, base in ((geographic_latitude, armc+90),
                           (-geographic_latitude, armc+270)):
            try:
                strict.append((position_coordinate(r[i], d[i], signed_pole=pole)-base)%360)
            except ValueError:
                pass
    save("angular_strict7", strict)

    actual = list(zip(r[:7], d[:7]))
    projected = [ecliptic_to_equatorial(x, 0, obliquity=obliquity) for x in l[:7]]
    signif = [actual[0], actual[1], ecliptic_to_equatorial(fortune, 0, obliquity=obliquity)]
    for pole_mode, latitude, direction in product(
            ("equatorial", "regiomontanus"), ("body", "zero_latitude"), ("forward", "converse")):
        name = f"nonangular_{pole_mode}_{latitude}_{direction}"
        values = []
        for si, point in enumerate(signif):
            try:
                pole = (0.0 if pole_mode == "equatorial" else regiomontanus_signed_pole(
                    point, armc=armc, geographic_latitude=geographic_latitude))
            except ValueError:
                continue
            for pi, prom in enumerate(actual if latitude == "body" else projected):
                if si < 2 and pi == si:
                    continue
                try:
                    values.append(fixed_pole_arc(point, prom, signed_pole=pole, direction=direction))
                except ValueError:
                    pass
        save(name, values)
    return result


def score_geometry_chart(geometries, rates, birth_jd, day_jd, windows, shifts, *, keep_null):
    """One chart row. Missing geometry is distinct from empty in-horizon exposure."""
    if set(geometries) != set(GEOMETRIES) or set(rates) != set(CANDIDATES):
        raise ValueError("complete frozen geometry and clock roster required")
    result = {}
    for g in GEOMETRIES:
        geometry = geometries[g]
        count = EXPECTED[g]
        arcs = geometry["arcs"]
        if geometry["expected"] != count or (arcs is not None and len(arcs) != count):
            raise ValueError("geometry roster mismatch")
        for k in CANDIDATES:
            key, rate = f"{g}/{k}", rates[k]
            if arcs is None or rate is None:
                status = ("geometry_and_clock_unavailable" if arcs is None and rate is None
                          else "geometry_unavailable" if arcs is None else "clock_unavailable")
                result[key] = {"status": status, "in_horizon": None}
                continue
            # Fixed denominator includes all declared contacts, even
            # contacts that never fall inside the evaluation horizon.
            from .lilly_key_comparison import YEAR_DAYS, MARGIN_DAYS
            dates = birth_jd + arcs / rate * YEAR_DAYS
            in_horizon = int(np.sum((dates > day_jd[0]-MARGIN_DAYS) & (dates < day_jd[-1]+MARGIN_DAYS)))
            curve = activation_curve(arcs, birth_jd, day_jd, rate) / count
            cell = score_curve(curve, windows, shifts)
            cell["in_horizon"] = in_horizon
            if not keep_null:
                cell.pop("null_z", None)
                cell.pop("null_excess", None)
            result[key] = cell
    return result


def summarize_crossed(rows):
    """Search-aware descriptive rectangle and separate conditional arm counts."""
    if len(rows) < 2 or any(set(r) != set(ARMS) for r in rows):
        raise ValueError("full reference and decoy candidate roster required")
    ref = rows[0]
    available = [a for a in ARMS if all(r[a]["status"] not in MISSING for r in rows)]
    rankable = [a for a in available if all(r[a]["status"]=="rankable" for r in rows)]
    out = {"source_complete": available, "rankable_complete": rankable,
           "per_arm": {}}
    for a in ARMS:
        vals = [r[a] for r in rows[1:] if r[a]["status"] not in MISSING]
        out["per_arm"][a] = {
            "available_decoys": len(vals),
            "reference_status": ref[a]["status"],
            "reference_excess": ref[a].get("excess_mean"),
            "reference_z": ref[a].get("z"),
            "decoy_at_least_reference": (
                sum(c["excess_mean"] >= ref[a]["excess_mean"] - 1e-12 for c in vals)
                if ref[a]["status"] not in MISSING else None),
        }

    def compare(arms, field, null_field):
        if not arms:
            return None
        maxima = [max(row[a][field] for a in arms) for row in rows]
        null_max = np.max([ref[a][null_field] for a in arms], axis=0)
        tolerance = 1e-12 if field == "excess_mean" else 1e-10
        return {"arms": arms, "reference_max": maxima[0],
                "reference_maximizers": [a for a in arms if ref[a][field] >= maxima[0]-tolerance],
                "decoy_max_at_least_reference": sum(v >= maxima[0]-tolerance for v in maxima[1:]),
                "reference_max_shift_exceedance": float(np.mean(null_max >= maxima[0]-tolerance))}

    out["raw_excess"] = compare(available,"excess_mean","null_excess")
    out["standardized"] = compare(rankable,"z","null_z")
    out["by_geometry"] = {
        g: compare([a for a in available if a.startswith(g+"/")], "excess_mean", "null_excess")
        for g in GEOMETRIES
    }
    return out
