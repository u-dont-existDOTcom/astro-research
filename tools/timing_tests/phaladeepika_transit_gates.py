"""Phaladeepika 20: source-separated ordinal, relative and transit gates.

Generic historical rule diagnostics. No individualized risk, specific
event or net score. Caller freezes astronomical frame, chart facts,
interval boundaries, dignities and ambiguity arms before use.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import Callable

from bphs_planetary_friendship import SIGN_LORDS
from bphs_kalachakra_source import _fraction
from phaladeepika_nakshatra_nisarga import VIM_ORDER, SEED_OFFSETS
from phaladeepika_placement import relative_house
from phaladeepika_house_lords import (
    Tri, Qualities, NatalLord, DUSTHANA, owned_houses, house_owners,
    tri_and, tri_or, tri_not, state, strength_is,
)

# Phaladeepika 1.10–16, a deliberately selective neutral topic map.
# Not the BPHS Ch.11 map: father is in 9, mother in 4; no inferred
# childbirth, loss of a relative, or individual health-risk statement.
HOUSE_TOPICS = {
    1: ("body/general","wellbeing"),
    2: ("wealth","learning/knowledge","family/relatives","speech"),
    3: ("family/siblings","courage"),
    4: ("property/land","family/parent","family/relatives","vehicles","wellbeing","water"),
    5: ("family/children","learning/knowledge","status/office","spiritual/practice"),
    6: ("wealth/debt","safety/theft","conflict/enemies","family/relatives","status/reputation"),
    7: ("relationship/spouse","travel/general"),
    8: ("wellbeing/distress","status/reputation","obstacles"),
    9: ("family/parent","family/relatives","learning/instruction","spiritual/practice","fortune"),
    10: ("business","career","status/office","status/reputation","success/general"),
    11: ("wealth","success/general","status/reputation","family/siblings"),
    12: ("wellbeing/distress","wealth","loss/general"),
}
HOUSE_SOURCE = {1:"1.10",2:"1.10",3:"1.11",4:"1.11–12",5:"1.12",6:"1.13",
                7:"1.13",8:"1.14",9:"1.14",10:"1.15",11:"1.15",12:"1.16"}


@dataclass(frozen=True)
class Flag:
    identifier: str
    status: str
    direction: str
    house: int | None = None
    topics: tuple[str,...] = ()


def flag(identifier: str, predicate: Tri, direction: str, house: int | None=None,
         topics: tuple[str,...]=()) -> Flag:
    if direction not in ("favourable","adverse"):raise ValueError("invalid direction")
    return Flag(identifier,state(predicate),direction,house,
                HOUSE_TOPICS[house] if house is not None else topics)


def _lord(p):
    if p not in VIM_ORDER:raise ValueError("unknown planetary lord")
    return p


def _house(anchor,sign):
    return None if anchor is None or sign is None else relative_house(anchor,sign)


def _in_house(h,values):
    return None if h is None else h in values


def relative_topic(parent_sign: int | None, child_sign: int | None) -> tuple[Flag,Flag]:
    """20.29 selects the relative house and its topics, not Lagna topics."""
    h=_house(parent_sign,child_sign)
    adverse=_in_house(h,DUSTHANA)
    return (flag("20.29.good",tri_not(adverse),"favourable",h),
            flag("20.29.bad",adverse,"adverse",h))


def adverse_pair_23(parent: str, child: str, *, natal_star: int, moon_sign: int,
                     parent_malefic: Tri) -> Flag:
    """Always count from the actual Janma star, not a shifted seed."""
    _lord(parent);_lord(child);relative_house(0,moon_sign)
    if type(natal_star) is not int or not 0<=natal_star<27:raise ValueError("invalid natal star")
    targets={VIM_ORDER[(natal_star+k)%9] for k in (2,4,6)}
    targets|={SIGN_LORDS[moon_sign],SIGN_LORDS[(moon_sign+7)%12]}
    return flag("20.23",tri_and(parent_malefic,child in targets),"adverse",
                topics=("safety/theft","conflict/enemies","wellbeing/distress"))


def ordinal_flags_24(period, *, lagna: int, end_of_sign: Tri) -> tuple[Flag,...]:
    """Absolute first-series order, not modulo nine; last-portion fact explicit."""
    _lord(period.lord)
    if period.system not in SEED_OFFSETS or len(period.path)!=1 or type(period.path[0]) is not int or period.path[0]<0:
        raise ValueError("expected ordered major period")
    n=period.path[0]+1
    expected={"Saturn":4,"Jupiter":6,"Mars":5,"Rahu":5}
    return (flag("20.24.ordinal",expected.get(period.lord)==n,"adverse"),
            flag("20.24.sign_end",end_of_sign,"adverse"),
            flag("20.24.ownership",bool(set(owned_houses(lagna,period.lord))&DUSTHANA),"adverse"))


def adverse_pair_28(*, child_enemy_of_parent: Tri, child_enemy_of_lagna_lord: Tri,
                     child_enemy_sign: Tri, child_house: int | None,
                     reading: str) -> Flag:
    """Kapoor includes sixth occupancy; literal enemy-sign reading does not."""
    if child_house is not None and (type(child_house) is not int or not 1<=child_house<=12):
        raise ValueError("invalid house")
    if reading not in ("literal_enemy_sign","kapoor_includes_sixth"):
        raise ValueError("explicit reading required")
    extra=False if reading=="literal_enemy_sign" else _in_house(child_house,{6})
    return flag("20.28",tri_or(child_enemy_of_parent,child_enemy_of_lagna_lord,
                               child_enemy_sign,extra),"adverse",
                topics=("conflict/enemies","status/office","family/relatives"))


def natal_special_25_27(lord: str, lagna: int, natal: NatalLord, *,
                        upward_sign: Tri, associated_malefic: Tri) -> tuple[Flag,...]:
    """25/26 special favourable clauses and 27 adverse dignity clause."""
    _lord(lord)
    h=_house(lagna,natal.sign);q=natal.qualities
    return (
        flag("20.25",tri_and(lord=="Mars",tri_or(upward_sign,q.exalted),
                              _in_house(h,{10,11})),"favourable",
             topics=("status/office","conflict/enemies","vehicles")),
        flag("20.26",tri_and(lord=="Venus",tri_or(q.own,q.exalted),
                              _in_house(h,{10,11,12}),tri_not(q.combust),
                              tri_not(associated_malefic)),"favourable",
             topics=("wealth","learning/knowledge","status/reputation")),
        flag("20.27",tri_or(q.debilitated,q.enemy,_in_house(h,{6,12})),"adverse"),
    )


def rising_class(sign: int) -> str:
    relative_house(0,sign)
    if sign in (0,1,3,8,9):return "back"
    if sign in (2,11):return "both"
    return "head"


def phase_window_33(start, end, natal_sign: int, *, convention: str):
    """20.33, second clause; equal thirds is a declared modeling choice."""
    if convention!="equal_thirds_sensitivity":raise ValueError("explicit phase convention required")
    a,b=_fraction(start,"start"),_fraction(end,"end")
    if b<=a:raise ValueError("invalid full period")
    i={"head":0,"both":1,"back":2}[rising_class(natal_sign)]
    width=(b-a)/3
    return a+i*width,a+(i+1)*width


@dataclass(frozen=True)
class TransitInputs:
    """Facts for one constant transit-state interval.

    The three relative quality sets are evaluated *for the named lord*,
    not the natural dignity of the transiting Moon, Sun or Jupiter.
    """
    lagna: int
    parent: str
    child: str
    parent_natal: NatalLord
    parent_transit_sign: int | None
    parent_transit_quality: Qualities
    child_transit_quality: Qualities
    moon_sign: int | None
    moon_relative_parent: Qualities
    sun_relative_child: Qualities
    jupiter_relative_child: Qualities
    child_favourable: Tri
    child_adverse: Tri

    def __post_init__(self):
        relative_house(0,self.lagna);_lord(self.parent);_lord(self.child)
        if not isinstance(self.parent_natal,NatalLord):raise ValueError("invalid natal facts")
        for s in (self.parent_transit_sign,self.moon_sign):
            if s is not None:relative_house(0,s)
        for q in (self.parent_transit_quality,self.child_transit_quality,
                  self.moon_relative_parent,self.sun_relative_child,self.jupiter_relative_child):
            if not isinstance(q,Qualities):raise ValueError("invalid qualities")
        state(self.child_favourable);state(self.child_adverse)


def moon_gate(f: TransitInputs, *, moon_reference: str, trine_reading: str) -> Tri:
    if moon_reference not in ("natal_parent","transiting_parent"):
        raise ValueError("explicit lunar reference required")
    if trine_reading not in ("five_nine","one_five_nine"):
        raise ValueError("explicit trine convention required")
    anchor=f.parent_natal.sign if moon_reference=="natal_parent" else f.parent_transit_sign
    mh=_house(anchor,f.moon_sign)
    allowed={3,5,6,7,9,10,11}
    if trine_reading=="one_five_nine":allowed.add(1)
    return tri_or(f.moon_relative_parent.exalted,f.moon_relative_parent.friendly,
                  _in_house(mh,allowed))


def sripati_flags_59_62(f: TransitInputs, *, moon_reference: str,
                          trine_reading: str, lagna_varga_match: Tri,
                          friend_or_benefic_at_lagna: Tri,
                          parent_transit_good_from_moon: Tri) -> tuple[Flag,...]:
    """20.59–62, the explicitly attributed Sripati transit block.

    59's additional varga/friend predicates and 60's good-position
    table are caller facts, not guessed from the 36/61 table. 61 repeats
    the earlier lunar predicate; 62 projects its result to the natal
    house occupied by the transiting Moon. Do not count 36 and 61 as
    independent confirmations of the same condition.
    """
    h=_house(f.lagna,f.parent_transit_sign)
    good59=tri_or(_in_house(h,{1,3,6,10,11}),
                  lagna_varga_match,friend_or_benefic_at_lagna)
    good61=moon_gate(f,moon_reference=moon_reference,trine_reading=trine_reading)
    moon_house=_house(f.lagna,f.moon_sign)
    have_house=True if moon_house is not None else None
    return (flag("20.59",good59,"favourable"),
            flag("20.60.good",parent_transit_good_from_moon,"favourable"),
            flag("20.60.bad",tri_not(parent_transit_good_from_moon),"adverse"),
            flag("20.61",good61,"favourable"),
            flag("20.62.good",tri_and(good61,have_house),"favourable",moon_house),
            flag("20.62.bad",tri_and(tri_not(good61),have_house),"adverse",moon_house))


def transit_flags(f: TransitInputs, *, bad35_reading: str,
                  moon_reference: str, trine_reading: str) -> tuple[Flag,...]:
    """20.34–38: retain each independently satisfied condition."""
    if bad35_reading not in ("natal_any_bad","weak_natal_and_bad_transit"):
        raise ValueError("explicit 20.35 reading required")
    if moon_reference not in ("natal_parent","transiting_parent"):
        raise ValueError("explicit lunar reference required")
    if trine_reading not in ("five_nine","one_five_nine"):
        raise ValueError("explicit trine convention required")
    h=_house(f.lagna,f.parent_transit_sign)
    nt=f.parent_natal; nq=nt.qualities; tq=f.parent_transit_quality
    weak=strength_is(nt.strength,"weak")
    bad_n=tri_or(nq.combust,nq.debilitated,nq.enemy)
    bad_t=tri_or(tq.combust,tq.debilitated,tq.enemy)
    p35=(tri_or(weak,bad_n) if bad35_reading=="natal_any_bad"
         else tri_and(weak,bad_t))
    # Without a known destination house 34/35 are not a known topic.
    known_h=True if h is not None else None
    p34=tri_and(strength_is(nt.strength,"full"),tri_or(tq.own,tq.exalted,tq.friendly),known_h)
    p35=tri_and(p35,known_h)
    moon_good=moon_gate(f,moon_reference=moon_reference,trine_reading=trine_reading)
    a=f.child_transit_quality
    pos37=tri_or(a.own,a.exalted,a.retrograde)
    neg37=tri_or(a.debilitated,a.enemy,a.combust)
    # 38: English translation reading. Solar/Jupiter positions are in
    # the child lord's exaltation sign, not their own exaltation signs.
    pos38=tri_and(f.child_favourable,tri_or(f.sun_relative_child.exalted,f.jupiter_relative_child.exalted))
    neg38=tri_and(f.child_adverse,tri_or(f.sun_relative_child.debilitated,f.sun_relative_child.enemy))
    return (flag("20.34",p34,"favourable",h),flag("20.35",p35,"adverse",h),
            flag("20.36.good",moon_good,"favourable"),
            flag("20.36.other",tri_not(moon_good),"adverse"),
            flag("20.37.good",pos37,"favourable"),flag("20.37.bad",neg37,"adverse"),
            flag("20.38.good",pos38,"favourable"),flag("20.38.bad",neg38,"adverse"))


@dataclass(frozen=True)
class TransitSegment:
    start: Fraction
    end: Fraction
    inputs: TransitInputs


@dataclass(frozen=True)
class GatedSegment:
    start: Fraction
    end: Fraction
    flags: tuple[Flag,...]
    coverage: str


def gate_interval(start,end,segments,*,parent:str,child:str,evaluate:Callable):
    """Intersect actual supplied transit-state intervals with one MD/AD.

    All coordinates must use the same already-projected time axis.
    No invented exact crossing times from daily samples; gaps explicitly
    remain unavailable. States may be supplied from exact boundary or
    declared sampled-cell astronomy. No favorable/adverse net score.
    """
    a,b=_fraction(start,"start"),_fraction(end,"end")
    _lord(parent);_lord(child)
    if b<=a:raise ValueError("invalid active interval")
    cursor=a;last=None;result=[]
    for s in segments:
        x,y=_fraction(s.start,"segment.start"),_fraction(s.end,"segment.end")
        if y<=x or last is not None and x<last:raise ValueError("invalid or overlapping transit intervals")
        last=y
        if s.inputs.parent!=parent or s.inputs.child!=child:
            raise ValueError("segment bound to wrong period lords")
        lo,hi=max(a,x),min(b,y)
        if hi<=lo:continue
        if lo>cursor:result.append(GatedSegment(cursor,lo,(),"unavailable"))
        result.append(GatedSegment(lo,hi,tuple(evaluate(s.inputs)),"supplied"))
        cursor=hi
    if cursor<b:result.append(GatedSegment(cursor,b,(),"unavailable"))
    return tuple(result)
