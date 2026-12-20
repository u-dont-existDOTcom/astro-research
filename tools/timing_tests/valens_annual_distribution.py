"""IV.30 printed annual distributions, separate from the 32.25-year clock."""
from fractions import Fraction as F
from math import floor,isfinite
from .valens_time_lords import Period,PLANETS,WEIGHTS
from .valens_critodemus_seuthos import RULERS

DAYS={
    "minor_period_days_literal":{p:F(w)*F(17,6) for p,w in WEIGHTS.items()},
    "fourfold_minimum_luminary_exceptions":{
        "Saturn":F(120),"Mercury":F(80),"Venus":F(32),"Jupiter":F(48),
        "Mars":F(60),"Moon":F(25),"Sun":F(1,4)},
}
# The order in the IV.30 worked allocation is explicit for that example;
# use only as a named rotation sensitivity, never a universal source rule.
PRINTED_EXAMPLE_ORDER=("Saturn","Mercury","Venus","Jupiter","Mars","Moon","Sun")
# Literal corrupted term-count example, intentionally not admitted as a calendar clock.
TERM_COUNT_EXAMPLE={"Saturn":57,"Mercury":76,"Venus":82,"Jupiter":79,"Mars":65,"Moon":70,"Sun_hours":6}

def annual_partitions(order,ascendant,year,*,allocation,normalization):
    """Explicit ASC-based annual sign, ruler first, fixed or supplied order.

    Year is completed years (ordinal birth year 1 -> zero). The printed
    allocation is literal; normalization to 365.25 is a named sensitivity.
    """
    order=tuple(order)
    if len(order)!=7 or set(order)!=set(PLANETS):raise ValueError("seven distinct planets")
    if not isfinite(ascendant) or not 0<=ascendant<360 or type(year) is not int or year<0:
        raise ValueError("normalized ASC and completed year required")
    if allocation not in DAYS or normalization not in ("literal","julian_36525"):
        raise ValueError("explicit allocation and normalization required")
    lengths=DAYS[allocation];total=sum(lengths.values())
    span=total if normalization=="literal" else F(1461,4)
    ruler=RULERS[(floor(ascendant/30)+year)%12]
    i=order.index(ruler);rot=order[i:]+order[:i]
    start=year*span
    out=[]
    for p in rot:
        end=start+lengths[p]*span/total
        out.append(Period(start,end,p));start=end
    assert start==(year+1)*span
    return tuple(out)

def annual_distribution_at(order,ascendant,age,*,allocation,normalization):
    if isinstance(age,bool) or not isinstance(age,(int,F)) or age<0:
        raise ValueError("exact nonnegative elapsed age required")
    if allocation not in DAYS or normalization not in ("literal","julian_36525"):
        raise ValueError("explicit allocation and normalization required")
    span=sum(DAYS[allocation].values()) if normalization=="literal" else F(1461,4)
    year=age//span
    return next(p for p in annual_partitions(order,ascendant,year,allocation=allocation,
                                             normalization=normalization) if p.start<=age<p.end)

# Fourfold allocation already sums to 365.25; do not duplicate it as a
# normalization arm. Natal order and printed-example order are sensitivity IDs.
CLOCKS=(("minor_period_days_literal","literal"),
        ("minor_period_days_literal","julian_36525"),
        ("fourfold_minimum_luminary_exceptions","literal"))
ORDER_IDS=("natal_zodiacal","printed_example_rotation")
FEATURES=("period_entry","natural_benefic_receiver_fraction","natural_malefic_receiver_fraction")

def distribution_roster():
    return [f"iv30/{o}/{a}/{n}/{f}" for o in ORDER_IDS for a,n in CLOCKS for f in FEATURES]

def distribution_curves(positions,ascendant,elapsed_edges):
    import numpy as np
    from .valens_time_lords import zodiacal_order,State
    from .valens_exposure import _entries,_class_curves
    edges=np.asarray(elapsed_edges,dtype=float)
    if edges.ndim!=1 or len(edges)<2 or not np.isfinite(edges).all() or np.any(np.diff(edges)<=0):
        raise ValueError("ordered finite day edges required")
    r=dict.fromkeys(distribution_roster())
    if edges[0]<0:return r
    try:natal=zodiacal_order(positions)
    except ValueError:natal=None
    for oid,order in zip(ORDER_IDS,(natal,PRINTED_EXAMPLE_ORDER)):
        if order is None:continue
        for a,n in CLOCKS:
            span=sum(DAYS[a].values()) if n=="literal" else F(1461,4)
            age,stop=map(F.from_float,(float(edges[0]),float(edges[-1])))
            periods=[]
            while age<stop:
                ps=annual_partitions(order,ascendant,age//span,allocation=a,normalization=n)
                periods.extend(p for p in ps if p.end>age and p.start<stop)
                age=ps[-1].end
            prefix=f"iv30/{oid}/{a}/{n}/"
            r[prefix+FEATURES[0]]=_entries([p.start for p in periods],edges)
            b,m=_class_curves([State(None,None,None,p) for p in periods],edges)
            r[prefix+FEATURES[1]]=b;r[prefix+FEATURES[2]]=m
    return r
