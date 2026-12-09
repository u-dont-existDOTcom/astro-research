"""Phaladeepika 19.4: solar-return clock for source-year coordinates.

The caller supplies a continuous forward solar longitude in a declared
zodiac/time frame. Piecewise linear subdivision between actual returns
is an explicit computational reading of the verse, not a fixed year or
a claim of unique historical fraction arithmetic.
"""
from __future__ import annotations

import math
from typing import Callable

from bphs_kalachakra_source import _fraction


def return_boundaries(sun_longitude: Callable[[float],float], birth_day: float,
                      *, count: int, step_days: float=15., max_year_days: float=400.,
                      tolerance_days: float=1e-8) -> tuple[float,...]:
    """Locate successive forward crossings of the natal solar longitude.

    Bound the sampling and require prograde motion over each sample.
    Bisection preserves unwrapped progress through 0/360 degrees. Failed
    brackets, invalid provider output and retrograde/ambiguous samples
    fail explicitly. No extrapolated or fabricated return.
    """
    if type(count) is not int or not 1<=count<=200:
        raise ValueError("return count must be 1..200")
    if not all(math.isfinite(x) for x in (birth_day,step_days,max_year_days,tolerance_days)) or not 0<tolerance_days<step_days<=30 or not 300<=max_year_days<=450:
        raise ValueError("invalid solar-return search parameters")
    def lon(t):
        v=float(sun_longitude(t))
        if not math.isfinite(v) or not 0<=v<360:raise ValueError("invalid solar longitude")
        return v
    def delta(a,b):return (b-a+180)%360-180
    result=[float(birth_day)]
    t=float(birth_day)
    x=lon(t)
    progress=0.
    for year in range(1,count+1):
        target=360.*year
        stop=result[-1]+max_year_days
        while t<stop:
            nxt=min(t+step_days,stop)
            y=lon(nxt);d=delta(x,y)
            if not 0<d<180:raise ValueError("non-forward or ambiguous solar motion")
            end=progress+d
            if end>=target:
                lo,hi=t,nxt
                while hi-lo>tolerance_days:
                    mid=(lo+hi)/2
                    if mid==lo or mid==hi:break
                    value=progress+delta(x,lon(mid))
                    if value<target:lo=mid
                    else:hi=mid
                result.append(hi)
                # Continue from the sampled upper bound; do not snap
                # its angular progress to the mathematical target.
                t,x,progress=nxt,y,end
                break
            t,x,progress=nxt,y,end
        else:
            raise ValueError("solar return not bracketed within declared year bound")
    return tuple(result)


def project_age(age_years, boundaries) -> float:
    """Project a nonnegative exact source age using actual annual returns.

    Every fractional year uses the length of its containing solar year.
    Negative/prebirth and beyond-window coordinates remain unsupported.
    """
    a=_fraction(age_years,"age_years")
    b=tuple(float(x) for x in boundaries)
    if len(b)<2 or not all(math.isfinite(x) for x in b) or any(x>=y for x,y in zip(b,b[1:])):
        raise ValueError("strictly increasing finite return boundaries required")
    if not 0<=a<=len(b)-1:raise ValueError("age outside computed clock coverage")
    i=int(a)
    return b[i] if a==i else b[i]+float(a-i)*(b[i+1]-b[i])
