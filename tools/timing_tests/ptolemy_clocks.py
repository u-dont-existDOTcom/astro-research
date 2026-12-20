"""Ptolemy IV.10 partial chronocrators and transits through active signs."""
import numpy as np

from .persian_firdaria import DOMICILES

PLACES = ("asc", "fortune", "moon", "sun", "mc")
YEARS = {"egyptian":365., "mean_julian":365.25, "solar_return":None}
ORIGINS = ("nested", "birth_count")
READINGS = {"28_7thirds":(28,7,3), "28_5halves":(28,5,2), "30_5halves":(30,5,2)}
MONTHLY = ("Sun", "Mars", "Venus", "Mercury")
DAILY = ("malefic", "benefic", "moon_present", "two_scales")
M = np.array([p in ("Mars","Saturn") for p in DOMICILES])
B = np.array([p in ("Jupiter","Venus") for p in DOMICILES])


def places(chart):
    """Tropical whole signs, including IV.2's identical Fortune arc by day and night."""
    asc,mc = chart["asc"], chart["mc"]
    sun,moon = chart["pts"]["Sun"], chart["pts"]["Moon"]
    if not all(0 <= x < 360 for x in (asc,mc,sun,moon)):
        raise ValueError("normalized longitudes required")
    return dict(zip(PLACES,(int(x//30) for x in (asc,(asc+moon-sun)%360,moon,sun,mc)),strict=True))


def roster():
    ids = []
    for key in PLACES:
        for year in YEARS:
            prefix = f"ptolemy/{key}/{year}"
            ids.append(prefix+"/year/jupiter_present")
            for origin in ORIGINS:
                ids.extend(f"{prefix}/{origin}/month_{width}/occupation" for width in (28,30))
                ids.extend(f"{prefix}/{origin}/{reading}/{signal}"
                           for reading in READINGS for signal in DAILY)
    return ids


def years(ages, year, returns):
    if year not in YEARS:
        raise ValueError("unknown year clock")
    span = YEARS[year]
    if span is not None:
        n = np.floor(ages/span).astype(np.int64)
        return n, ages-n*span
    if returns is None:
        return None
    bounds = np.asarray(returns,dtype=float)
    if (bounds.ndim != 1 or len(bounds)<2 or bounds[0]!=0 or not np.isfinite(bounds).all()
            or np.any(np.diff(bounds)<=0) or bounds[-1]<=ages[-1]):
        raise ValueError("complete solar return bounds required")
    n = np.searchsorted(bounds,ages,side="right")-1
    return n,ages-bounds[n]


def subdivisions(ages, remainder, origin, reading):
    """Sign increments for months and days. Starting signs have offset zero."""
    if origin not in ORIGINS or reading not in READINGS:
        raise ValueError("explicit origin and text reading required")
    width,top,bottom = READINGS[reading]
    elapsed = remainder if origin=="nested" else ages
    count = np.floor(elapsed/width).astype(np.int64)
    within = elapsed-width*count if origin=="nested" else ages
    day = np.floor(within*bottom/top).astype(np.int64)
    return count,day


def sky_signs(positions):
    out = {}
    for p in ("Jupiter","Moon",*MONTHLY):
        x = np.asarray(positions[p],dtype=float)
        if x.ndim!=1 or not len(x) or np.any(~np.isfinite(x)) or np.any((x<0)|(x>=360)):
            raise ValueError("daily planetary positions required")
        out[p] = (x//30).astype(np.int8)
    if len({len(x) for x in out.values()})!=1:
        raise ValueError("inconsistent planetary grids")
    return out


def curves(chart, age_days, sky, *, returns=None):
    ages = np.asarray(age_days,dtype=float)
    if (ages.ndim!=1 or len(ages)!=len(sky["Moon"]) or not len(ages)
            or not np.isfinite(ages).all() or np.any(np.diff(ages)<=0)):
        raise ValueError("strictly ordered daily samples required")
    out = dict.fromkeys(roster())
    if ages[0] < 0:
        return out
    anchors = places(chart)
    for year in YEARS:
        info = years(ages,year,returns)
        if info is None:
            continue
        n,remainder = info
        for place,anchor in anchors.items():
            prefix = f"ptolemy/{place}/{year}"
            annual = (anchor+n)%12
            jupiter = sky["Jupiter"]==annual
            out[prefix+"/year/jupiter_present"] = jupiter
            for origin in ORIGINS:
                base = prefix+"/"+origin+"/"
                for reading,(width,_,_) in READINGS.items():
                    months,days = subdivisions(ages,remainder,origin,reading)
                    monthly = (annual+months)%12
                    day = (monthly+days)%12
                    key = base+f"month_{width}/occupation"
                    if out[key] is None:
                        out[key] = sum((sky[x]==monthly).astype(np.int8) for x in MONTHLY)
                    monthly_hit = out[key]>0
                    moon = sky["Moon"]==day
                    concurrence = (jupiter & monthly_hit) | (moon & (jupiter | monthly_hit))
                    for feature,signal in zip(DAILY,(M[day],B[day],moon,concurrence),strict=True):
                        out[base+reading+"/"+feature] = signal
    return out
