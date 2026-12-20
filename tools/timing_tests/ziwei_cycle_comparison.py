"""Daily rank diagnostics of source-defined Zi Wei cycle contacts, not event claims."""
from itertools import product
import numpy as np

PROVIDERS=("sxtwl","lunar-python")
CLOCKS=("beijing_utc8","birthplace_civil")
LATE=("same_day","next_day")
LEAPS=("same","next","split15")
ANNUAL=("lunar_new_year","li_chun")
STARTS=("classical_adjacent_palace","jielan_edited_life_start")
TRIGGERS=("tai_sui_life","minor_life","tai_sui_minor")
MAJOR=("decade_minor","decade_tai_sui")

def specs():
    return product(PROVIDERS,CLOCKS,LATE,LEAPS,ANNUAL)

def roster():
    out=[]
    for a in specs():
        prefix="ziwei_cycle/"+"/".join(a)+"/"
        out.extend(prefix+x for x in TRIGGERS)
        out.extend(prefix+start+"/"+x for start,x in product(STARTS,MAJOR))
    return out

def geometry(natal, gender, age_year, annual_year, birth_year):
    from ziwei_classical_cycles import ZiWeiCycleInput, calculate_cycles
    from ziwei_calendar import ganzhi
    age=np.asarray(age_year)-birth_year+1
    annual=np.asarray(annual_year)
    if age.shape!=annual.shape or age.ndim!=1 or len(age)==0:
        raise ValueError("matching daily age and annual labels required")
    out={x:np.zeros(len(age),dtype=bool) for x in TRIGGERS}
    out.update({s+"/"+x:np.zeros(len(age),dtype=bool) for s,x in product(STARTS,MAJOR)})
    if np.min(age)<1:
        return {k:None for k in out}
    major_available=True
    # A cycle state is constant for an age/year-label pair. Never infer
    # the pre-major limit from a missing decade branch.
    for a,y in np.unique(np.stack((age,annual),axis=1),axis=0):
        mask=(age==a)&(annual==y)
        for s in STARTS:
            c=calculate_cycles(ZiWeiCycleInput(natal.palace_branches,gender,
                "yang" if natal.year_stem%2==0 else "yin",natal.bureau,natal.year_branch,
                int(a),ganzhi(int(y))[1],s,"branch_order"))
            out["tai_sui_life"][mask]=c.tai_sui_palace_index==0
            out["minor_life"][mask]=c.minor_palace_index==0
            out["tai_sui_minor"][mask]=c.minor_tai_sui_same_palace
            if c.decade_palace_index is None:
                major_available=False
            else:
                out[s+"/decade_minor"][mask]=c.decade_minor_same_palace
                out[s+"/decade_tai_sui"][mask]=c.decade_tai_sui_same_palace
    if not major_available:
        for s,x in product(STARTS,MAJOR):out[s+"/"+x]=None
    return out

def target_labels(days):
    """Fixed UTC+08 calendar meridian; lunar nominal age, separate annual modes."""
    from ziwei_calendar import BEIJING, year_label
    from ziwei_civil_calendar import boundary_map
    years=tuple({d.astimezone(BEIJING).year for d in days})
    result={}
    for provider in PROVIDERS:
        bounds=boundary_map(years,provider)
        for mode in ANNUAL:
            # Don't compare UT1 term witnesses with UTC instants.
            if mode=="li_chun" and any(b.time_scale!="UTC" for b in bounds.values()):
                result[provider,mode]=None
            else:
                result[provider,mode]=np.array([year_label(d,bounds,mode=mode,civil_zone=BEIJING) for d in days])
    return result

def sampled_curves(birth,days,labels,gender,zone):
    from ziwei_civil_calendar import civil_birth_candidates
    if gender not in ("male","female") or birth>min(days):
        return dict.fromkeys(roster())
    candidates={}
    for provider in PROVIDERS:
        result=civil_birth_candidates(birth,birthplace_zone=zone,clock_bases=CLOCKS,
            calendar_meridians=("fixed_120e",),late_zi_policies=LATE,
            year_modes=("lunar_new_year",),leap_policies=LEAPS,
            calendar_providers=(provider,),boundary_providers=(provider,))
        for c in result.candidates:
            key=(provider,c.clock_basis,c.late_zi,c.leap_policy)
            if key in candidates:raise RuntimeError("ambiguous birth chart")
            candidates[key]=c
    out={}
    # Distinct source policies may produce identical natal/period coordinates.
    # Cache identical geometry but retain identities for the empirical roster.
    cache={}
    for a in specs():
        provider,clock,late,leap,mode=a
        c=candidates.get(a[:4])
        prefix="ziwei_cycle/"+"/".join(a)+"/"
        annual=labels[provider,mode]
        if c is None or annual is None:
            out.update({k:None for k in roster() if k.startswith(prefix)})
            continue
        n=c.natal
        key=(provider,mode,c.year_label,n.year_stem,n.year_branch,n.bureau,n.palace_branches)
        if key not in cache:
            cache[key]=geometry(n,gender,labels[provider,"lunar_new_year"],annual,c.year_label)
        out.update({prefix+k:v for k,v in cache[key].items()})
    return out
