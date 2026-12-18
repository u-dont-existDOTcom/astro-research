"""Shared-shift empirical rank diagnostic across heterogeneous timing methods.

Adapt empirical distribution ranks; not a calibrated p-value. All alignments,
including observed, are transformed symmetrically within each curve.
"""
from __future__ import annotations

import numpy as np
from .intervals import event_window_means,circular_shift_window_means


def rank_curve(curve,windows,shifts):
    if curve is None:
        return {"status":"unavailable"}
    x=np.asarray(curve,dtype=float)
    shifts=np.asarray(shifts)
    if (x.ndim!=1 or len(x)<2 or not np.isfinite(x).all()
            or shifts.ndim!=1 or len(shifts)<2 or not np.issubdtype(shifts.dtype,np.integer)
            or np.any((shifts<=0)|(shifts>=len(x))) or len(np.unique(shifts))!=len(shifts)):
        raise ValueError("finite curve and distinct nonzero within-horizon shifts required")
    # Rescale before prefix sums; constant curves cannot rank above flat.
    scale=float(np.max(np.abs(x)))
    y=x/scale if scale else np.zeros_like(x)
    y=y-y[0]
    tol=64*np.finfo(float).eps*len(x)
    if float(np.ptp(y))<=tol:
        return {"status":"constant_curve","rank":0.0,"shift_ranks":[0.0]*len(shifts)}
    observed=float(event_window_means(y,windows).mean())
    null=circular_shift_window_means(y,windows,shifts).mean(axis=1)
    joint=np.r_[observed,null]
    # Strict lower-tail rank, including observed in reference set; ties
    # and differences at numerical tolerance are not counted as wins.
    ranks=np.searchsorted(np.sort(joint),joint-tol,side="left")/len(joint)
    return {"status":"flat_alignment_scores" if float(np.ptp(joint))<=tol else "ranked",
            "rank":float(ranks[0]),"shift_ranks":ranks[1:].tolist()}


def compare_ranks(rows,groups):
    """Complete-source joint max; distinguish source missing and flat alignment."""
    if len(rows)<2:
        raise ValueError("reference plus decoys required")
    ids=set(rows[0])
    if any(set(r)!=ids for r in rows) or any(not set(g)<=ids for g in groups.values()):
        raise ValueError("fixed candidate roster and groups required")
    ref=rows[0]
    out={"groups":{},"per_arm":{}}
    for a in ids:
        vals=[r[a]["rank"] for r in rows[1:] if r[a]["status"]!="unavailable"]
        v=ref[a].get("rank")
        out["per_arm"][a]={"reference_status":ref[a]["status"],"reference_rank":v,
                           "available_decoys":len(vals),
                           "decoy_at_least_reference":sum(x>=v for x in vals) if v is not None else None}
    for name,group in groups.items():
        complete=[a for a in group if all(r[a]["status"]!="unavailable" for r in rows)]
        result={"declared":len(group),"complete":complete}
        if complete:
            best=max(ref[a]["rank"] for a in complete)
            null_max=np.max([ref[a]["shift_ranks"] for a in complete],axis=0)
            result.update(reference_max=best,reference_maximizers=[a for a in complete if ref[a]["rank"]==best],
                          decoy_at_least_reference=sum(max(r[a]["rank"] for a in complete)>=best for r in rows[1:]),
                          shifted_max_exceedance_fraction=float(np.mean(null_max>=best)))
        out["groups"][name]=result
    return out
