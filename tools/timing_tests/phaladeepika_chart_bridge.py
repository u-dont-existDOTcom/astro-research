"""Declared chart-to-condition bridge for the Chapter 20 diagnostic layers.

Uses the existing sidereal Snapshot and classical rulership/friendship
calculators. The caller supplies strength, combustion, and motion facts.
Sampled cells are explicitly approximations, not exact transit crossings.
"""
from __future__ import annotations
from datetime import datetime, timezone
from fractions import Fraction
from typing import Mapping

from bphs_planetary_friendship import (
    PLANETS, SIGN_LORDS, EXALTATION, natural_relation, compound_relation,
)
from bphs_sudarshana_entry import Snapshot, _sign
from phaladeepika_nakshatra_nisarga import VIM_ORDER
from phaladeepika_house_lords import NatalLord, Qualities
from phaladeepika_transit_gates import TransitInputs, TransitSegment

FRIENDSHIP = ("natural", "compound_natal", "compound_transit")
DIRECTIONS = ("lord_to_sign_owner", "sign_owner_to_lord")
FRAME_KEYS = ("provider","build_label","ayanamsa","node_mode")


def _utc(value: datetime) -> datetime:
    if not isinstance(value,datetime) or value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("timezone-aware instant required")
    return value.astimezone(timezone.utc)


def frame_match(natal: Snapshot, transit: Snapshot) -> None:
    if not isinstance(natal,Snapshot) or not isinstance(transit,Snapshot):
        raise ValueError("explicit astronomical snapshots required")
    for key in FRAME_KEYS:
        v=natal.provenance.get(key)
        if not v or v!=transit.provenance.get(key):
            raise ValueError("natal and transit frame/provenance differ or are incomplete")
    _utc(natal.instant);_utc(transit.instant)
    natal.signs();transit.signs()
    if natal.lagna_longitude is None:
        raise ValueError("natal Lagna longitude required")


def sign_qualities(lord: str, target_sign: int, *,
                   natal_signs: Mapping[str,int], transit_signs: Mapping[str,int],
                   friendship: str, direction: str,
                   retrograde: bool|None=None, combust: bool|None=None) -> Qualities:
    if lord not in VIM_ORDER or type(target_sign) is not int or not 0<=target_sign<12:
        raise ValueError("invalid lord or sign")
    if friendship not in FRIENDSHIP or direction not in DIRECTIONS:
        raise ValueError("explicit friendship type and direction required")
    # The classical seven-lord table does not assign node dignities.
    if lord not in PLANETS:
        return Qualities(retrograde=retrograde,combust=combust)
    owner=SIGN_LORDS[target_sign]
    a,b=(lord,owner) if direction==DIRECTIONS[0] else (owner,lord)
    if friendship=="natural":
        r=natural_relation(a,b)
    else:
        positions=natal_signs if friendship=="compound_natal" else transit_signs
        if a not in positions or b not in positions:
            raise ValueError("missing compound-friendship sign")
        r=compound_relation(a,b,positions[a],positions[b])
    return Qualities(own=owner==lord,exalted=target_sign==EXALTATION[lord],
                     friendly=r in ("friend","great_friend"),
                     enemy=r in ("enemy","great_enemy"),
                     debilitated=target_sign==(EXALTATION[lord]+6)%12,
                     retrograde=retrograde,combust=combust)


def _condition_map(values, *, strength=False):
    if set(values)-set(VIM_ORDER):raise ValueError("unknown planetary key")
    for v in values.values():
        if strength:
            if v not in ("full","weak","intermediate","unknown"):raise ValueError("invalid strength")
        elif v is not None and type(v) is not bool:raise ValueError("invalid boolean fact")


def natal_facts(natal: Snapshot, *, strengths, retrogrades, combustions,
                friendship: str, direction: str):
    """Only natal-based relations can enter this natal-fact constructor."""
    frame_match(natal,natal)
    if friendship not in ("natural","compound_natal"):
        raise ValueError("natal facts must use an explicitly natal relation")
    _condition_map(strengths,strength=True)
    _condition_map(retrogrades);_condition_map(combustions)
    signs=natal.signs()
    result={}
    for lord in VIM_ORDER:
        q=sign_qualities(lord,signs[lord],natal_signs=signs,transit_signs=signs,
                         friendship=friendship,direction=direction,
                         retrograde=retrogrades.get(lord),combust=combustions.get(lord))
        result[lord]=NatalLord(signs[lord],strengths.get(lord,"unknown"),q)
    return _sign(natal.lagna_longitude),result


def transit_inputs(natal: Snapshot, transit: Snapshot, *, parent: str, child: str,
                   natal_strengths, natal_retrogrades, natal_combustions,
                   transit_retrogrades, transit_combustions,
                   natal_friendship: str, transit_friendship: str, direction: str,
                   child_favourable: bool|None, child_adverse: bool|None) -> TransitInputs:
    frame_match(natal,transit)
    if parent not in VIM_ORDER or child not in VIM_ORDER:
        raise ValueError("unknown period lords")
    lagna,facts=natal_facts(natal,strengths=natal_strengths,retrogrades=natal_retrogrades,
                           combustions=natal_combustions,friendship=natal_friendship,direction=direction)
    _condition_map(transit_retrogrades);_condition_map(transit_combustions)
    ns,ts=natal.signs(),transit.signs()
    def q(lord,body,*,motion=False):
        return sign_qualities(lord,ts[body],natal_signs=ns,transit_signs=ts,
                              friendship=transit_friendship,direction=direction,
                              retrograde=transit_retrogrades.get(body) if motion else None,
                              combust=transit_combustions.get(body) if motion else None)
    return TransitInputs(lagna,parent,child,facts[parent],ts[parent],
                         q(parent,parent,motion=True),q(child,child,motion=True),
                         ts["Moon"],q(parent,"Moon"),q(child,"Sun"),q(child,"Jupiter"),
                         child_favourable,child_adverse)


def elapsed_days(instant: datetime, origin: datetime) -> Fraction:
    d=_utc(instant)-_utc(origin)
    return Fraction(d.days*86400000000+d.seconds*1000000+d.microseconds,86400000000)


def sampled_cells(edges, *, origin: datetime, provider, make_inputs, convention: str):
    """Explicit left-held samples on a shared day axis; no exact crossings.

    A provider must return a snapshot for the requested left edge. The
    caller supplies the same period-lord binding to make_inputs for all
    cells in this call. No interpolation or automatic extension.
    """
    if convention!="left_held_sampled_cells":raise ValueError("explicit sampling convention required")
    ee=tuple(_utc(t) for t in edges)
    if len(ee)<2 or any(a>=b for a,b in zip(ee,ee[1:])):
        raise ValueError("strictly increasing sample edges required")
    out=[]
    for a,b in zip(ee,ee[1:]):
        snap=provider(a)
        if not isinstance(snap,Snapshot) or _utc(snap.instant)!=a:
            raise ValueError("provider returned wrong sample instant")
        inp=make_inputs(snap)
        if not isinstance(inp,TransitInputs):raise ValueError("invalid condition input")
        out.append(TransitSegment(elapsed_days(a,origin),elapsed_days(b,origin),inp))
    return tuple(out)
