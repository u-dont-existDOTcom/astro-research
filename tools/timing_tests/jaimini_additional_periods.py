"""Bounded Jaimini/Navamsa and BPHS sign-period sequence variants.

Arithmetic and source-comparison diagnostics only. No natal record,
individual event assertion, lifespan estimate or selection by event fit.
The caller supplies unresolved strength and duration conventions.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations, product
from typing import Mapping

from bphs_kalachakra_source import _fraction
from jaimini_sign_periods import (
    Period, Schedule, STHIRA_YEARS, _chart, _sign, direction,
    sign_sequence, rasi_aspects, strongest_signs,
)

DRIG_DIRECTIONS = ("bphs187_ordinal", "rao_textbook_odd_footed",
                   "rao2005_reversed_dual")
DRIG_GROUPS = ("literal_9_10_11", "rath_dual_repair")
NAVAMSA_DIRECTIONS = ("forward_sensitivity", "lagna_ordinal_sensitivity",
                      "seed_ordinal_sensitivity")


@dataclass(frozen=True)
class Order:
    family: str
    reading: str
    seed: int
    signs: tuple[int, ...]
    groups: tuple[int, ...]

    def __post_init__(self):
        _sign(self.seed)
        if self.family not in ("navamsa","drig","kendradi"):
            raise ValueError("unknown order family")
        if len(self.signs) != 12 or len(self.groups) != 12:
            raise ValueError("twelve occurrences required")
        for s in self.signs: _sign(s)
        if self.signs[0] != self.seed:
            raise ValueError("first occurrence must match seed")
        if self.family != "drig" and len(set(self.signs)) != 12:
            raise ValueError("non-Drig order must visit all signs")

    @property
    def omitted(self):
        return tuple(s for s in range(12) if s not in self.signs)

    @property
    def repeated(self):
        return tuple(s for s in range(12) if self.signs.count(s) > 1)


def navamsa_seed(lagna: int) -> int:
    """JUS 2.3.1–2, Rao 1949 note: even sign uses Abhimukha.

    Use inclusive 8th/6th/7th, i.e. offsets 7/5/6
    for movable/fixed/dual. This is a Rasi seed, not a D9 chart sign.
    """
    _sign(lagna)
    return lagna if lagna % 2 == 0 else (lagna + (7, 5, 6)[lagna % 3]) % 12


def navamsa_order(lagna: int, *, progression: str) -> Order:
    """The cited sutras establish seed and nine-year periods, not a
    unique whole sequence. Retain explicit straight-order sensitivities.
    """
    seed = navamsa_seed(lagna)
    if progression not in NAVAMSA_DIRECTIONS:
        raise ValueError("explicit progression required")
    d = (1 if progression == "forward_sensitivity" else
         direction(lagna if progression == "lagna_ordinal_sensitivity" else seed,
                   "ordinal_odd"))
    return Order("navamsa", progression, seed,
                 sign_sequence(seed, direction_=d), (0,)*12)


def navamsa_nine_parts(parent: Period):
    """Rao's note speaks of nine amsas. No invented nine-sign sequence.

    Return indexed interval slices, not child Rasis or outcomes.
    """
    if not isinstance(parent, Period) or parent.years != 9 or parent.end-parent.start != 9:
        raise ValueError("nine-year parent required")
    return tuple((parent.path+(i,), parent.start+i, parent.start+i+1)
                 for i in range(9))


def _drig_direction(seed, reading):
    _sign(seed)
    if reading not in DRIG_DIRECTIONS:
        raise ValueError("explicit Drig direction required")
    if reading == "rao_textbook_odd_footed":
        return direction(seed, "odd_footed")
    if seed % 3 == 0: return -1
    if seed % 3 == 1: return 1
    d = direction(seed, "ordinal_odd")
    # The 2005 discussion's worked/prose dual rule contradicts its
    # literal verse gloss. Preserve it as a local witness alternative.
    return -d if reading == "rao2005_reversed_dual" else d


def drig_group(seed, *, direction_reading):
    d = _drig_direction(seed, direction_reading)
    seq = sign_sequence(seed, direction_=d)
    return tuple(s for s in seq if s == seed or rasi_aspects(seed, s))


def drig_order(lagna: int, *, direction_reading: str, group_reading: str) -> Order:
    """BPHS 46.185–187 and the 2005 Rath/Rao discussion.

    Literal 9/10/11 groups may repeat two signs for dual Lagna.
    The published correction changes the anchors to 9/8/7 only for
    dual Lagna. Do not silently deduplicate the literal occurrence list.
    """
    _sign(lagna)
    if group_reading not in DRIG_GROUPS:
        raise ValueError("explicit group reading required")
    offsets = (8,7,6) if group_reading == "rath_dual_repair" and lagna % 3 == 2 else (8,9,10)
    seeds = tuple((lagna+i)%12 for i in offsets)
    order = tuple(s for seed in seeds for s in drig_group(seed, direction_reading=direction_reading))
    return Order("drig", direction_reading+"/"+group_reading, seeds[0],
                 order, tuple(i for i in range(3) for _ in range(4)))


def kendradi_groups(seed:int, *, traversal:int):
    """Angular, succedent, cadent groups with explicit direction."""
    _sign(seed)
    if type(traversal) is not int or traversal not in (-1,1):
        raise ValueError("invalid traversal")
    return tuple(tuple((seed+traversal*(g+3*i))%12 for i in range(4))
                 for g in range(3))


def kendradi_directions(lagna,seed,positions,*,exception_policy):
    """Rao ch19: ordinal Lagna direction, Saturn/Ketu at selected seed."""
    _sign(lagna);_sign(seed);p=_chart(positions)
    if exception_policy not in ("normal_only","rao_exceptions"):
        raise ValueError("explicit exception policy required")
    d=direction(lagna,"ordinal_odd")
    out=[]
    if exception_policy=="rao_exceptions":
        if p["Saturn"]==seed:out.append(("saturn",1))
        if p["Ketu"]==seed:out.append(("ketu",-d))
    return tuple(out) if out else (("normal",d),)


def kendradi_orders(lagna,positions,*,seed,reference,atmakaraka=None,
                     ordering,exception_policy,strength_ranks=None):
    """BPHS strength ordering vs modern Rao consecutive house groups.

    The seed is supplied (full strength selection not resolved).
    For AK reference, the supplied planet's occupied sign is the
    seed; its parity is the explicit reference. The AK extension of
    modern exception policy is not admitted. Strength ranks are
    caller-supplied integers, higher stronger; all ties retained.
    """
    _sign(lagna);_sign(seed);p=_chart(positions)
    if reference=="lagna":
        if seed not in (lagna,(lagna+6)%12):raise ValueError("seed must be Lagna or seventh")
        base=lagna
    elif reference=="atmakaraka":
        if atmakaraka not in p or p[atmakaraka]!=seed:
            raise ValueError("explicit Atmakaraka sign required")
        if exception_policy!="normal_only":
            raise ValueError("AK exception rule not established")
        base=seed
    else:raise ValueError("unknown reference")
    if ordering not in ("house_order","strength_order_seed_first"):
        raise ValueError("explicit ordering required")
    if ordering=="strength_order_seed_first":
        if strength_ranks is None or set(strength_ranks)!=set(range(12)) or any(type(k) is not int or type(v) is not int for k,v in strength_ranks.items()):
            raise ValueError("twelve explicit integer strength ranks required")
    for exc,d in kendradi_directions(base,seed,p,exception_policy=exception_policy):
        groups=kendradi_groups(seed,traversal=d)
        if ordering=="house_order":
            choices=tuple((g,) for g in groups)
        else:
            choices=[]
            for j,g in enumerate(groups):
                prefix=(seed,) if j==0 else ()
                rest=tuple(s for s in g if s not in prefix)
                ranks=sorted({strength_ranks[s] for s in rest},reverse=True)
                ties=tuple(tuple(s for s in rest if strength_ranks[s]==r) for r in ranks)
                choices.append(tuple(prefix+tuple(s for part in combo for s in part)
                               for combo in product(*(permutations(t) for t in ties))))
        for combination in product(*choices):
            signs=tuple(s for group in combination for s in group)
            yield Order("kendradi",reference+"/"+ordering+"/"+exc,seed,signs,
                        tuple(i for i in range(3) for _ in range(4)))


def kendradi_seeds(lagna,positions,*,modality_order,strength_policy):
    """Use the existing bounded strength comparator; all ties retained."""
    _sign(lagna)
    return strongest_signs((lagna,(lagna+6)%12),positions,
                           modality_order=modality_order,policy=strength_policy)


@dataclass(frozen=True)
class TimedOrder:
    order: Order
    duration_reading: str
    periods: tuple[Period, ...]


def timed_order(order:Order, *, duration_reading:str, chara:Schedule|None=None):
    """Exact finite occurrences, including repeated signs.

    Drig: classical Sthira-like weights or modern Chara-like weights.
    Kendradi: supplied Chara realization. Navamsa: nine years fixed.
    """
    allowed={"navamsa":{"nine_years"},"drig":{"sthira_like","chara_like"},
             "kendradi":{"chara_like"}}
    if duration_reading not in allowed.get(order.family,set()):
        raise ValueError("duration reading incompatible with family")
    if duration_reading=="nine_years":
        w={s:Fraction(9) for s in range(12)};lords={}
    elif duration_reading=="sthira_like":
        w={s:Fraction(STHIRA_YEARS[s%3]) for s in range(12)};lords={}
    else:
        if not isinstance(chara,Schedule) or len(chara.durations)!=12 or {d.sign for d in chara.durations}!=set(range(12)):
            raise ValueError("complete explicit Chara realization required")
        w={d.sign:Fraction(d.years) for d in chara.durations}
        lords={d.sign:d.lord for d in chara.durations}
    cursor=Fraction(0);periods=[]
    for i,s in enumerate(order.signs):
        width=w[s]
        if width<0:raise ValueError("negative duration")
        periods.append(Period((i,),s,cursor,cursor+width,width,lords.get(s)))
        cursor+=width
    return TimedOrder(order,duration_reading,tuple(periods))


@dataclass(frozen=True)
class LagnadiSeed:
    """BPHS 46.188–190 English mansion-progress reading."""
    longitude: Fraction
    sign: int
    elapsed_fraction: Fraction
    progress_basis: str

    def __post_init__(self):
        _sign(self.sign)
        if type(self.longitude) is not Fraction or type(self.elapsed_fraction) is not Fraction:
            raise ValueError("exact rational coordinates required")
        if not 0<=self.longitude<360 or self.sign!=int(self.longitude//30) or self.elapsed_fraction!=(self.longitude%30)/30:
            raise ValueError("inconsistent Lagnadi coordinates")
        if self.progress_basis not in ("measured_mansion_time","angular_proxy"):
            raise ValueError("explicit progress basis required")


def lagnadi_seed(lagna_longitude, mansion_elapsed, *, progress_basis):
    """Scale elapsed mansion fraction to a complete zodiac.

    Measured mansion time fraction is the English Bhayat/Bhabhog
    reading. Angular fraction is a separate proxy. Caller supplies
    the already normalized fraction and frame; never infer time from angle.
    """
    x=_fraction(lagna_longitude,"Lagna longitude")
    f=_fraction(mansion_elapsed,"mansion fraction")
    if not 0<=x<360 or not 0<=f<1:
        raise ValueError("invalid half-open coordinates")
    if progress_basis not in ("measured_mansion_time","angular_proxy"):
        raise ValueError("explicit progress basis required")
    y=(x+360*f)%360
    return LagnadiSeed(y,int(y//30),(y%30)/30,progress_basis)


def lagnadi_periods(seed:LagnadiSeed, weights:Mapping[int,int|Fraction]):
    """Use explicitly supplied sign years; no unique year table claimed.

    First full period starts before zero by its elapsed degree fraction.
    Keep the complete parent interval for later subperiod construction.
    """
    if not isinstance(seed,LagnadiSeed) or not 0<=seed.elapsed_fraction<1:
        raise ValueError("valid Lagnadi seed required")
    if set(weights)!=set(range(12)) or any(type(s) is not int for s in weights):
        raise ValueError("twelve supplied sign weights required")
    w={s:_fraction(v,"sign weight") for s,v in weights.items()}
    if any(v<=0 for v in w.values()):
        raise ValueError("positive sign weights required")
    order=sign_sequence(seed.sign,direction_=direction(seed.sign,"ordinal_odd"))
    cursor=-w[seed.sign]*seed.elapsed_fraction
    out=[]
    for i,s in enumerate(order):
        v=w[s];out.append(Period((i,),s,cursor,cursor+v,v));cursor+=v
    return tuple(out)


def lagnadi_seeds_from_crossings(lagna_longitude, crossings):
    """Reuse the measured angular boundary bridge, with a separate proxy.

    The supplied lunar longitude and all crossing epochs must share the
    caller's declared sidereal frame. The measured fraction is exact
    relative to those supplied (numerically approximated) boundaries.
    """
    from bphs_kalachakra_time_balance import MoonCrossings, _crossing_values
    from phaladeepika_nakshatra_nisarga import angular_star
    if not isinstance(crossings,MoonCrossings):
        raise ValueError("explicit lunar crossing record required")
    birth,start,end,_,_=_crossing_values(crossings)
    _,angular=angular_star(crossings.birth_longitude)
    return (
        lagnadi_seed(lagna_longitude,(birth-start)/(end-start),
                     progress_basis="measured_mansion_time"),
        lagnadi_seed(lagna_longitude,angular,progress_basis="angular_proxy"),
    )
