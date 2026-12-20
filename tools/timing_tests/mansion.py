"""Time-weighted 28 mansion periods and the separate 36-year Hora tests."""
from datetime import timedelta, timezone
from fractions import Fraction as F
from math import isfinite
import numpy as np

from . import bphs_ashtottari_dasha as a108
from . import bphs_shasthihayani_dasha as s60
from .bphs_nakshatra_dasha import build_sequence
from .albiruni_hour_return import temporal_hour
from .twilight import HORIZONS, CLASSES, CLOCKS, assign

MAPS = {"sharma": s60.SANSKRIT_28_STAR_MAPPING,
        "english_list": s60.ALTERNATE_ENGLISH_27_STAR_MAPPING}
OTHER_CLOCKS = {"savana_360":360., "existing_tropical_3652425":365.2425}
METRICS = ("time_split", "arc_split_time", "arc_split_arc")
GATES = ("ungated_sequence_diagnostic", "rahu_clause", "day_paksha_clause")
HORA = ("lagna_half", "temporal_hour")
UNITS = tuple(sorted(a108.NAKSHATRA_UNITS, key=lambda u:u.start_longitude))
NAMES = tuple(u.name.split(" (")[0] for u in UNITS)
SLOTS = {name:(a108.LORDS[u.lord_index].planet, u.unit_index_within_lord,
               a108.LORDS[u.lord_index].group_size) for name,u in zip(NAMES,UNITS)}


def share(group_size, index, elapsed):
    """Balance in the first ruler's period, including its later mansions."""
    if (type(group_size) is not int or type(index) is not int or not 0 <= index < group_size
            or not 0 <= elapsed < 1):
        raise ValueError("zero-based mansion slot and fraction in [0,1) required")
    return 1 - (index+F(elapsed))/group_size


def time_unit(star, before, after, birth, other=None):
    """Split actual transits of Uttara Ashadha (20) and Shravana (21).

    'other' is Shravana's end when birth is in 20 and Uttara Ashadha's
    start when birth is in 21. Indices count Ashwini as zero.
    """
    lo,hi,t = map(F,(before,after,birth))
    if not 0 <= star < 27 or not lo <= t < hi:
        raise ValueError("unbracketed birth")
    i = star + int(star>=21)
    if star in (20,21):
        if other is None:
            raise ValueError("need adjacent mansion time")
        left,mid,right = (lo,hi,F(other)) if star==20 else (F(other),lo,hi)
        if not left < mid < right:
            raise ValueError("unordered adjacent transits")
        begin = left + 3*(mid-left)/4
        end = mid+(right-mid)/15
        if t < begin:
            i,lo,hi = 20,left,begin
        elif t < end:
            i,lo,hi = 21,begin,end
        else:
            i,lo,hi = 22,end,right
    return NAMES[i], (t-lo)/(hi-lo)


def portions(bj, moon, longitude):
    """Solve nearby actual Moon crossings, unwrapping around the birth Moon."""
    if not isfinite(bj) or not 0 <= moon < 360:
        raise ValueError("finite day and sidereal longitude required")
    def pos(day):
        value = longitude(day)
        if not 0 <= value < 360:
            raise ValueError("invalid lunar longitude")
        return moon + ((value-moon+180)%360-180)
    if abs(pos(bj)-moon) > 1e-8:
        raise ValueError("birth position differs")
    def root(target):
        if target==moon:
            return F(bj)
        lo,hi = (bj-4,bj) if target<moon else (bj,bj+4)
        if not pos(lo) <= target <= pos(hi):
            raise ValueError("lunar boundary outside bracket")
        for _ in range(55):
            mid = (lo+hi)/2
            if mid==lo or mid==hi:
                break
            if pos(mid)<target:
                lo = mid
            else:
                hi = mid
        # A distinct root less than one machine step away still brackets birth.
        return F(lo if target<moon else hi)
    limits = [40*i/3 for i in range(28)]
    star = int(np.searchsorted(limits, moon, side="right"))-1
    lo,hi = root(limits[star]),root(limits[star+1])
    neighbor = root(limits[22]) if star==20 else root(limits[20]) if star==21 else None
    temporal = time_unit(star,lo,hi,bj,neighbor)
    _,unit,f = a108.locate_birth_unit(float(moon))
    name = unit.name.split(" (")[0]
    if star in (20,21):
        l,r = root(unit.start_longitude), root(unit.end_longitude)
    else:
        l,r = lo,hi
    return star, (F(bj)-lo)/(hi-lo), {
        "time_split": temporal,
        "arc_split_time": (name,(F(bj)-l)/(r-l)),
        "arc_split_arc": (name,F(f))}


def group60(mapping, star, elapsed):
    table = MAPS[mapping]
    if star not in NAMES:
        raise ValueError("unknown mansion")
    if star not in table:
        return None
    lord = table[star]
    ordered = [name for name,planet in table.items() if planet==lord]
    return lord,share(len(ordered),ordered.index(star),elapsed)


def rotation(order, years, first, remaining):
    i = order.index(first)
    actors = order[i:]+order[:i]
    durations = [years[x] for x in actors]
    durations[0] = float(durations[0]*remaining)
    return actors,durations


def roster():
    prefixes = [f"sixty/{table}/{m}" for table in MAPS for m in METRICS]
    prefixes += [f"thirty_six/{h}/{kind}" for h in HORIZONS for kind in HORA]
    return ([f"mansion/{prefix}/{clock}/{kind}" for prefix in prefixes
             for clock in CLOCKS for kind in CLASSES] +
            [f"mansion/ashtottari/{gate}/{m}/{clock}/{kind}" for gate in GATES
             for m in METRICS[:2] for clock in OTHER_CLOCKS for kind in CLASSES])


def hora_flags(birth,bj,half,brackets):
    if birth.tzinfo is None or set(brackets)!=set(HORIZONS) or half not in ("Sun","Moon"):
        raise ValueError("aware birth, valid rising half and three horizon keys required")
    flags = {}
    for h,br in brackets.items():
        if br is None:
            flags.update({f"{h}/{k}":None for k in HORA})
            continue
        rise,setting,following = br
        sunrise = (birth.astimezone(timezone.utc)+timedelta(days=float(rise)-bj)).astimezone(birth.tzinfo)
        _,ruler = temporal_hour(F(bj),rise,setting,following,sunrise.weekday())
        wanted = "Sun" if bj<setting else "Moon"
        flags[h+"/lagna_half"] = half==wanted
        flags[h+"/temporal_hour"] = ruler==wanted
    return flags

def evaluate(chart, ages, sid, moon_at, brackets, gates, half):
    t = np.asarray(ages,dtype=float)
    if (t.ndim != 1 or not len(t) or not np.isfinite(t).all() or np.any(np.diff(t)<=0)
            or set(gates)!=set(GATES) or any(not 0 <= v < 360 for v in sid.values())):
        raise ValueError("ordered samples and complete gate inputs required")
    out = dict.fromkeys(roster())
    if t[0] < 0:
        return out, {"coverage":"prebirth"}
    bj = chart["bj"]
    star,spent,measures = portions(bj,sid["Moon"],moon_at)
    permitted = int(sid["ASC"]//30)==int(sid["Sun"]//30)
    flags = hora_flags(chart["bdt"],bj,half,brackets)
    receipt = dict(sun_rising=permitted,hora=flags,ashtottari=gates,
                   portions={m:[name,float(x)] for m,(name,x) in measures.items()})
    for m,(name,elapsed) in measures.items():
        if permitted:
            for mapping in MAPS:
                group = group60(mapping,name,elapsed)
                if group is not None:
                    planets,years = rotation(s60.LORD_ORDER,s60.LORD_YEARS,*group)
                    assign(out,f"mansion/sixty/{mapping}/{m}",planets,years,t)
        if m=="arc_split_arc":
            continue  # Already present in the earlier comparison.
        lord,slot,n = SLOTS[name]
        order = tuple(x.planet for x in a108.LORDS)
        spans = {x.planet:x.years for x in a108.LORDS}
        planets,years = rotation(order,spans,lord,share(n,slot,elapsed))
        for key,ok in gates.items():
            if ok is True:
                assign(out,f"mansion/ashtottari/{key}/{m}",planets,years,t,clocks=OTHER_CLOCKS)
    seq = build_sequence("Shattrimshat-sama",star)
    planets,years = rotation(tuple(p.planet for p in seq.periods),
                             {p.planet:p.years for p in seq.periods},seq.starting_lord,1-spent)
    for key,ok in flags.items():
        if ok is True:
            assign(out,f"mansion/thirty_six/{key}",planets,years,t)
    return out,receipt
