"""Explicit eligibility before computing one cycle of seven BPHS sequences."""
from fractions import Fraction as F
import numpy as np

from .bphs_dasha_eligibility import ChartContext, evaluate_eligibility
from .bphs_nakshatra_dasha import build_sequence, SEQUENCES
from .persian_firdaria import DOMICILES
from .phaladeepika_nakshatra_nisarga import angular_star, balance_options

SYSTEMS = tuple(SEQUENCES) + ("Shatabdika",)
CLOCKS = {"savana_360":360., "julian_36525":365.25}
CLASSES = {"benefic":("Jupiter","Venus"), "malefic":("Saturn","Mars")}
POLICIES = ("actual_nakshatra_time","angular_fraction","full_first_period")


def gates(context):
    return {x.system+"/"+x.variant:x.eligible for x in evaluate_eligibility(context)
            if x.system in SYSTEMS}


def policies(name):
    return POLICIES[:2] if name.startswith("Dwisaptati-sama/") else POLICIES


def roster():
    return [f"vedic_conditional/{name}/{policy}/{clock}/{kind}"
            for name in gates(ChartContext()) for policy in policies(name)
            for clock in CLOCKS for kind in CLASSES]


def divisions(asc):
    if not np.isfinite(asc) or not 0 <= asc < 360:
        raise ValueError("normalized ascendant required")
    x = F.from_float(float(asc))
    sign = int(x//30)
    part = x%30
    hora = "Sun" if (sign%2 == 0) == (part < 15) else "Moon"
    d9 = (sign + (0,8,4)[sign%3] + int(part*9//30))%12
    d12 = (sign + int(part*12//30))%12
    return sign,hora,d9,d12


def context(sid, night):
    if type(night) is not bool:
        raise ValueError("explicit sect required")
    if any(not np.isfinite(v) or not 0 <= v < 360 for v in sid.values()):
        raise ValueError("normalized coordinates required")
    sign,hora,d9,d12 = divisions(sid["ASC"])
    def lord(house):
        return int(sid[DOMICILES[(sign+house-1)%12]]//30)
    phase = (sid["Moon"]-sid["Sun"])%360
    paksha = None if phase in (0.,180.) else ("shukla" if phase < 180 else "krishna")
    return ChartContext(lagna_sign=sign,lagna_lord_sign=lord(1),
        seventh_lord_sign=lord(7),tenth_lord_sign=lord(10),
        lagna_navamsa_lord=DOMICILES[d9],lagna_dwadashamsa_sign=d12,
        lagna_vargottama=sign==d9,birth_day_night="night" if night else "day",
        birth_paksha=paksha,lagna_hora_lord=hora)


def ends(sequence, remaining):
    """One rotated sequence only. No implicit repetition after the last lord."""
    if not 0 < remaining <= 1:
        raise ValueError("positive fractional balance required")
    dur = F(sequence.periods[0].years)*remaining
    bounds = [dur]
    for p in sequence.periods[1:]:
        bounds.append(bounds[-1]+p.years)
    return bounds


def evaluate(ctx, moon, crossing, age_days):
    t = np.asarray(age_days,dtype=float)
    if t.ndim!=1 or len(t)==0 or not np.isfinite(t).all() or np.any(np.diff(t)<=0):
        raise ValueError("increasing finite grid required")
    flags = gates(ctx)
    out = dict.fromkeys(roster())
    if t[0] < 0:
        return out,flags
    n,_ = angular_star(moon)
    if (abs((crossing.birth_longitude-moon+180)%360-180)>1e-8
            or angular_star(crossing.birth_longitude)[0]!=n):
        raise ValueError("inconsistent lunar mansion")
    balances = {b.policy:b.remaining_fraction for b in balance_options(crossing)}
    for name,allowed in flags.items():
        if allowed is not True:
            continue
        seq = build_sequence(name.split("/")[0],n)
        lords = np.array([p.planet for p in seq.periods])
        for policy in policies(name):
            portion = balances[policy]
            if portion is None:
                continue
            stop = np.asarray(ends(seq,portion),dtype=float)
            for clock,days in CLOCKS.items():
                i = np.searchsorted(stop*days,t,side="right")
                if i[-1]>=len(lords):
                    continue
                for kind,members in CLASSES.items():
                    key = f"vedic_conditional/{name}/{policy}/{clock}/{kind}"
                    out[key] = np.isin(lords[i],members)
    return out,flags
