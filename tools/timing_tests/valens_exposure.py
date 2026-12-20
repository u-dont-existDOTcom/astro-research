"""Date-grid bridge for Valens candidates, no personal inputs or fitted weights.

The phase anchor and three unqualified VI seed alternatives are hypotheses,
not recovered natal qualification judgments. All curves have fixed IDs.
"""
from __future__ import annotations
from fractions import Fraction
from math import isfinite
import numpy as np
from .valens_time_lords import (
    METHODS, PLANETS, first_following, zodiacal_order, iter_states, receiver_class)

VI = METHODS[:5]
IV = METHODS[5:]
VI_SEEDS = ("sect_luminary_unqualified","other_luminary_unqualified","asc_successor_unqualified")
IV_SEED = "preceding_syzygy_lunar_longitude"
FEATURES = ("subperiod_entry","natural_benefic_receiver_fraction","natural_malefic_receiver_fraction")


def previous_syzygy(jd, longitudes):
    """Most recent geocentric tropical new/full Moon at or before jd.

    longitudes(jd) -> (Sun longitude, Moon longitude). Bracket the monotonic
    relative phase at half-day steps; no interpolated phase proxy. Return
    (JD, phase kind, Moon longitude). 1e-8 day root bracket or float limit.
    """
    if not isfinite(jd):
        raise ValueError("nonfinite Julian day")
    def phase(t):
        sun,moon=longitudes(t)
        if not all(isfinite(v) and 0<=v<360 for v in (sun,moon)):
            raise ValueError("nonfinite or unnormalized longitude")
        return (moon-sun)%360
    ref=phase(jd)
    target=180*(ref>=180)
    if ref==target:
        return jd,("full" if target else "new"),longitudes(jd)[1]
    hi=float(jd)
    prev=ref
    for i in range(1,72):
        lo=float(jd)-i/2
        p=phase(lo)
        step=(prev-p+180)%360-180
        if not 0<step<20:
            raise ValueError("relative lunar phase not supported")
        # Each half-day backward step can cross at most one syzygy.
        # Reference phase is <180 degrees from the selected target.
        if ((p-target+180)%360-180)<=0:
            # Never infer a root from a wrapped discontinuity: bracket check.
            if ((phase(hi)-target+180)%360-180)<0:
                raise ValueError("syzygy bracket not established")
            break
        hi,prev=lo,p
    else:
        raise ValueError("no preceding syzygy within search horizon")
    for _ in range(64):
        mid=(lo+hi)/2
        if hi-lo<=1e-8 or mid in (lo,hi):
            break
        val=(phase(mid)-target+180)%360-180
        if val<0:
            lo=mid
        else:
            hi=mid
    t=(lo+hi)/2
    return t,("full" if target else "new"),longitudes(t)[1]


def roster():
    sub=[f"valens/{m}/{seed}/{feature}" for m in METHODS
         for seed in (VI_SEEDS if m in VI else (IV_SEED,))
         for feature in FEATURES]
    # VI.6, VI.7 and X.3 have *identical* major/month coordinates.
    # Declare shared curves once, not three copies of them.
    parent=[f"valens/decennial_shared/{seed}/{f}" for seed in VI_SEEDS
            for f in ("major_entry","month_entry")]
    parent += [f"valens/{m}/{IV_SEED}/major_entry" for m in IV]
    return sub+parent


def groups():
    ids=roster()
    return {
        "valens_all_exploratory":ids,
        "valens_period_entries":[k for k in ids if k.endswith("_entry")],
        "valens_natural_receiver_classes":[k for k in ids if k.endswith("_fraction")],
    }


def _class_curves(states,edges):
    starts=np.array([float(s.sub.start) for s in states])
    ends=np.array([float(s.sub.end) for s in states])
    if starts[0]>edges[0] or ends[-1]<edges[-1] or not np.array_equal(starts[1:],ends[:-1]):
        raise ValueError("period grid gap")
    idx=np.searchsorted(starts,edges,side="right")-1
    idx=np.clip(idx,0,len(starts)-1)
    width=np.diff(edges)
    def integrate(which):
        active=np.array([receiver_class(s.sub.ruler)==which for s in states],dtype=float)
        prefix=np.r_[0.,np.cumsum((ends-starts)*active)]
        area=prefix[idx]+(np.clip(edges,starts[idx],ends[idx])-starts[idx])*active[idx]
        return np.clip(np.diff(area)/width,0.,1.)
    return (integrate("benefic"),integrate("malefic"))


def _entries(starts,edges):
    # Period starts in [left,right), excluding birth as no preceding period.
    # Exact starts at right edge belong to next bin.
    starts=np.unique(np.asarray(starts,dtype=float))
    starts=starts[starts>0]
    i=np.searchsorted(edges,starts,side="right")-1
    good=i[(i>=0)&(i<len(edges)-1)]
    return np.bincount(good,minlength=len(edges)-1).astype(float)


def chart_curves(positions, *, ascendant, day_birth, elapsed_edges, syzygy_longitude=None):
    """Exact clock offsets -> actual elapsed-day bins, including DST-length days.

    If horizon includes prebirth exposure or natal order is unresolved, keep
    all arms unavailable rather than manufacturing zero scores. A missing
    prenatal phase removes only IV.2-3 variants.
    """
    edges=np.asarray(elapsed_edges,dtype=float)
    if edges.ndim!=1 or len(edges)<2 or not np.isfinite(edges).all() or np.any(np.diff(edges)<=0):
        raise ValueError("strictly increasing finite elapsed-day bin edges required")
    if type(day_birth) is not bool:
        raise ValueError("explicit day/night chart required")
    ids=roster()
    curves=dict.fromkeys(ids)
    if edges[0]<0:
        return curves
    try:
        order=zodiacal_order(positions)
    except ValueError:
        return curves
    seeds={VI_SEEDS[0]:"Sun" if day_birth else "Moon",
           VI_SEEDS[1]:"Moon" if day_birth else "Sun"}
    for key,value in ((VI_SEEDS[2],ascendant),(IV_SEED,syzygy_longitude)):
        if value is not None:
            try:
                seeds[key]=first_following(positions,value)
            except ValueError:
                pass
    start,stop=map(Fraction.from_float,(float(edges[0]),float(edges[-1])))
    for method in METHODS:
        for seed in (VI_SEEDS if method in VI else (IV_SEED,)):
            if seed not in seeds:
                continue
            states=list(iter_states(order,seeds[seed],stop,method=method,start=start))
            prefix=f"valens/{method}/{seed}/"
            curves[prefix+FEATURES[0]]=_entries([s.sub.start for s in states],edges)
            b,m=_class_curves(states,edges)
            curves[prefix+FEATURES[1]]=b
            curves[prefix+FEATURES[2]]=m
            if method==VI[0]:
                shared=f"valens/decennial_shared/{seed}/"
                curves[shared+"major_entry"]=_entries([s.major.start for s in states],edges)
                curves[shared+"month_entry"]=_entries([s.month.start for s in states],edges)
            elif method in IV:
                curves[prefix+"major_entry"]=_entries([s.major.start for s in states],edges)
    return curves


def critodemus_roster():
    from .valens_critodemus_seuthos import YEAR_CLOCKS
    return [f"critodemus/{clock}/{feature}" for clock in YEAR_CLOCKS
            for feature in ("major_entry",)+FEATURES[1:]]


def critodemus_curves(positions,elapsed_edges):
    from .valens_time_lords import State
    from .valens_critodemus_seuthos import YEAR_CLOCKS,lunar_seed,critodemus_periods
    edges=np.asarray(elapsed_edges,dtype=float)
    if edges.ndim!=1 or len(edges)<2 or not np.isfinite(edges).all() or np.any(np.diff(edges)<=0):
        raise ValueError("strictly increasing finite elapsed-day bin edges required")
    curves=dict.fromkeys(critodemus_roster())
    if edges[0]<0:
        return curves
    try:
        order=zodiacal_order(positions)
        seed=lunar_seed(positions["Moon"])
    except ValueError:
        return curves
    if seed is None:
        return curves
    start,stop=map(Fraction.from_float,(float(edges[0]),float(edges[-1])))
    for clock in YEAR_CLOCKS:
        periods=list(critodemus_periods(order,seed,start,stop,clock=clock))
        prefix=f"critodemus/{clock}/"
        curves[prefix+"major_entry"]=_entries([p.start for p in periods],edges)
        b,m=_class_curves([State(p,None,None,p) for p in periods],edges)
        curves[prefix+FEATURES[1]]=b
        curves[prefix+FEATURES[2]]=m
    return curves
