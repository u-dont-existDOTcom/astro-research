"""Existing source-audited Vedic period families -> common daily rank grid.

No new outcome semantics. Sensitive birth balance/clock alternatives and
eligibility gates are explicit; unsupported spans remain unavailable.
"""
from fractions import Fraction as F
import numpy as np
from .phaladeepika_nakshatra_nisarga import (
    SEED_OFFSETS,BALANCE_POLICIES,balance_options,angular_star,shifted_periods,
    vim_children,nisarga_periods)
from .bphs_kalachakra_source import longitude_balance,antardasha_window
from .bphs_kalachakra_time_balance import time_balance_arms
from .bphs_yogini_dasha import YOGINIS,starting_yogini_index
from .bphs_ashtottari_dasha import build_timeline
from .bphs_dasha_eligibility import ChartContext,evaluate_eligibility
from .persian_firdaria import DOMICILES

CLOCKS={"savana_360":360.,"julian_36525":365.25}
# Shared four-planet comparator, NOT a comprehensive Jyotisha classification.
CLASSES={"benefic":("Jupiter","Venus"),"malefic":("Mars","Saturn")}
KALA=("longitude","fixed15_equal_time","quarter_equal_time","fixed15_angular_crossing","quarter_angular_crossing")
ASHTO_GATES=("ungated_sequence_diagnostic","rahu_clause","day_paksha_clause")
YOGINI_BALANCES=("angular_fraction","actual_nakshatra_time")

def roster():
    a=[f"vedic_shifted/{seed}/{bal}/{clock}/{layer}/{kind}"
       for seed in SEED_OFFSETS for bal in BALANCE_POLICIES for clock in CLOCKS
       for layer in ("major","sub","third") for kind in CLASSES]
    a += [f"vedic_shifted/{seed}/{bal}/{clock}/{layer}/nisarga_same_lord"
       for seed in SEED_OFFSETS for bal in BALANCE_POLICIES for clock in CLOCKS for layer in ("major","sub")]
    a += [f"vedic_kalachakra/{bal}/{clock}/{layer}/{kind}" for bal in KALA for clock in CLOCKS for layer in ("major","sub") for kind in CLASSES]
    a += [f"vedic_yogini/{bal}/{clock}/{kind}" for bal in YOGINI_BALANCES for clock in CLOCKS for kind in CLASSES]
    a += [f"vedic_ashtottari/{gate}/{clock}/{kind}" for gate in ASHTO_GATES for clock in ("savana_360","existing_tropical_3652425") for kind in CLASSES]
    return a

def _sample(periods,ages):
    """Input: (start,end,lord) contiguous source-year periods."""
    p=[(float(a),float(b),l) for a,b,l in periods]
    if not p:return None
    a=np.array([x[0] for x in p]);b=np.array([x[1] for x in p])
    if not np.allclose(b[:-1],a[1:],rtol=0,atol=1e-10):raise ValueError("period gap")
    if ages[0]<a[0] or ages[-1]>=b[-1]:return None
    i=np.searchsorted(a,ages,side="right")-1
    return np.asarray([x[2] for x in p])[i]

def _convert(periods):
    return [(p.full_start,p.full_end,p.lord) for p in periods]

def ashtottari_gates(sidereal,night):
    asc=int(sidereal["ASC"]//30)
    lagna_lord=DOMICILES[asc]
    lagna_lord_sign=int(sidereal[lagna_lord]//30)
    rahu=int(sidereal["North Node"]//30)
    paksha="shukla" if (sidereal["Moon"]-sidereal["Sun"])%360<180 else "krishna"
    ctx=ChartContext(lagna_sign=asc,lagna_lord_sign=lagna_lord_sign,rahu_sign=rahu,
        birth_day_night="night" if night else "day",birth_paksha=paksha)
    rr=evaluate_eligibility(ctx)
    a=[x for x in rr if x.system=="Ashtottari"]
    if len(a)!=2:raise RuntimeError("expected two separate source clauses")
    return dict(zip(ASHTO_GATES,(True,a[0].eligible,a[1].eligible)))

def _yogini(star,rem,horizon):
    """Full-duration sequence from the existing Yogini source table."""
    if not 0<rem<=1:return []
    first=starting_yogini_index(star)
    cursor=-(1-rem)*YOGINIS[first].years
    out=[];i=0
    while cursor<=horizon:
        q=YOGINIS[(first+i)%len(YOGINIS)];end=cursor+q.years
        out.append((cursor,end,q.planet));i+=1;cursor=end
    return out

def sampled_curves(moon_longitude,crossings,elapsed_days,*,eligibility):
    t=np.asarray(elapsed_days,dtype=float)
    if t.ndim!=1 or not len(t) or not np.isfinite(t).all() or np.any(np.diff(t)<=0):
        raise ValueError("increasing grid required")
    out=dict.fromkeys(roster())
    if t[0]<0:return out
    n,elapsed=angular_star(moon_longitude)
    opts={b.policy:b for b in balance_options(crossings)}
    def put(pref,actors):
        if actors is None:return
        for kind,members in CLASSES.items():
            out[pref+"/"+kind]=np.isin(actors,members).astype(float)
    for seed in SEED_OFFSETS:
        for name,balance in opts.items():
            if balance.remaining_fraction is None:continue
            # Same complete parents for both clocks; use prior source code.
            ps=shifted_periods(n,seed,balance,count=18)
            children=[q for p in ps for q in vim_children(p)]
            grand=[q for p in children for q in vim_children(p)]
            for clock,days in CLOCKS.items():
                ages=t/days
                natural=_sample(_convert(nisarga_periods()),ages)
                pref=f"vedic_shifted/{seed}/{name}/{clock}/"
                for layer,parts in (("major",ps),("sub",children),("third",grand)):
                    actors=_sample(_convert(parts),ages)
                    put(pref+layer,actors)
                    if layer!="third" and natural is not None and actors is not None:
                        out[pref+layer+"/nisarga_same_lord"]=(actors==natural).astype(float)
    # Preserve all five previously collated Kalachakra balance realizations.
    balances=[longitude_balance(moon_longitude)]+[x.balance for x in time_balance_arms(crossings)]
    if len(balances)!=len(KALA):raise RuntimeError("balance roster changed")
    for label,b in zip(KALA,balances):
        if b is None:continue
        ps=b.periods;child=[q for p in ps for q in antardasha_window(b,p)]
        for clock,days in CLOCKS.items():
            ages=t/days;pref=f"vedic_kalachakra/{label}/{clock}/"
            for layer,parts in (("major",ps),("sub",child)):
                put(pref+layer,_sample(_convert(parts),ages))
    for label,rem in (("angular_fraction",1-elapsed),("actual_nakshatra_time",opts["actual_nakshatra_time"].remaining_fraction)):
        for clock,days in CLOCKS.items():
            age=t/days
            p=_yogini(n,rem,float(age[-1]))
            put(f"vedic_yogini/{label}/{clock}",_sample(p,age))
    for clock,days,mode in (("savana_360",360.,"savanna_360"),("existing_tropical_3652425",365.2425,"tropical")):
        ages=t/days
        ps=build_timeline(float(moon_longitude),year_basis=mode,horizon_years=float(ages[-1]+1))
        actors=_sample([(p.start_age_years,p.end_age_years,p.planet) for p in ps],ages)
        for gate in ASHTO_GATES:
            if eligibility.get(gate) is True:put(f"vedic_ashtottari/{gate}/{clock}",actors)
    return out
