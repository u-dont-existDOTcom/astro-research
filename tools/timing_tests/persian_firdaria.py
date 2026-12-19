"""Source-defined Firdaria schedules and separately labeled diagnostic curves.

Al-Biruni §§395,438–439; Döşer/Dykes handbook ch.3. No outcome weights.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isfinite
import numpy as np

SPHERES=("Saturn","Jupiter","Mars","Sun","Venus","Mercury","Moon")
YEARS=dict(zip(SPHERES,(11,12,7,10,8,13,9))) | {"NN":3,"SN":2}
ORDERS=("nodes_last","nodes_after_mars")
CLOCKS={"egyptian_365":F(365),"julian_mean_36525":F(1461,4),"legacy_tropical_36524219":F("365.24219")}
BENEFIC={"Jupiter","Venus"}
MALEFIC={"Saturn","Mars"}
DOMICILES=("Mars","Venus","Mercury","Moon","Sun","Mercury","Venus","Mars","Jupiter","Saturn","Saturn","Jupiter")
EXALTATIONS={0:"Sun",1:"Moon",3:"Jupiter",5:"Mercury",6:"Saturn",9:"Mars",11:"Venus"}
FEATURES=("major_entry","planetary_subperiod_entry","all_state_entry","node_fraction",
          "major_benefic_fraction","major_malefic_fraction",
          "sub_benefic_fraction","sub_malefic_fraction",
          "major_angular_occupation_fraction","sub_angular_occupation_fraction",
          "major_angular_domicile_ruler_fraction","sub_angular_domicile_ruler_fraction",
          "major_natal_domicile_or_exaltation_fraction","sub_natal_domicile_or_exaltation_fraction")

@dataclass(frozen=True)
class Period:
    start:F
    end:F
    major:str
    sub:str|None
    major_entry:bool

def major_order(day_birth,order):
    if type(day_birth) is not bool or order not in ORDERS:
        raise ValueError("explicit sect and node placement required")
    i=SPHERES.index("Sun" if day_birth else "Moon")
    seq=SPHERES[i:]+SPHERES[:i]
    if order=="nodes_last":
        return seq+("NN","SN")
    i=seq.index("Mars")+1
    return seq[:i]+("NN","SN")+seq[i:]

def cycle(day_birth,order,clock,cycle_number=0):
    """Half-open exact elapsed-day intervals; nodes have no sublord."""
    if clock not in CLOCKS or type(cycle_number) is not int or cycle_number<0:
        raise ValueError("explicit clock and nonnegative integer cycle required")
    y=CLOCKS[clock];t=75*y*cycle_number;out=[]
    for p in major_order(day_birth,order):
        span=YEARS[p]*y
        if p not in SPHERES:
            out.append(Period(t,t+span,p,None,True))
        else:
            j=SPHERES.index(p);rot=SPHERES[j:]+SPHERES[:j]
            out.extend(Period(t+span*k/7,t+span*(k+1)/7,p,q,k==0)
                       for k,q in enumerate(rot))
        t+=span
    assert t==75*y*(cycle_number+1)
    return tuple(out)

def periods(day_birth,order,clock,start,stop):
    if any(isinstance(v,bool) or not isinstance(v,(int,F)) for v in (start,stop)) or not 0<=start<stop:
        raise ValueError("ordered exact postbirth offsets required")
    if clock not in CLOCKS:
        raise ValueError("unknown clock")
    span=75*CLOCKS[clock]
    n=start//span
    while n*span<stop:
        yield from (p for p in cycle(day_birth,order,clock,n) if p.end>start and p.start<stop)
        n+=1

def roster():
    return [f"firdaria/{o}/{clock}/{f}" for o in ORDERS for clock in CLOCKS for f in FEATURES]

def _exposure(states,edges,active):
    starts=np.array([float(p.start) for p in states])
    ends=np.array([float(p.end) for p in states])
    if starts[0]>edges[0] or ends[-1]<edges[-1] or not np.array_equal(starts[1:],ends[:-1]):
        raise ValueError("period grid gap")
    active=np.asarray(active,dtype=float)
    idx=np.clip(np.searchsorted(starts,edges,side="right")-1,0,len(starts)-1)
    prefix=np.r_[0.,np.cumsum((ends-starts)*active)]
    area=prefix[idx]+(np.clip(edges,starts[idx],ends[idx])-starts[idx])*active[idx]
    return np.clip(np.diff(area)/np.diff(edges),0.,1.)

def _entries(starts,edges):
    a=np.asarray([float(s) for s in starts if s>0])
    idx=np.searchsorted(edges,a,side="right")-1
    idx=idx[(idx>=0)&(idx<len(edges)-1)]
    return np.bincount(idx,minlength=len(edges)-1).astype(float)

def chart_curves(positions,ascendant,day_birth,elapsed_edges):
    """Integrate features across actual local-civil-day bins, not noon samples.

    Natural classes and angular/dignity markers are unsigned research
    diagnostics, not compound Firdaria judgments. Nodes are neither
    planetary benefics nor malefics in this classifier.
    """
    edges=np.asarray(elapsed_edges,dtype=float)
    if edges.ndim!=1 or len(edges)<2 or not np.isfinite(edges).all() or np.any(np.diff(edges)<=0):
        raise ValueError("strict ordered finite day edges required")
    if type(day_birth) is not bool:
        raise ValueError("explicit sect required")
    out=dict.fromkeys(roster())
    if edges[0]<0:return out
    # Schedule-only features remain available if natal geometry missing.
    natal=None
    if ascendant is not None and isfinite(ascendant) and 0<=ascendant<360 and all(
        p in positions and isfinite(positions[p]) and 0<=positions[p]<360 for p in SPHERES):
        a=int(ascendant//30);s={p:int(positions[p]//30) for p in SPHERES}
        angles={(a+i)%12 for i in (0,3,6,9)}
        natal={
            "angular_occupation":{p for p in SPHERES if s[p] in angles},
            "angular_domicile_ruler":{DOMICILES[x] for x in angles},
            "natal_domicile_or_exaltation":{p for p in SPHERES if DOMICILES[s[p]]==p or EXALTATIONS.get(s[p])==p}}
    start,stop=map(F.from_float,(float(edges[0]),float(edges[-1])))
    for order in ORDERS:
        for clock in CLOCKS:
            ps=list(periods(day_birth,order,clock,start,stop))
            pref=f"firdaria/{order}/{clock}/"
            out[pref+"major_entry"]=_entries([p.start for p in ps if p.major_entry],edges)
            out[pref+"planetary_subperiod_entry"]=_entries([p.start for p in ps if p.sub is not None],edges)
            out[pref+"all_state_entry"]=_entries([p.start for p in ps],edges)
            out[pref+"node_fraction"]=_exposure(ps,edges,[p.sub is None for p in ps])
            for layer in ("major","sub"):
                for which,actors in (("benefic",BENEFIC),("malefic",MALEFIC),*((natal or {}).items())):
                    out[pref+layer+"_"+which+"_fraction"]=_exposure(ps,edges,[getattr(p,layer) in actors for p in ps])
    return out
