"""Sampled IV.27–29 coordinates; explicit competing calendar/anchor choices.

No source-specific judgment or event score; no assumption that an observed
sign change occurred exactly at the daily sample. Midpoint-sampled arrays
are separate from exact interval-based exposure.
"""
from __future__ import annotations
from math import floor, isfinite
import numpy as np
from .valens_critodemus_seuthos import RULERS, year_anchors

YEAR_DAYS={"egyptian_365":365.0,"julian_mean_36525":365.25}
ANCHORS=("broad_angular_four_places","narrow_asc_mc","night_waxing_gate")
MONTHS=("current_minus_natal_arc_sign","natal_minus_current_arc_sign",
        "current_minus_natal_sign_count","natal_minus_current_sign_count")
DAY_COUNT=("remainder_since_anniversary","elapsed_from_birth")
INTERCALARY=("none","completed_four_year_blocks","literal_quarter_per_year")
FLOORS=("zero_based_floor","inclusive_floor")

def _longitude(x):
    x=float(x)
    if not isfinite(x) or not 0<=x<360:raise ValueError("normalized longitude required")
    return x

def chart_anchor_readings(*,day_birth,sun,moon,asc,mc,fortune):
    """Whole-sign geometry sensitivity, not degree-exact ancient eligibility.

    Broad angles use whole-sign houses 1,4,7,10. Narrow uses the actual
    signs containing ASC or MC. Waxing is elongation between 0 and 180;
    exact syzygies abstain. The damaged Node clause is not bound.
    """
    if type(day_birth) is not bool:raise ValueError("explicit sect required")
    sun,moon,asc,mc,fortune=map(_longitude,(sun,moon,asc,mc,fortune))
    sign=lambda x:floor(x/30)
    angular=lambda x:(sign(x)-sign(asc))%3==0
    active=sun if day_birth else moon
    phase=(moon-sun)%360
    waxing=None if phase in (0,180) else phase<180
    names=year_anchors(day_birth=day_birth,luminary_angular=angular(active),
                         luminary_asc_mc=sign(active) in (sign(asc),sign(mc)),
                         fortune_angular=angular(fortune),moon_waxing=waxing,
                         node_alone_angular=None)
    lookup={"Sun":sun,"Moon":moon,"ASC":asc,"Fortune":fortune}
    return {k:None if names[k] is None else sign(lookup[names[k]]) for k in ANCHORS}

def sampled_coordinates(age_days, current_luminary, *, anchor_sign,natal_luminary,
                        year_clock,month_direction,day_count,intercalary,floor_mode):
    """Return separate year, month and day sign samples; no hidden defaults.

    Egyptian and mean-Julian year lengths are computational realizations,
    not a historical conversion. The two readings of days from the
    birth date and two quarter-year intercalary alternatives are retained.
    """
    if type(anchor_sign) is not int or not 0<=anchor_sign<12:raise ValueError("anchor sign")
    if (year_clock not in YEAR_DAYS or month_direction not in MONTHS
        or day_count not in DAY_COUNT or intercalary not in INTERCALARY or floor_mode not in FLOORS):
        raise ValueError("explicit declared clock variants required")
    nat=_longitude(natal_luminary)
    age=np.asarray(age_days,dtype=float)
    cur=np.asarray(current_luminary,dtype=float)
    if age.ndim!=1 or cur.shape!=age.shape or not len(age) or not np.isfinite(age).all() or not np.isfinite(cur).all() or np.any(age<0) or np.any(np.diff(age)<=0) or np.any((cur<0)|(cur>=360)):
        raise ValueError("strictly ordered postbirth samples and normalized longitudes required")
    years=np.floor(age/YEAR_DAYS[year_clock]).astype(int)
    year=(anchor_sign+years)%12
    if month_direction==MONTHS[0]:offset=np.floor(((cur-nat)%360)/30)
    elif month_direction==MONTHS[1]:offset=np.floor(((nat-cur)%360)/30)
    elif month_direction==MONTHS[2]:offset=np.floor(cur/30)-floor(nat/30)
    else:offset=floor(nat/30)-np.floor(cur/30)
    month=(year+offset.astype(int))%12
    remaining=(age-years*YEAR_DAYS[year_clock]) if day_count==DAY_COUNT[0] else age
    extra=np.zeros_like(age) if intercalary==INTERCALARY[0] else (
           years//4 if intercalary==INTERCALARY[1] else years/4)
    remainder=(5.25*years+remaining+extra)%12
    day=(month+np.floor(remainder).astype(int)-(floor_mode==FLOORS[1]))%12
    return {"annual_sign":year,"monthly_sign":month,"daily_sign":day,
            "completed_years":years,"daily_remainder":remainder}

def sampled_sign_signals(signs):
    """Simple exploratory sampled sign changes and natural-ruler classes."""
    s=np.asarray(signs)
    if s.ndim!=1 or not len(s) or not np.issubdtype(s.dtype,np.integer) or np.any((s<0)|(s>=12)):
        raise ValueError("integer sign sequence required")
    r=np.array(RULERS)[s]
    return {"sampled_sign_change":np.r_[0.,(s[1:]!=s[:-1]).astype(float)],
            "sampled_benefic_ruler":np.isin(r,("Jupiter","Venus")).astype(float),
            "sampled_malefic_ruler":np.isin(r,("Saturn","Mars")).astype(float)}

def phase_offset_entries(edges,syzygy_days,*,birth_day,anchor_before,anchor_after):
    """Explicit two readings of IV.28 natal distance from new/full phase.

    Inputs are astronomical elapsed days on one monotonic scale. Each later
    syzygy is a candidate month origin, shifted by natal lag after preceding
    syzygy or natal lead before following syzygy. These are different
    hypotheses, not proof of which phase the original text requires.
    """
    e=np.asarray(edges,dtype=float);s=np.asarray(syzygy_days,dtype=float)
    if e.ndim!=1 or len(e)<2 or s.ndim!=1 or not len(s) or not np.isfinite(e).all() or not np.isfinite(s).all() or np.any(np.diff(e)<=0) or np.any(np.diff(s)<=0):
        raise ValueError("strictly ordered finite edges and syzygies required")
    if not all(isfinite(v) for v in (birth_day,anchor_before,anchor_after)) or not anchor_before<=birth_day<=anchor_after or e[0]<birth_day:
        raise ValueError("bracketing natal phase and postbirth bins required")
    before=birth_day-anchor_before;after=anchor_after-birth_day
    if s[0]>e[0]-before or s[-1]<e[-1]+after:
        raise ValueError("phase list must cover both offset horizons")
    result={}
    for name,delta in (("lag_after_phase",before),("lead_before_phase",-after)):
        starts=s+delta
        idx=np.searchsorted(e,starts,side="right")-1
        keep=(idx>=0)&(idx<len(e)-1)&(starts>birth_day)
        result[name]=np.bincount(idx[keep],minlength=len(e)-1).astype(float)
    return result

SIGNALS=("sampled_sign_change","sampled_benefic_ruler","sampled_malefic_ruler")

def coordinate_roster():
    """All declared combinations; annual/month paths are not repeated per day mode."""
    for an in ANCHORS:
        for clock in YEAR_DAYS:
            prefix=f"seuthos/{an}/{clock}"
            yield f"{prefix}/annual"
            for mo in MONTHS:
                yield f"{prefix}/{mo}/monthly"
                for dc in DAY_COUNT:
                    for ic in INTERCALARY:
                        for fl in FLOORS:
                            yield f"{prefix}/{mo}/{dc}/{ic}/{fl}/daily"

def sampled_chart_curves(age_days, sun_samples, moon_samples, *,
                         day_birth,sun,moon,asc,mc,fortune):
    """Frozen distinct computational IDs, not independent historical methods.

    All arms abstain on a prebirth grid. A chart with unresolved anchor
    abstains only on that anchor family. No phase entry is merged with
    sampled sign changes (separate time resolution).
    """
    anchors=chart_anchor_readings(day_birth=day_birth,sun=sun,moon=moon,
                                  asc=asc,mc=mc,fortune=fortune)
    ages=np.asarray(age_days,dtype=float)
    if ages.ndim!=1 or not len(ages) or not np.isfinite(ages).all() or np.any(np.diff(ages)<=0):
        raise ValueError("strict sample grid required")
    result={f"{p}/{s}":None for p in coordinate_roster() for s in SIGNALS}
    if ages[0]<0:return result
    current=sun_samples if day_birth else moon_samples
    natal=sun if day_birth else moon
    def enter(path,signs):
        for k,v in sampled_sign_signals(signs).items():result[f"{path}/{k}"]=v
    for an,a in anchors.items():
        if a is None:continue
        for clock in YEAR_DAYS:
            prefix=f"seuthos/{an}/{clock}"
            for im,mo in enumerate(MONTHS):
                for idc,dc in enumerate(DAY_COUNT):
                    for iic,ic in enumerate(INTERCALARY):
                        for ifl,fl in enumerate(FLOORS):
                            c=sampled_coordinates(ages,current,anchor_sign=a,natal_luminary=natal,
                              year_clock=clock,month_direction=mo,day_count=dc,
                              intercalary=ic,floor_mode=fl)
                            if idc==iic==ifl==0:
                                if im==0:enter(f"{prefix}/annual",c["annual_sign"])
                                enter(f"{prefix}/{mo}/monthly",c["monthly_sign"])
                            enter(f"{prefix}/{mo}/{dc}/{ic}/{fl}/daily",c["daily_sign"])
    return result

def next_syzygy(jd,longitudes):
    """Next new/full phase at or after jd; exact root bracket, no linear proxy."""
    if not isfinite(jd):raise ValueError("finite Julian day required")
    def phase(t):
        a,b=map(_longitude,longitudes(t));return (b-a)%360
    ref=phase(jd)
    if ref in (0.,180.):return jd,("new" if ref==0 else "full"),longitudes(jd)[1]
    target=180. if ref<180 else 360.
    lo=float(jd);prev=ref
    # Track unwrapped phase near target by following successive half-day increments.
    acc=ref
    for i in range(1,72):
        hi=float(jd)+i/2
        q=phase(hi)
        step=(q-prev+180)%360-180
        if not 0<step<20:raise ValueError("unsupported relative lunar phase")
        if acc+step>=target:break
        lo,prev,acc=hi,q,acc+step
    else:raise ValueError("no following syzygy found")
    for _ in range(64):
        mid=(lo+hi)/2
        if hi-lo<=1e-8 or mid in (lo,hi):break
        v=(phase(mid)-target+180)%360-180
        if v<0:lo=mid
        else:hi=mid
    t=(lo+hi)/2
    return t,("full" if target==180 else "new"),longitudes(t)[1]

def phase_sequence(start,stop,longitudes):
    """Return all new and full roots bracketing a padded grid."""
    from .valens_exposure import previous_syzygy
    if not isfinite(start) or not isfinite(stop) or stop<=start:
        raise ValueError("ordered finite phase horizon required")
    t,kind,_=previous_syzygy(start,longitudes)
    roots=[(t,kind)]
    while t<stop:
        prev=t
        t,kind,_=next_syzygy(t+.05,longitudes)
        if t<=prev or t-prev>36 or kind==roots[-1][1]:raise ValueError("phase sequence gap")
        roots.append((t,kind))
    return tuple(roots)
