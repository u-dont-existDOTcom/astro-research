"""Matched printed-table support and conservative full-roster excess bounds.

All alternatives are modern numerical hypotheses, not outcome-valid methods.
One frozen strict seven-body angular roster, two explicit integer quantizations.
"""
from __future__ import annotations

from fractions import Fraction
from math import isfinite
import numpy as np

from .lilly_nominal_date_realization import PT, NB, TABLE_MAX, nominal_offsets
from .lilly_primary_direction_keys import MINUTE_DH
from .lilly_key_comparison import SIGMA_DAYS, MARGIN_DAYS, YEAR_DAYS

N = 28
ROUNDINGS = ("floor", "nearest_half_up")
CLOCKS = PT + NB
ARMS = tuple(f"{q}/{k}" for q in ROUNDINGS for k in CLOCKS)
FULL_CONTROL = tuple(f"{q}/{k}" for q in ROUNDINGS for k in PT+(NB[0],))
EXACT_CONTROL = "unquantized_ptolemy_continuous"
PRINTED = frozenset(NB[1:])


def arcminutes(arc, rounding):
    if not isfinite(arc) or not 0 <= arc < 360:
        raise ValueError("finite directed arc in [0,360) required")
    x = Fraction(str(arc))*60
    if rounding == "floor":
        return x.numerator//x.denominator
    if rounding == "nearest_half_up":
        x += Fraction(1,2)
        return x.numerator//x.denominator  # 21600 stays 21600, not zero
    raise ValueError("explicit rounding arm required")


def availability(a):
    if a > TABLE_MAX:
        return "outside_table"
    if MINUTE_DH[a%60] is None:
        return "unresolved_minute"
    return "known"


def contrast_weights(n_days, windows, shifts):
    """Exact conceptual daily event vs mean circular-shift weights (float evaluation)."""
    if not isinstance(n_days,int) or n_days<2 or not windows or len(shifts)<2:
        raise ValueError("nonempty horizon, events and shifts required")
    ss=np.asarray(shifts)
    if (ss.ndim!=1 or not np.issubdtype(ss.dtype,np.integer)
            or np.any((ss<=0)|(ss>=n_days)) or len(np.unique(ss))!=len(ss)):
        raise ValueError("distinct nonzero integer shifts inside horizon required")
    w=np.zeros(n_days)
    for start,length in windows:
        if (not isinstance(start,(int,np.integer)) or not isinstance(length,(int,np.integer))
                or start<0 or length<1 or start+length>n_days):
            raise ValueError("invalid event window")
        w[start:start+length] += 1/(len(windows)*length)
    avg=np.zeros(n_days)
    for s in ss:
        avg += np.roll(w,int(s))/len(ss)
    diff=w-avg
    return {"observed":w,"mean_shift":avg,"contrast":diff,
            "tv":float(np.maximum(diff,0).sum())}


def offset_curve(offsets, birth_jd, day_jd, denominator):
    """Known contacts only, fixed declared denominator including unavailable slots."""
    day=np.asarray(day_jd,dtype=float)
    x=np.asarray(offsets,dtype=float)
    if (denominator < 1 or len(x)>denominator or x.ndim!=1 or not np.isfinite(x).all()
            or np.any(x<0) or day.ndim!=1 or len(day)<1 or not np.isfinite(day).all()
            or np.any(np.diff(day)<=0) or not isfinite(birth_jd)):
        raise ValueError("invalid date roster or horizon")
    dates=birth_jd+x
    dates=dates[(dates>day[0]-MARGIN_DAYS)&(dates<day[-1]+MARGIN_DAYS)]
    curve=np.exp(-.5*((day[:,None]-dates[None,:])/SIGMA_DAYS)**2).sum(axis=1)/denominator
    return curve,len(dates)


def bounds(known_excess, unknown_count, n, tv):
    """Each unknown contact lies in [0,1] activation each day.

    Total variation of observed versus shifted weights bounds its contrast.
    No assumptions about where an unresolved direction would occur.
    """
    if not (0<=unknown_count<=n and n>0 and -1e-12<=tv<=1+1e-12 and isfinite(known_excess)):
        raise ValueError("invalid support bound inputs")
    rad=unknown_count/n*tv
    return [max(-tv,known_excess-rad),min(tv,known_excess+rad)]


def evaluate_chart(arcs,birth,birth_jd,day_jd,weights):
    if arcs is None:
        return {"status":"geometry_unavailable"}
    if len(arcs)!=N or len(day_jd)!=len(weights["contrast"]):
        raise ValueError("frozen geometry/horizon mismatch")
    q={r:[arcminutes(a,r) for a in arcs] for r in ROUNDINGS}
    support={r:[availability(a) for a in entries] for r,entries in q.items()}
    mask=[i for i in range(N) if all(support[r][i]=="known" for r in ROUNDINGS)]
    nominal={r:[nominal_offsets(a,birth) for a in entries] for r,entries in q.items()}
    result={"status":"ok","common_indices":mask,"common_count":len(mask),
            "per_rounding_status":support,"quantized_minutes":q,"arms":{}}

    def score(offsets):
        curve,inside=offset_curve(offsets,birth_jd,day_jd,N)
        return {"observed_known":float(curve@weights["observed"]),
                "mean_shift_known":float(curve@weights["mean_shift"]),
                "known_excess":float(curve@weights["contrast"]),
                "in_horizon_known":inside}

    for rounding in ROUNDINGS:
        for clock in CLOCKS:
            a=f"{rounding}/{clock}"
            rows=nominal[rounding]
            # Matched mask common to both rounding rules and all clocks.
            matched=score([rows[i][clock] for i in mask]) if mask else None
            # For full-roster bounds each printed arm may use its own
            # additional readable contacts. Analytic arms are fully known.
            full_indices=[i for i,row in enumerate(rows) if row[clock] is not None]
            known=score([rows[i][clock] for i in full_indices])
            k=len(full_indices)
            result["arms"][a]={"known_count":k,"matched":matched,**known,
                               "full_excess_bounds":bounds(known["known_excess"],N-k,N,weights["tv"])}
    exact=score([Fraction(str(a))*Fraction(str(YEAR_DAYS)) for a in arcs])
    result["exact_control"]={**exact,"full_excess_bounds":bounds(exact["known_excess"],0,N,weights["tv"])}
    return result


def summarize(rows):
    """Partial identification rather than zero imputation or a full rank.

    A conditional known-only maximum is descriptive and must not be
    interpreted as full-chart timing efficacy; contact masks differ across charts.
    """
    if len(rows)<2:
        raise ValueError("reference plus decoys required")
    valid=[r for r in rows[1:] if r["status"]=="ok"]
    out={"total_decoys":len(rows)-1,"geometry_available_decoys":len(valid),
         "reference_status":rows[0]["status"]}
    if rows[0]["status"]!="ok":
        return out
    ref=rows[0]
    out["reference_common_count"]=ref["common_count"]
    out["decoy_common_counts"]=[r["common_count"] for r in valid]

    def envelope(row, fields):
        vals=[row["arms"][a]["full_excess_bounds"] for a in fields]
        return [max(v[0] for v in vals),max(v[1] for v in vals)]

    def ranks(ref_interval, intervals):
        lo,hi=ref_interval
        return {"reference_interval":ref_interval,"n_decoys":len(intervals),
                "definite_at_least_reference":sum(x[0]>=hi-1e-12 for x in intervals),
                "possible_at_least_reference":sum(x[1]>=lo-1e-12 for x in intervals)}

    out["full_14_arm_max"]=ranks(envelope(ref,ARMS),[envelope(r,ARMS) for r in valid])
    out["full_8_analytic_max"]=ranks(envelope(ref,FULL_CONTROL),[envelope(r,FULL_CONTROL) for r in valid])
    out["prior_exact_control"]=ranks(ref["exact_control"]["full_excess_bounds"],
                                  [r["exact_control"]["full_excess_bounds"] for r in valid])
    out["by_arm"]={a:ranks(ref["arms"][a]["full_excess_bounds"],[r["arms"][a]["full_excess_bounds"] for r in valid])
                   for a in ARMS}
    out["matched_available_decoys"]=sum(bool(r["common_count"]) for r in valid)
    if ref["common_count"]:
        def matched_max(r):
            return max(r["arms"][a]["matched"]["known_excess"] for a in ARMS)
        m=matched_max(ref)
        out["matched_known_only"]={"reference_max":m,
           "decoy_max_at_least_reference":sum(matched_max(r)>=m-1e-12 for r in valid if r["common_count"]),
           "n_decoys":out["matched_available_decoys"]}
    return out
