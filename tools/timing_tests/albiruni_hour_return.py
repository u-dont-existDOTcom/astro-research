"""Al-Biruni §§390–391, 522: birth-hour and actual revolution geometry.

Separate candidates; no claim about medical, financial or other outcomes.
"""
from fractions import Fraction as F
from math import isfinite
from datetime import timedelta, timezone
import numpy as np
from .persian_firdaria import SPHERES, DOMICILES
from .albiruni_revolutions import CLOCKS, CLASSES, year_bounds

# ISO Python weekday, Monday first; §390 first-hour sequence by weekday.
WEEKDAY_LORDS=("Moon","Mars","Mercury","Jupiter","Venus","Saturn","Sun")
HORIZONS=("apparent_upper_limb","geometric_center")
SEEDS=("unequal_apparent_upper_limb","unequal_geometric_center",
       "whole_day_apparent_upper_limb","whole_day_geometric_center")
RETURN_LAYERS=("solar_year_asc_lord","solar_month_asc_lord")

def temporal_hour(birth,rise,set_,next_rise,weekday):
    """Half-open 12 daylight and 12 nighttime intervals. Weekday of sunrise."""
    if type(weekday) is not int or not 0<=weekday<7 or not all(
        type(x) in (int,F) for x in (birth,rise,set_,next_rise)):
        raise ValueError("exact elapsed coordinates and sunrise weekday required")
    if not rise<=birth<next_rise or not rise<set_<next_rise:
        raise ValueError("unbracketed sunrise/sunset support")
    if birth<set_:
        i=int(12*F(birth-rise,set_-rise))
    else:
        i=12+int(12*F(birth-set_,next_rise-set_))
    return i,SPHERES[(SPHERES.index(WEEKDAY_LORDS[weekday])+i)%7]

def horizon_bracket(birth_jd,lat,lon,horizon):
    """Use Swiss ephemeris rise/set at sea level, refuse unsupported polar days."""
    import swisseph as swe
    if horizon not in HORIZONS+('apparent_center',) or not all(isfinite(x) for x in (birth_jd,lat,lon)) or not -90<lat<90 or not -180<=lon<=180:
        raise ValueError("invalid horizon input")
    mask=0 if horizon=="apparent_upper_limb" else swe.BIT_DISC_CENTER
    if horizon=="geometric_center":mask |= swe.BIT_NO_REFRACTION
    def find(t,kind):
        try:
            status,data=swe.rise_trans(t,swe.SUN,kind|mask,(lon,lat,0),1013.25,15.,swe.FLG_SWIEPH)
        except swe.Error:
            return None
        x=data[0]
        return x if status==0 and isfinite(x) and x>=t and x-t<1.5 else None
    r=find(birth_jd-1.25,swe.CALC_RISE)
    if r is None or r>birth_jd:return None
    nr=find(r+1e-5,swe.CALC_RISE)
    if nr is not None and nr<=birth_jd:
        r=nr;nr=find(r+1e-5,swe.CALC_RISE)
    if nr is None or not r<=birth_jd<nr or nr-r>1.25:return None
    s=find(r+1e-5,swe.CALC_SET)
    if s is None or not r<s<nr:return None
    return tuple(F.from_float(float(x)) for x in (r,s,nr))

def birth_hour_seeds(birth, birth_jd, lat, lon):
    if birth.tzinfo is None:raise ValueError("aware birth needed")
    out=dict.fromkeys(SEEDS)
    for horizon in HORIZONS:
        br=horizon_bracket(birth_jd,lat,lon,horizon)
        if br is None:continue
        r,s,n=br
        # Convert preceding sunrise to birth-zone civil date, including DST.
        sunrise=(birth.astimezone(timezone.utc)+timedelta(days=float(r)-birth_jd)).astimezone(birth.tzinfo)
        w=sunrise.weekday()
        _,p=temporal_hour(F.from_float(float(birth_jd)),r,s,n,w)
        out["unequal_"+horizon]=p
        out["whole_day_"+horizon]=WEEKDAY_LORDS[w]
    return out

def solar_month_offsets(birth_jd, stop_offset, sun_longitude):
    """Roots of natal solar longitude + n*30°, actual geocentric longitudes."""
    if not all(isfinite(v) for v in (birth_jd,stop_offset)) or stop_offset<0:
        raise ValueError("invalid horizon")
    def lon(j):
        x=sun_longitude(j)
        if not isfinite(x) or not 0<=x<360:raise ValueError("invalid solar longitude")
        return x
    natal=lon(birth_jd);out=[0.];n=1
    while out[-1]<=stop_offset:
        target=(natal+30*n)%360
        def delta(j):return (lon(j)-target+180)%360-180
        mid=birth_jd+n*365.24219/12
        lo,hi=mid-5,mid+5
        if not -15<delta(lo)<0<delta(hi)<15:raise ValueError("solar-month root unbracketed")
        for _ in range(64):
            mid=(lo+hi)/2
            if hi-lo<1e-8 or mid in (lo,hi):break
            if delta(mid)<0:lo=mid
            else:hi=mid
        t=(lo+hi)/2-birth_jd
        if t<=out[-1]:raise ValueError("nonincreasing roots")
        out.append(t);n+=1
    return tuple(out)

def roster():
    return ([f"albiruni_hour/{seed}/{clock}/{kind}" for seed in SEEDS
        for clock in CLOCKS for kind in CLASSES]+
        [f"albiruni_actual_return/{layer}/{kind}" for layer in RETURN_LAYERS for kind in CLASSES])

def sampled_curves(elapsed_days, seeds, monthly_roots=None, return_asc=None):
    """Separate hour-seed/year clocks and actual revolution ASC rulers.

    return_asc(offset) receives elapsed root offset at explicit natal place.
    Whole-day seeds are Hindu-source comparators, not Babylonian hour seeds.
    """
    t=np.asarray(elapsed_days,dtype=float)
    if t.ndim!=1 or not len(t) or not np.isfinite(t).all() or np.any(np.diff(t)<=0):
        raise ValueError("increasing finite daily grid required")
    out=dict.fromkeys(roster())
    if t[0]<0:return out
    roots=None
    if monthly_roots is not None:
        r=np.asarray(monthly_roots,dtype=float)
        if r.ndim!=1 or len(r)<2 or r[0]!=0 or r[-1]<=t[-1] or not np.isfinite(r).all() or np.any(np.diff(r)<=0):
            raise ValueError("complete ordered month roots required")
        # Need next annual root even after last sample.
        roots=r[::12]
    sp=np.asarray(SPHERES);dom=np.asarray(DOMICILES)
    def put(prefix,actors):
        for kind,members in CLASSES.items():
            out[prefix+"/"+kind]=np.isin(actors,members).astype(float)
    for clock in CLOCKS:
        if clock=="external_return_equal":
            if roots is None:continue
            n=np.searchsorted(roots,t,side="right")-1
        else:
            _,year=year_bounds(0,clock);n=np.floor(t/float(year)).astype(int)
        for label in SEEDS:
            p=seeds.get(label)
            if p is None:continue
            if p not in SPHERES:raise ValueError("unknown seed")
            put(f"albiruni_hour/{label}/{clock}",sp[(SPHERES.index(p)+n)%7])
    if roots is not None and return_asc is not None:
        for layer,rr in zip(RETURN_LAYERS,(roots,r)):
            idx=np.searchsorted(rr,t,side="right")-1
            # Only evaluate roots actually used by daily samples.
            uniq,inv=np.unique(idx,return_inverse=True)
            angles=[return_asc(float(rr[i])) for i in uniq]
            if any(a is None or not isfinite(a) or not 0<=a<360 for a in angles):
                continue
            actors=dom[np.asarray([int(a//30) for a in angles])][inv]
            put("albiruni_actual_return/"+layer,actors)
    return out
