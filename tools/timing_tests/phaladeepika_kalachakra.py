"""Phaladeepika 22.1–3, 10: the distinct pada-order school.

No participant data, lifespan calculation or event forecast is embedded.
The mnemonic-row school of verse 11 is a separate source candidate.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from bphs_kalachakra_source import SIGNS, SIGN_YEARS, SIGN_LORDS, _fraction

# Verse 1's two explicit twelve-pada mappings (Kapoor pp.209–210).
# Use orientation names instead of importing BPHS's opposite wheel labels.
FORWARD = tuple(SIGNS)
REVERSE = ("Sc","Li","Vi","Le","Cn","Ge","Ta","Ar","Pi","Aq","Cp","Sg")
WRAP_POLICIES = ("stop_at_zodiac_end","repeat_pada_cycle")


def pada_index(nakshatra: int, pada: int) -> int:
    if type(nakshatra) is not int or not 1<=nakshatra<=27 or type(pada) is not int or not 1<=pada<=4:
        raise ValueError("valid one-based nakshatra and pada required")
    return (nakshatra-1)*4+pada-1


def assigned_sign(nakshatra: int, pada: int) -> str:
    """Alternate the direct and reversed triads; do not use standard D9 here."""
    block,position=divmod(pada_index(nakshatra,pada),12)
    return (FORWARD if block%2==0 else REVERSE)[position]


@dataclass(frozen=True)
class PadaPeriod:
    nakshatra: int
    pada: int
    zodiac_wrap: int
    sign: str
    lord: str
    full_start: Fraction
    full_end: Fraction
    visible_start: Fraction
    visible_end: Fraction


def pada_order_periods(nakshatra: int, pada: int, *, elapsed_fraction,
                       count: int, wrap_policy: str) -> tuple[PadaPeriod,...]:
    """Verse 10 opening sign fraction and subsequent pada-order periods.

    elapsed_fraction is independently supplied from the caller's time
    convention (primary) or angular fraction (explicit modern sensitivity).
    No BPHS row-total multiplier is applied. The caller must explicitly
    choose whether to repeat the 108-pada sequence past the zodiac end.
    """
    seed=pada_index(nakshatra,pada)
    f=_fraction(elapsed_fraction,"elapsed_fraction")
    if not 0<=f<1:
        raise ValueError("elapsed fraction must be in [0,1)")
    if type(count) is not int or not 1<=count<=108 or wrap_policy not in WRAP_POLICIES:
        raise ValueError("explicit count and wrap policy required")
    first=assigned_sign(nakshatra,pada)
    cursor=-f*SIGN_YEARS[first]
    result=[]
    for i in range(count):
        absolute=seed+i
        wrap,j=divmod(absolute,108)
        if wrap and wrap_policy=="stop_at_zodiac_end":break
        n,p=divmod(j,4)
        sign=assigned_sign(n+1,p+1)
        end=cursor+SIGN_YEARS[sign]
        result.append(PadaPeriod(n+1,p+1,wrap,sign,SIGN_LORDS[sign],
                                 cursor,end,max(cursor,Fraction(0)),end))
        cursor=end
    return tuple(result)


def time_fraction(elapsed_ghatikas,total_pada_ghatikas) -> Fraction:
    """Verse 10 time-based balance expressed as an elapsed fraction."""
    a=_fraction(elapsed_ghatikas,"elapsed_ghatikas")
    b=_fraction(total_pada_ghatikas,"total_pada_ghatikas")
    if b<=0 or not 0<=a<b:raise ValueError("elapsed ghatis outside positive pada duration")
    return a/b


def angular_fraction(moon_sidereal_longitude) -> tuple[int,int,Fraction]:
    """Engineering sensitivity, not verse 10's literal ghati calculation."""
    x=_fraction(moon_sidereal_longitude,"moon_sidereal_longitude")
    if not 0<=x<360:raise ValueError("longitude must be in [0,360)")
    position=x*Fraction(3,10)
    i=int(position)
    n,p=divmod(i,4)
    return n+1,p+1,position-i
