"""Alternative practical realizations of printed nominal direction ages.

These are modern elapsed-time/calendar comparators, not a recovery of
Lilly's historical Julian civil calendar or an outcome prediction.
"""
from __future__ import annotations

from calendar import monthrange
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from .lilly_primary_direction_keys import (
    NAIBOD_ARCSECONDS, ptolemy_nominal_age, printed_naibod_age, MINUTE_DH,
)

MODERN_YEAR = Fraction("365.24219")
TABLE_MAX = 90*60+59
PT = ("ptolemy_continuous_tropical", "ptolemy_nominal_360", "ptolemy_gregorian_components")
NB = ("naibod_constant_tropical", "naibod_printed_365", "naibod_printed_36525", "naibod_printed_gregorian_components")


def _utc(value):
    if not isinstance(value, datetime) or value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("explicit aware birth instant required")
    return value.astimezone(timezone.utc)


def _days(delta):
    return Fraction(delta.days) + Fraction(delta.seconds,86400) + Fraction(delta.microseconds,86400*10**6)


def calendar_components(birth, *, years, months=0, days=0, hours=0):
    """Modern Gregorian UTC; combine months first, clamp invalid day once.

    Subsequent days/hours are elapsed UTC arithmetic. No local DST or
    old-style calendar ambiguity is implicitly resolved.
    """
    birth = _utc(birth)
    if any(type(x) is not int or x < 0 for x in (years,months,days,hours)):
        raise ValueError("nonnegative integer nominal components required")
    year, m0 = divmod(birth.year*12 + birth.month-1 + 12*years + months,12)
    month = m0+1
    if not 1 <= year <= 9999:
        raise ValueError("Gregorian realization outside datetime domain")
    shifted = birth.replace(year=year,month=month,day=min(birth.day,monthrange(year,month)[1]))
    return _days(shifted + timedelta(days=days,hours=hours) - birth)


def nominal_offsets(arcminutes, birth):
    """Seven declared elapsed-day alternatives; missing printed cells remain None.

    Arcminutes are exact nonnegative integers, not hidden rounded angles.
    None is an unavailable source table row, never a zero elapsed time.
    """
    birth = _utc(birth)
    y,m,d = ptolemy_nominal_age(arcminutes)
    r = {PT[0]:Fraction(arcminutes,60)*MODERN_YEAR,
         PT[1]:Fraction(y*360+m*30+d),
         PT[2]:calendar_components(birth,years=y,months=m,days=d),
         NB[0]:Fraction(arcminutes*60,NAIBOD_ARCSECONDS)*MODERN_YEAR}
    r.update(dict.fromkeys(NB[1:]))
    if arcminutes <= TABLE_MAX and MINUTE_DH[arcminutes%60] is not None:
        y,d,h=printed_naibod_age(arcminutes)
        r.update({
            NB[1]:Fraction(y*365+d)+Fraction(h,24),
            NB[2]:Fraction(y)*Fraction(1461,4)+d+Fraction(h,24),
            NB[3]:calendar_components(birth,years=y,days=d,hours=h),
        })
    return r


def printed_sweep():
    """Enumerate every admitted literal p713/p714 arcminute; no interpolation."""
    values={}
    unresolved=[]
    for arc in range(TABLE_MAX+1):
        if MINUTE_DH[arc%60] is None:
            unresolved.append(arc)
            continue
        y,d,h=printed_naibod_age(arc)
        values[arc]=Fraction(y*365+d)+Fraction(h,24)
    diffs={a:values[a]-values[a-1] for a in values if a-1 in values}
    errors={a:v-Fraction(a*60,NAIBOD_ARCSECONDS)*MODERN_YEAR for a,v in values.items()}
    return {"values":values,"unresolved":tuple(unresolved),
            "adjacent_nonincreasing":{a:v for a,v in diffs.items() if v<=0},
            "minimum_error_arc":min(errors,key=errors.get),"maximum_error_arc":max(errors,key=errors.get),
            "minimum_error":min(errors.values()),"maximum_error":max(errors.values())}
