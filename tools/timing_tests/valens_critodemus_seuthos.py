"""Valens IV.26-29: distinct Critodemus and Seuthos/Hermes clocks.

Only explicit coordinates. No automatic ambiguous anchor, ancient calendar,
or outcome judgment. The source's damaged Node clause is not a default.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import floor,isfinite
from .valens_time_lords import PLANETS,Period,zodiacal_order

RULERS=("Mars","Venus","Mercury","Moon","Sun","Mercury",
        "Venus","Mars","Jupiter","Saturn","Saturn","Jupiter")
SPHERE=PLANETS  # descending Saturn to Moon for monomoiria; rotates cyclically.
CRITO_YEARS=dict(zip(reversed(SPHERE),range(1,8)))
YEAR_CLOCKS={"fixed_360":F(360),"julian_36525":F(1461,4)}


def _sign(s):
    if type(s) is not int or not 0<=s<12:
        raise ValueError("sign index 0..11 required")
    return s


def _rotate(order,seed):
    i=order.index(seed)
    return order[i:]+order[:i]


def monomoiria(sign, ordinal_degree):
    """Explicit ordinal 1..30, i.e. source's sixth degree is ordinal six."""
    sign=_sign(sign)
    if type(ordinal_degree) is not int or not 1<=ordinal_degree<=30:
        raise ValueError("ordinal degree 1..30 required")
    return _rotate(SPHERE,RULERS[sign])[(ordinal_degree-1)%7]


def lunar_seed(longitude):
    """Modern longitude bins [0,1), [1,2), ...; exact integral boundaries abstain.

    They are rare in computed charts, but the ordinal-degree source example
    cannot settle a printed integral longitude's convention.
    """
    x=float(longitude)
    if not isfinite(x) or not 0<=x<360:
        raise ValueError("normalized longitude required")
    if x==floor(x):
        return None
    return monomoiria(floor(x/30),floor(x%30)+1)


def critodemus_at(order,seed,age,*,clock):
    order=tuple(order)
    if len(order)!=7 or set(order)!=set(PLANETS) or seed not in PLANETS:
        raise ValueError("seven ordered planets and explicit seed required")
    if type(age) is bool or not isinstance(age,(int,F)) or age<0 or clock not in YEAR_CLOCKS:
        raise ValueError("nonnegative exact elapsed days and explicit clock required")
    y=YEAR_CLOCKS[clock]
    cycle=age//(28*y)
    rot=_rotate(order,seed)
    rot=rot[cycle%7:]+rot[:cycle%7]
    start=cycle*28*y
    for p in rot:
        end=start+CRITO_YEARS[p]*y
        if start<=age<end:
            return Period(start,end,p)
        start=end
    raise AssertionError("Critodemus cycle gap")


def critodemus_periods(order,seed,start,end,*,clock):
    if start<0 or end<=start:
        raise ValueError("nonempty horizon required")
    while start<end:
        p=critodemus_at(order,seed,start,clock=clock)
        yield p
        start=p.end


def year_anchors(*,day_birth,luminary_angular,luminary_asc_mc,
                 fortune_angular,moon_waxing, node_alone_angular):
    """Source's broad and narrow readings. True/False/None are external evidence.
    Returns anchor IDs, not angles. Damaged Node clause kept as a sensitivity.
    """
    values=(luminary_angular,luminary_asc_mc,fortune_angular,moon_waxing,node_alone_angular)
    if type(day_birth) is not bool or any(v is not None and type(v) is not bool for v in values):
        raise ValueError("explicit sect and three-valued source predicates required")
    primary="Sun" if day_birth else "Moon"
    broad=(primary if luminary_angular is True else None if luminary_angular is None
           else "Fortune" if fortune_angular is True else None if fortune_angular is None else "ASC")
    narrow=primary if luminary_asc_mc is True else None if luminary_asc_mc is None else "ASC"
    waxing=narrow
    if not day_birth and narrow=="Moon":
        waxing="Moon" if moon_waxing is True else "ASC" if moon_waxing is False else None
    # Conditional textual sensitivity only; daggers in Riley mark corrupt text.
    node="Node" if (not day_birth and moon_waxing is False and node_alone_angular is True) else waxing
    if not day_birth and moon_waxing is False and node_alone_angular is None:
        node=None
    return {"broad_angular_four_places":broad,
            "narrow_asc_mc":narrow,
            "night_waxing_gate":waxing,
            "damaged_node_clause_sensitivity":node}


def annual_sign(anchor_sign,completed_years):
    if type(completed_years) is not int or completed_years<0:
        raise ValueError("nonnegative completed years required")
    return (_sign(anchor_sign)+completed_years)%12


def month_positions(year_sign,natal_luminary,current_luminary):
    """Do not conflate direction of distance with sign-level vs angular count."""
    year_sign=_sign(year_sign)
    n,c=float(natal_luminary),float(current_luminary)
    if any(not isfinite(x) or not 0<=x<360 for x in (n,c)):
        raise ValueError("normalized longitude required")
    fwd=(c-n)%360
    back=(n-c)%360
    return {
        "current_minus_natal_arc_sign":(year_sign+floor(fwd/30))%12,
        "natal_minus_current_arc_sign":(year_sign+floor(back/30))%12,
        "current_minus_natal_sign_count":(year_sign+floor(c/30)-floor(n/30))%12,
        "natal_minus_current_sign_count":(year_sign+floor(n/30)-floor(c/30))%12,
    }


def day_positions(month_sign,completed_years,remaining_days,*,intercalary_days):
    """IV.29 literal residual; intercalary amount explicitly supplied.

    Return both offset and inclusive count, plus exact fractional remainder.
    A fractional remainder is not a specified source calendar rounding rule.
    """
    month_sign=_sign(month_sign)
    if (type(completed_years) is not int or completed_years<0
            or type(remaining_days) is bool or not isinstance(remaining_days,(int,F)) or remaining_days<0
            or type(intercalary_days) is bool or not isinstance(intercalary_days,(int,F)) or intercalary_days<0):
        raise ValueError("exact nonnegative elapsed components required")
    raw=F(21,4)*completed_years+remaining_days+intercalary_days
    residue=raw%12
    return {"remainder":residue,
            "zero_based_floor":(month_sign+floor(residue))%12,
            "inclusive_floor":(month_sign+floor(residue)-1)%12}


def hour_sign(day_sign,hours_since_birth_hour):
    """Continuous elapsed-hour alternative, two hours per advancing sign."""
    if (type(hours_since_birth_hour) is bool or not isinstance(hours_since_birth_hour,(int,F))
            or hours_since_birth_hour<0):
        raise ValueError("exact nonnegative elapsed hours required")
    return (_sign(day_sign)+hours_since_birth_hour//2)%12
