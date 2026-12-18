"""Fixed-position-circle geometry comparator for Lilly 1647, pp. 771–780.

No chart ephemeris, historical pole-table reconstruction, age key or scoring.
All angles are in degrees. An effective signed pole defines RA minus AD;
negative pole encodes OD in the convention used in the printed examples.
"""
from math import asin, atan, atan2, cos, degrees, isfinite, radians, sin, tan


def _open_lat(value, name):
    if not isfinite(value) or not -90 < value < 90:
        raise ValueError(f"{name} must be finite and strictly between -90 and 90")
    return radians(value)


def _angle(value):
    if not isfinite(value):
        raise ValueError("angle must be finite")
    return radians(value % 360)


def ecliptic_to_equatorial(longitude, latitude, *, obliquity):
    """Modern spherical coordinate rotation; no implicit zero-latitude policy."""
    l, b = _angle(longitude), _open_lat(latitude, "latitude")
    e = _open_lat(obliquity, "obliquity")
    if not 0 <= obliquity < 90:
        raise ValueError("obliquity must be nonnegative")
    x = cos(b) * cos(l)
    y = cos(b) * sin(l) * cos(e) - sin(b) * sin(e)
    z = cos(b) * sin(l) * sin(e) + sin(b) * cos(e)
    if abs(x) < 1e-14 and abs(y) < 1e-14:
        raise ValueError("right ascension undefined at celestial pole")
    return degrees(atan2(y, x)) % 360, degrees(atan2(z, (x*x+y*y)**0.5))


def position_coordinate(ra, dec, *, signed_pole):
    """RA - asin(tan(pole) tan(dec)); negative pole gives oblique descension.

    Reject non-crossing/tangent circles instead of manufacturing arcs by
    clipping the inverse-sine argument.
    """
    r = _angle(ra)
    d = _open_lat(dec, "declination")
    p = _open_lat(signed_pole, "signed pole")
    product = tan(p) * tan(d)
    if abs(product) >= 1 - 1e-14:
        raise ValueError("position-circle crossing absent or tangent")
    return degrees(r - asin(product)) % 360


def fixed_pole_arc(significator, promittor, *, signed_pole, direction):
    """Compare two (RA, declination) pairs under the SAME required pole."""
    if direction not in ("forward", "converse"):
        raise ValueError("explicit forward or converse direction required")
    s = position_coordinate(*significator, signed_pole=signed_pole)
    p = position_coordinate(*promittor, signed_pole=signed_pole)
    return ((p-s) if direction == "forward" else (s-p)) % 360


def regiomontanus_signed_pole(significator, *, armc, geographic_latitude):
    """Modern great-circle comparator, not a claimed Argolus table recovery.

    Circle through the significator and north/south horizon points. Restrict
    to significators with non-tangent horizon crossings, so the directed
    equatorial intersection is unambiguous.
    """
    ra, dec = significator
    t = _angle(ra) - _angle(armc)
    d = _open_lat(dec, "declination")
    phi = _open_lat(geographic_latitude, "geographic latitude")
    a = tan(phi) * tan(d)
    if abs(a) >= 1 - 1e-14:
        raise ValueError("circumpolar or tangent significator outside comparator")
    q = atan2(sin(t), cos(t) + a)
    return degrees(atan(tan(phi) * sin(q)))


def regiomontanus_arc(significator, promittor, *, armc, geographic_latitude, direction):
    """Derived pole plus fixed-pole arc; angular limits match pd_arcs."""
    pole = regiomontanus_signed_pole(significator, armc=armc,
                                      geographic_latitude=geographic_latitude)
    return fixed_pole_arc(significator, promittor, signed_pole=pole, direction=direction)


# Independent public term-boundary rows only: printed page, pole magnitude (deg,
# arcmin), absolute term longitude (deg), printed OD (deg, arcmin). No names,
# natal positions, birth dates, or event outcomes.
PRINTED_TERM_OD = (
    (771, (40,0), 191, (186,26)), (771, (40,0), 199, (191,12)),
    (772, (40,0), 204, (194,16)), (772, (40,0), 210, (198,3)),
    (772, (40,0), 216, (201,59)), (772, (40,0), 224, (207,30)),
    (772, (40,0), 231, (212,39)), (773, (40,0), 237, (217,20)),
    (773, (40,0), 240, (219,49)), (773, (40,0), 248, (226,41)),
    (773, (40,0), 254, (232,14)), (773, (40,0), 259, (237,5)),
    (774, (40,0), 265, (243,13)), (774, (40,0), 270, (248,34)),
    (774, (40,0), 276, (255,15)),
    (774, (40,6), 67, (84,31)), (774, (40,6), 74, (93,3)),
    (775, (40,6), 81, (101,19)), (775, (40,6), 85, (105,53)),
    (775, (40,6), 90, (111,26)), (775, (40,6), 97, (118,52)),
    (775, (40,6), 103, (124,53)), (775, (40,6), 110, (131,30)),
    (776, (40,6), 117, (137,41)), (776, (40,6), 120, (140,13)),
    (776, (40,6), 126, (145,2)),
    (777, (48,0), 157, (168,51)), (777, (48,0), 168, (173,19)),
    (777, (48,0), 174, (177,10)), (778, (48,0), 180, (180,0)),
    (778, (48,0), 186, (182,50)), (778, (48,0), 191, (185,14)),
    (778, (48,0), 199, (189,8)), (778, (48,0), 205, (192,11)),
    (778, (48,0), 210, (194,49)), (779, (48,0), 216, (198,7)),
    (779, (48,0), 224, (202,48)), (779, (48,0), 231, (207,18)),
    (779, (48,0), 237, (211,26)), (779, (48,0), 240, (213,41)),
    (780, (48,0), 248, (219,58)), (780, (48,0), 254, (225,8)),
    (780, (48,0), 259, (229,44)), (780, (48,0), 265, (235,45)),
)


def printed_od_residuals(*, obliquity):
    """Computed minus printed OD, signed circular arcminutes (no rounding)."""
    results = {}
    for page, pole, longitude, (degree, minute) in PRINTED_TERM_OD:
        ra, dec = ecliptic_to_equatorial(longitude, 0, obliquity=obliquity)
        computed = position_coordinate(ra, dec, signed_pole=-(pole[0] + pole[1]/60))
        printed = degree + minute/60
        results[page, pole, longitude] = ((computed-printed+180)%360-180)*60
    return results
