"""Exact, competing Valens chronocrator clocks (Riley, Anthologies IV.1-3, VI.6-7, X.3).

All offsets are elapsed days on the explicit clock, not civil dates.
No chart-qualification or outcome-polarity default; unknown is not zero.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as F
from math import isfinite
from collections.abc import Mapping, Sequence

# The seven minor periods total 129; order here is the traditional sphere order,
# not a replacement for each nativity's observed zodiacal succession.
WEIGHTS = dict(zip(("Saturn", "Jupiter", "Mars", "Sun", "Venus", "Mercury", "Moon"),
                   (30,12,15,19,8,20,25)))
PLANETS = tuple(WEIGHTS)
CYCLE = 129
DECENNIAL = 30*CYCLE
QUARTER_YEAR_DAYS = F(731,2)  # literal IV day weights sum to 365.5
METHODS = ("vi6_rotating", "vi7_proportional", "x3_reset_nominal",
           "vi7_global", "vi7_global_49", "iv_quarters_literal", "iv_quarters_julian")


def _days(value):
    if isinstance(value,bool) or not isinstance(value,(int,F)):
        raise ValueError("elapsed-day inputs must be exact int or Fraction")
    return F(value)


def _order(order):
    order = tuple(order)
    if len(order)!=7 or set(order)!=set(PLANETS):
        raise ValueError("exactly the seven classical planets required")
    return order


def _rotate(order, ruler):
    i=order.index(ruler)
    return order[i:]+order[:i]


def zodiacal_order(longitudes: Mapping[str,float]) -> tuple[str,...]:
    """No arbitrary choice for exact coincident longitudes."""
    if set(longitudes)!=set(PLANETS):
        raise ValueError("seven classical longitude values required; no nodes or outer planets")
    vals={p:float(x) for p,x in longitudes.items()}
    if any(not isfinite(x) or not 0<=x<360 for x in vals.values()):
        raise ValueError("finite longitude in [0,360) required")
    if len(set(vals.values()))!=7:
        raise ValueError("exact longitude tie unresolved")
    return tuple(sorted(vals,key=vals.get))


def first_following(longitudes, point):
    zodiacal_order(longitudes)
    if not isfinite(point) or not 0<=point<360:
        raise ValueError("finite point in [0,360) required")
    if point in longitudes.values():
        raise ValueError("exact anchor coincidence unresolved")
    return min(longitudes,key=lambda p:(longitudes[p]-point)%360)


def qualified_apheta(longitudes, ascendant, *, day_birth: bool,
                      sun_suitable: bool|None, moon_suitable: bool|None):
    """VI.6, explicit suitability; None means unresolved, never assumed poor."""
    if type(day_birth) is not bool or any(x is not None and type(x) is not bool
                                         for x in (sun_suitable,moon_suitable)):
        raise ValueError("explicit sect and three-valued suitability required")
    zodiacal_order(longitudes)
    primary,secondary=("Sun","Moon") if day_birth else ("Moon","Sun")
    good={"Sun":sun_suitable,"Moon":moon_suitable}
    if good[primary] is True:
        return primary
    if good[primary] is None:
        return None
    if good[secondary] is True:
        return secondary
    if good[secondary] is None:
        return None
    return first_following(longitudes,ascendant)


@dataclass(frozen=True)
class Period:
    start: F
    end: F
    ruler: str

    def __post_init__(self):
        if self.start<0 or self.end<=self.start or self.ruler not in WEIGHTS:
            raise ValueError("invalid nonempty half-open period")


@dataclass(frozen=True)
class State:
    major: Period | None
    month: Period | None
    cycle: Period | None
    sub: Period


def _weighted(order, ruler, start, duration):
    """Seven contiguous proportional partitions; exact conservation."""
    end=start
    for p in _rotate(order,ruler):
        nxt=end+duration*WEIGHTS[p]/CYCLE
        yield Period(end,nxt,p)
        end=nxt


def _find(periods, age):
    for p in periods:
        if p.start<=age<p.end:
            return p
    raise AssertionError("age not covered by declared partition")


def subperiods(order, month_ruler, duration, *, mode):
    """Local day partitions. X.3 accepts an externally given intercalary duration."""
    order=_order(order)
    duration=_days(duration)
    if month_ruler not in WEIGHTS or duration<=0:
        raise ValueError("valid parent ruler and positive duration required")
    if mode=="proportional":
        return tuple((None,p) for p in _weighted(order,month_ruler,F(0),duration))
    if mode not in ("rotate","reset"):
        raise ValueError("mode must be proportional, rotate, or reset")
    rot=_rotate(order,month_ruler)
    result=[]
    left=F(0); k=0
    while left<duration:
        end=min(left+CYCLE,duration)
        root=rot[k%7] if mode=="rotate" else month_ruler
        cycle=Period(left,end,root)
        offset=left
        for p in _rotate(order,root):
            nxt=min(offset+WEIGHTS[p],end)
            if nxt>offset:
                result.append((cycle,Period(offset,nxt,p)))
            offset=nxt
            if offset==end:
                break
        left=end
        k+=1
    return tuple(result)


def _period_at_fixed(order, age, span):
    i=age//span
    return Period(i*span,(i+1)*span,order[i%7])


def _quarter_state(rot, age, year_days):
    cycle_len=F(CYCLE,4)*year_days
    i=age//cycle_len
    cycle_start=i*cycle_len
    cycle_order=rot[i%7:]+rot[:i%7]
    start=cycle_start
    for p in cycle_order:
        end=start+F(WEIGHTS[p],4)*year_days
        if start<=age<end:
            major=Period(start,end,p)
            return State(major,None,None,
                         _find(_weighted(rot,p,start,end-start),age))
        start=end
    raise AssertionError("quarter-cycle gap")


def state_at(order: Sequence[str], apheta: str, age, *, method: str) -> State:
    """Return exact half-open coordinates; age is elapsed (not ordinal) days.

    VI.6 elapsed day count is converted to 360-day symbolic periods.
    X.3 nominal arm does not silently include a historical intercalary calendar.
    IV's Julian-year comparator is normalized, not a claimed textual default.
    """
    order=_order(order)
    age=_days(age)
    if age<0 or apheta not in WEIGHTS or method not in METHODS:
        raise ValueError("valid nonnegative elapsed age, apheta and named method required")
    rot=_rotate(order,apheta)
    if method.startswith("iv_quarters"):
        year_days=QUARTER_YEAR_DAYS if method=="iv_quarters_literal" else F(1461,4)
        return _quarter_state(rot,age,year_days)
    if method in ("vi7_global","vi7_global_49"):
        k=age//CYCLE
        start=k*CYCLE
        idx=k if method=="vi7_global" else (k//49+k%49)
        ruler=rot[idx%7]
        cycle=Period(start,start+CYCLE,ruler)
        sub=_find(_weighted(rot,ruler,start,F(CYCLE)),age)
        return State(None,None,cycle,sub)
    major=_period_at_fixed(rot,age,F(DECENNIAL))
    month=_find(_weighted(rot,major.ruler,major.start,F(DECENNIAL)),age)
    mode={"vi6_rotating":"rotate","vi7_proportional":"proportional",
          "x3_reset_nominal":"reset"}[method]
    pairs=subperiods(rot,month.ruler,month.end-month.start,mode=mode)
    for cycle,sub in pairs:
        if sub.start<=age-month.start<sub.end:
            shift=lambda p: None if p is None else Period(month.start+p.start,month.start+p.end,p.ruler)
            return State(major,month,shift(cycle),shift(sub))
    raise AssertionError("month partition gap")


def iter_states(order, apheta, stop, *, method, start=0):
    """Yield contiguous states spanning [start, stop), with full source boundaries."""
    stop,start=_days(stop),_days(start)
    if start<0 or stop<=start:
        raise ValueError("positive nonempty horizon required")
    current=start
    while current<stop:
        s=state_at(order,apheta,current,method=method)
        yield s
        current=s.sub.end


def receiver_class(ruler):
    """Natural receiver class alone is not a forecast: VI.6 requires context."""
    if ruler not in WEIGHTS:
        raise ValueError("unknown planet")
    if ruler in ("Jupiter","Venus"):
        return "benefic"
    if ruler in ("Saturn","Mars"):
        return "malefic"
    return "context_required"
