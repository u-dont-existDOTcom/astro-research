"""Al-Biruni §522 time-lord coordinates, explicitly separated clocks.

No historical outcome claims. Exact rational elapsed days, independent
annual planet, annual sign, nested 13-part periods, week/day signs.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from .persian_firdaria import SPHERES,DOMICILES

MONTH_PRINTED=F(28)+F(111,1440)
SUB_PRINTED=F(2)+F(230,1440)
YEAR_FROM_PRINTED_MONTH=13*MONTH_PRINTED
CLOCKS=("printed_last_sub_reconciled","egyptian_365_equal","julian_36525_equal","external_return_equal")
DAY_ORIGINS=("week_sign","radix")
DIRECTIONS=("forward","backward")

@dataclass(frozen=True)
class SignPeriod:
    start:F
    end:F
    sign:int
    @property
    def lord(self):return DOMICILES[self.sign]

def _exact(x):
    if type(x) not in (int,F):raise ValueError("exact day offset required")
    return F(x)

def _sign(x):
    if type(x) is not int or not 0<=x<12:raise ValueError("integer sign index required")
    return x

def _year(n):
    if type(n) is not int or n<0:raise ValueError("completed year count required")
    return n

def sphere_year_lord(seed,completed_years):
    """ASC domicile lord or externally sourced birth-hour lord seed."""
    if seed not in SPHERES:raise ValueError("explicit planetary seed required")
    return SPHERES[(SPHERES.index(seed)+_year(completed_years))%7]

def year_bounds(n,clock,returns=None):
    n=_year(n)
    if clock=="external_return_equal":
        if returns is None or n+1>=len(returns):raise ValueError("return boundaries unavailable")
        a,b=map(_exact,(returns[n],returns[n+1]))
        if not 0<=a<b or _exact(returns[0])!=0:raise ValueError("postbirth return grid required")
        return a,b
    if returns is not None:raise ValueError("external boundaries require external clock")
    y={"printed_last_sub_reconciled":YEAR_FROM_PRINTED_MONTH,"egyptian_365_equal":F(365),
       "julian_36525_equal":F(1461,4)}.get(clock)
    if y is None:raise ValueError("explicit supported clock required")
    return n*y,(n+1)*y

def annual_sign(asc,n,clock,returns=None):
    asc=_sign(asc);a,b=year_bounds(n,clock,returns)
    return SignPeriod(a,b,(asc+n)%12)

def months(asc,n,clock,returns=None):
    y=annual_sign(asc,n,clock,returns);m=(y.end-y.start)/13
    return tuple(SignPeriod(y.start+i*m,y.start+(i+1)*m,(y.sign+i)%12) for i in range(13))

def subperiods(month,clock):
    """Nested start at monthly sign is an explicit interpretation.

    Printed durations leave a one-minute residual per month; retain the
    first twelve literal offsets and assign the residual to the last.
    Other modes divide the actual supplied monthly span evenly.
    """
    if clock not in CLOCKS or not isinstance(month,SignPeriod) or month.end<=month.start:
        raise ValueError("supported clock and positive monthly interval required")
    if clock=="printed_last_sub_reconciled":
        if month.end-month.start!=MONTH_PRINTED:raise ValueError("printed month span mismatch")
        span=SUB_PRINTED
    else:span=(month.end-month.start)/13
    return tuple(SignPeriod(month.start+i*span,month.end if i==12 else month.start+(i+1)*span,
                            (month.sign+i)%12) for i in range(13))

def week_day(asc,elapsed,*,origin,direction):
    """Completed elapsed days divided by 7; day count restarts weekly.

    The ambiguous week-lord/ASC starting phrase and forward/backward
    readings are preserved as separate coordinates.
    """
    a=_sign(asc);t=_exact(elapsed)
    if t<0 or origin not in DAY_ORIGINS or direction not in DIRECTIONS:
        raise ValueError("explicit postbirth week/day convention required")
    q,r=divmod(t//1,7)
    week=(a+q)%12
    s=week if origin=="week_sign" else a
    return week,(s+(r if direction=="forward" else -r))%12

def coordinates(asc,elapsed,clock,*,origin,direction,birth_hour_lord=None,returns=None):
    """No silent substitution for unsupplied Babylonian birth-hour seed."""
    t=_exact(elapsed);a=_sign(asc)
    if t<0 or clock not in CLOCKS:raise ValueError("explicit postbirth clock required")
    if clock=="external_return_equal":
        if returns is None:raise ValueError("return boundaries unavailable")
        from bisect import bisect_right
        rr=tuple(map(_exact,returns))
        if len(rr)<2 or rr[0]!=0 or any(x>=y for x,y in zip(rr,rr[1:])) or t>=rr[-1]:
            raise ValueError("ordered complete return support required")
        n=bisect_right(rr,t)-1
    else:
        lo,hi=year_bounds(0,clock,returns);n=t//(hi-lo)
    y=annual_sign(a,n,clock,returns)
    m=next(p for p in months(a,n,clock,returns) if p.start<=t<p.end)
    sub=next(p for p in subperiods(m,clock) if p.start<=t<p.end)
    w,d=week_day(a,t,origin=origin,direction=direction)
    return {"year_number":n,"asc_sphere_year_lord":sphere_year_lord(DOMICILES[a],n),
            "hour_sphere_year_lord":None if birth_hour_lord is None else sphere_year_lord(birth_hour_lord,n),
            "year":y,"month":m,"subperiod":sub,"week_sign":w,"day_sign":d}

def solar_return_offsets(birth_jd,stop_offset,sun_longitude):
    """Compute explicit geocentric tropical solar return offsets.

    A callback supplies the longitude in [0,360). Each subsequent return
    must bracket the birth longitude near its mean tropical anniversary.
    No calendar year, solar-return chart or relocated ASC is inferred.
    """
    from math import isfinite
    if not isfinite(birth_jd) or not isfinite(stop_offset) or stop_offset<0:
        raise ValueError("finite birth and nonnegative horizon required")
    def lon(j):
        l=sun_longitude(j)
        if not isfinite(l) or not 0<=l<360:raise ValueError("invalid solar longitude")
        return l
    target=lon(birth_jd)
    def delta(j):return (lon(j)-target+180)%360-180
    out=[F(0)]
    n=1
    while out[-1]<=stop_offset:
        mid=birth_jd+n*365.24219;lo=mid-5;hi=mid+5
        if not -15<delta(lo)<0<delta(hi)<15:
            raise ValueError("solar return root not bracketed")
        for _ in range(64):
            mid=(lo+hi)/2
            if hi-lo<1e-8 or mid in (lo,hi):break
            if delta(mid)<0:lo=mid
            else:hi=mid
        offset=F.from_float(float((lo+hi)/2-birth_jd))
        if offset<=out[-1]:raise ValueError("nonincreasing solar returns")
        out.append(offset);n+=1
    return tuple(out)

CLASSES={"benefic":("Jupiter","Venus"),"malefic":("Saturn","Mars")}
LAYERS=("asc_sphere_year_lord","year_sign_lord","month_sign_lord","subperiod_sign_lord")

def sampled_roster():
    return ([f"albiruni/{clock}/{layer}/{which}" for clock in CLOCKS
             for layer in LAYERS for which in CLASSES]
            +[f"albiruni/weekly_sign/{which}" for which in CLASSES]
            +[f"albiruni/daily_sign/{origin}/{direction}/{which}"
              for origin in DAY_ORIGINS for direction in DIRECTIONS for which in CLASSES])

def sampled_curves(ascendant,elapsed_days,*,returns=None):
    """Daily sampling at supplied instants, not integrated civil-bin exposure.

    Missing real-return support removes only that clock. The Babylonian
    hour seed is deliberately not scored until the birth-hour algorithm is
    specified against an actual horizon and weekday convention.
    """
    from math import isfinite
    import numpy as np
    t=np.asarray(elapsed_days,dtype=float)
    if t.ndim!=1 or not len(t) or not np.isfinite(t).all() or np.any(np.diff(t)<=0):
        raise ValueError("strict daily sample grid required")
    out=dict.fromkeys(sampled_roster())
    if t[0]<0:return out
    if not isfinite(ascendant) or not 0<=ascendant<360:raise ValueError("normalized ASC required")
    a=int(ascendant//30)
    dom=np.asarray(DOMICILES);spheres=np.asarray(SPHERES)
    seed=SPHERES.index(DOMICILES[a])
    def record(pref,actors):
        for which,members in CLASSES.items():
            out[pref+"/"+which]=np.isin(actors,members).astype(float)
    for clock in CLOCKS:
        if clock=="external_return_equal":
            if returns is None:continue
            rr=np.asarray([float(_exact(x)) for x in returns])
            if len(rr)<2 or rr[0]!=0 or np.any(np.diff(rr)<=0) or t[-1]>=rr[-1]:
                raise ValueError("ordered complete solar-return grid required")
            n=np.searchsorted(rr,t,side="right")-1;start=rr[n];width=rr[n+1]-start
        else:
            _,span=year_bounds(0,clock);w=float(span)
            n=np.floor(t/w).astype(int);start=n*w;width=w
        mspan=width/13
        m=np.clip(np.floor((t-start)/mspan).astype(int),0,12)
        offset=t-start-m*mspan
        subspan=float(SUB_PRINTED) if clock=="printed_last_sub_reconciled" else mspan/13
        sub=np.clip(np.floor(offset/subspan).astype(int),0,12)
        pref=f"albiruni/{clock}/"
        record(pref+LAYERS[0],spheres[(seed+n)%7])
        record(pref+LAYERS[1],dom[(a+n)%12])
        record(pref+LAYERS[2],dom[(a+n+m)%12])
        record(pref+LAYERS[3],dom[(a+n+m+sub)%12])
    q,r=np.divmod(np.floor(t).astype(int),7);week=(a+q)%12
    record("albiruni/weekly_sign",dom[week])
    for origin in DAY_ORIGINS:
        for direction in DIRECTIONS:
            s=week if origin=="week_sign" else a
            d=(s+(r if direction=="forward" else -r))%12
            record(f"albiruni/daily_sign/{origin}/{direction}",dom[d])
    return out
