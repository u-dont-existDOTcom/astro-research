"""Phaladeepika Chapter 26: Moon-relative sign transits and Latta coordinates.

Historical-rule research on generic inputs. No personal event evidence or
individual medical/life-risk assessment. Table entries are selective
thematic metadata. No assumption of predictive validity.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import Mapping

from bphs_planetary_friendship import PLANETS
from phaladeepika_nakshatra_nisarga import VIM_ORDER
from phaladeepika_house_lords import Tri,Qualities,tri_and,tri_or,tri_not,state
from phaladeepika_outcome_topics import decode,Topic
from phaladeepika_yoga import _lon,_sign,sign_of

NODES=("Rahu","Ketu")
FAVOURABLE = {
    "Sun": frozenset((3,6,10,11)),
    "Moon": frozenset((1,3,6,7,10,11)),
    "Mars": frozenset((3,6,11)),
    "Mercury": frozenset((2,4,6,8,10,11)),
    "Jupiter": frozenset((2,5,7,9,11)),
    "Venus": frozenset((1,2,3,4,5,8,9,11,12)),
    "Saturn": frozenset((3,6,11)),
    "Rahu": frozenset((3,6,10,11)),
    "Ketu": frozenset((3,6,10,11)),
}
# 26.3–8 Sastri complete positions; Kapoor pp.246–247 have incomplete
# Mercury and Venus lists. Keep the exact missing-coordinate ambiguity
# in a separate printed-witness arm rather than zip unequal lists.
VEDHA={
    "Sun":{11:5,3:9,10:4,6:12},
    "Moon":{7:2,1:5,6:12,11:8,10:4,3:9},
    "Mars":{3:12,11:5,6:9},
    "Mercury":{2:5,4:3,6:9,8:1,10:8,11:12},
    "Jupiter":{2:12,11:8,9:10,5:4,7:3},
    "Venus":{1:8,2:7,3:1,4:10,5:9,8:5,9:11,12:6,11:3},
    "Saturn":{3:12,11:5,6:9},
}
EXEMPT={"Sun":{"Saturn"},"Saturn":{"Sun"},"Moon":{"Mercury"},"Mercury":{"Moon"}}
# 26.25, zero-based sign thirds in increasing zodiac longitude. A retrograde
# planet does not reverse these *spatial* thirds.
THIRD={"Sun":0,"Mars":0,"Jupiter":1,"Venus":1,"Moon":2,"Saturn":2,"Mercury":None,"Rahu":None}


def relative_to_moon(natal_moon_sign,transit_sign):
    _sign(natal_moon_sign);_sign(transit_sign)
    if natal_moon_sign is None or transit_sign is None:return None
    return (transit_sign-natal_moon_sign)%12+1


def favourable_house(lord,house):
    if lord not in FAVOURABLE:raise ValueError("unknown planet")
    if house is None:return None
    if type(house) is not int or not 1<=house<=12:raise ValueError("invalid house")
    return house in FAVOURABLE[lord]


@dataclass(frozen=True)
class Vedha:
    status:str
    obstruction_house:int|None
    blockers:tuple[str,...]
    unknown_positions:tuple[str,...]
    source:str


def vedha(lord, *, natal_moon_sign, signs:Mapping,
          table_policy, blocker_policy, node_policy):
    """Return unblocked/blocked/unresolved/not_favourable.

    Vedha nullifies favourable placement; absence of a positive flag is
    not automatically an adverse prediction. The node-as-Sun mapping
    is an explicit extension of 26.2, not separately printed in 3–8.
    """
    if lord not in FAVOURABLE:raise ValueError("unknown lord")
    if set(signs)-set(VIM_ORDER):raise ValueError("unknown planet in signs")
    for x in signs.values():_sign(x)
    if table_policy not in ("sastri_complete","kapoor_literal_incomplete"):
        raise ValueError("explicit table policy required")
    if blocker_policy not in ("seven_classical","all_nine"):
        raise ValueError("explicit blocker universe required")
    if node_policy not in ("unmapped","sun_analogy"):
        raise ValueError("explicit node policy required")
    h=relative_to_moon(natal_moon_sign,signs.get(lord))
    fav=favourable_house(lord,h)
    if fav is None:return Vedha("unresolved",None,(),(),"missing_coordinate")
    if not fav:return Vedha("not_favourable",None,(),(),"26.2")
    if lord in NODES and node_policy=="unmapped":
        return Vedha("unresolved",None,(),(),"node_vedha_not_explicit")
    base="Sun" if lord in NODES else lord
    # The incomplete printed lists cannot establish a complete pairing.
    # Retain the affected planet tables as unresolved in this literal arm.
    # The corrected complete arm uses independently supported coordinates.
    if table_policy=="kapoor_literal_incomplete" and base in {"Mercury","Venus"}:
        return Vedha("unresolved",None,(),(),"incomplete_printed_mapping")
    target=VEDHA[base][h]
    universe=PLANETS if blocker_policy=="seven_classical" else VIM_ORDER
    considered=tuple(p for p in universe if p!=lord and p not in EXEMPT.get(base,set()))
    blockers=tuple(p for p in considered if relative_to_moon(natal_moon_sign,signs.get(p))==target)
    unknown=tuple(p for p in considered if signs.get(p) is None)
    status_="blocked" if blockers else "unresolved" if unknown else "unblocked"
    return Vedha(status_,target,blockers,unknown,"sun_analogy" if lord in NODES else table_policy)


def decan_gate(lord,longitude,*,policy,ketu_policy):
    if lord not in FAVOURABLE:raise ValueError("unknown lord")
    if policy not in ("whole_sign","26.25_third"):raise ValueError("explicit decan policy required")
    if ketu_policy not in ("unmapped","rahu_analogy"):raise ValueError("explicit Ketu policy required")
    if longitude is None:return None
    x=_lon(longitude)
    if policy=="whole_sign":return True
    if lord=="Ketu" and ketu_policy=="unmapped":return None
    third=THIRD["Rahu" if lord=="Ketu" else lord]
    return third is None or int((x%30)//10)==third


# 26.9–24, selective non-medical topic codes per house. Empty is "no
# admitted topic", not "nothing occurs". These codes deliberately omit
# individual life-risk/health claims; do not promote loss or acquisition
# of children into specific birth or death event labels.
TOPIC_CODES={
    "Sun":("W- U- T~","W- U-","O+ W+ U+ X+","U-","U- N-","X+ U+",
           "T~ U-","U- Q- A-","U- R- N-","SU+","O+ N+ W+","U- W- Q- R-"),
    "Moon":("SU+","W-","SU+","U-","U-","","U+","U-","","SU+","U+","W-"),
    "Mars":("U- R-","U- Q- W-","SU+ W+ U+","O- R-","C- U- Q- R-",
            "Q+ X+ W+ SU+","Q- S-","W- N-","N- W-","SU- U-","W+ L+","W-"),
    "Mercury":("W-","W+","X-","W+","Q- S- C-","SU+","Q-","W+ C+","SU-","U+","W+","N- U-"),
    "Jupiter":("M- W- X-","W+ R+ U+","O- R- B-","R- N- AN-","C+ R+ A+",
               "X- R-","T~ S+ C+","T~ W- U-","SU+ U+","L- O- C-","C+ O+ N+","U- L-"),
    "Venus":("U+","W+","SU+","U+ R+","C+","","S-","W+","U+","Q-","U+","W+"),
    "Saturn":("","W- C-","O+ W+","S- R- W-","W- C- U-","U+",
              "S- T~ U-","C- R- W-","W- D- R- U-","N-","U+ W+ N+","B- W- X- S- C-"),
    "Rahu":("","W-","U+","U-","W-","U+","W-","","W-","W+","U+","W-"),
}
VERSE_BLOCK={"Sun":"9–11","Moon":"12","Mars":"13–16","Mercury":"17",
             "Jupiter":"18–20","Venus":"21","Saturn":"22–23","Rahu":"24"}


@dataclass(frozen=True)
class TransitRow:
    lord:str
    house:int
    source:str
    topics:tuple[Topic,...]
    note:str


def topic_row(lord,house,*,ketu_policy):
    favourable_house(lord,house)
    if house is None:raise ValueError("house required")
    if ketu_policy not in ("unmapped","rahu_analogy"):raise ValueError("explicit Ketu topic policy required")
    if lord=="Ketu" and ketu_policy=="unmapped":
        return TransitRow(lord,house,"unmapped",(),"no separate detailed Ketu table")
    base="Rahu" if lord=="Ketu" else lord
    return TransitRow(lord,house,"26."+VERSE_BLOCK[base],decode(TOPIC_CODES[base][house-1]),
                      "Kapoor commentary analogy" if lord=="Ketu" else "selective base topics")


def modifier_flags(lord,house,quality:Qualities,*,benefic_aspect,malefic_aspect,enemy_aspect):
    """26.30–32: keep cancellation and magnification conditions separate."""
    fav=favourable_house(lord,house);adv=tri_not(fav)
    if not isinstance(quality,Qualities):raise ValueError("quality required")
    strong=tri_or(quality.own,quality.exalted)
    bad=tri_or(quality.debilitated,quality.enemy,quality.combust)
    return {
        "26.30.cancel_adverse":state(tri_and(adv,tri_or(benefic_aspect,enemy_aspect))),
        "26.30.cancel_favourable":state(tri_and(fav,tri_or(malefic_aspect,enemy_aspect))),
        "26.31.cancel_adverse":state(tri_and(adv,strong)),
        "26.31.full_favourable":state(tri_and(fav,strong)),
        "26.32.cancel_favourable":state(tri_and(fav,bad)),
        "26.32.aggravated_adverse":state(tri_and(adv,bad)),
    }


# 26.42–44 inclusive counting, 27 equal stars (source worked examples).
LATTA = {"Sun":(1,12),"Mars":(1,3),"Jupiter":(1,6),"Saturn":(1,8),
         "Venus":(-1,5),"Mercury":(-1,7),"Rahu":(-1,9),"Moon":(-1,22)}


def latta_star(lord,star,*,witness):
    if lord not in FAVOURABLE:raise ValueError("unknown planet")
    if witness not in ("sastri_sanskrit_9","kapoor_printed_8"):raise ValueError("explicit Latta witness required")
    if type(star) is not int or not 0<=star<27:raise ValueError("invalid 27-star index")
    if lord not in LATTA:return None
    direction,count=LATTA[lord]
    if lord=="Rahu" and witness=="kapoor_printed_8":count=8
    return (star+direction*(count-1))%27


def latta_hits(natal_star,transit_stars:Mapping,*,witness):
    if type(natal_star) is not int or not 0<=natal_star<27:raise ValueError("invalid natal star")
    if set(transit_stars)-set(FAVOURABLE):raise ValueError("unknown planet")
    out={}
    for lord,star in transit_stars.items():
        dst=latta_star(lord,star,witness=witness)
        out[lord]=None if dst is None else dst==natal_star
    # 26.47's cumulative rule remains a count, not a quantitative risk.
    return out


@dataclass(frozen=True)
class GocharaAssessment:
    lord:str
    house:int|None
    basic_favourable:Tri
    obstruction:Vedha
    third_gate:Tri
    admitted_favourable:Tri
    row:TransitRow|None


def assess(lord, *, natal_moon_sign, longitudes:Mapping,
           table_policy,blocker_policy,node_policy,phase_policy,ketu_policy):
    if set(longitudes)-set(VIM_ORDER):raise ValueError("unknown planet")
    signs={p:sign_of(x) if x is not None else None for p,x in longitudes.items()}
    h=relative_to_moon(natal_moon_sign,signs.get(lord));fav=favourable_house(lord,h)
    obstruction=vedha(lord,natal_moon_sign=natal_moon_sign,signs=signs,
                       table_policy=table_policy,blocker_policy=blocker_policy,node_policy=node_policy)
    phase=decan_gate(lord,longitudes.get(lord),policy=phase_policy,ketu_policy=ketu_policy)
    blocked={"unblocked":True,"blocked":False,"unresolved":None,"not_favourable":False}[obstruction.status]
    return GocharaAssessment(lord,h,fav,obstruction,phase,tri_and(fav,blocked,phase),
                             None if h is None else topic_row(lord,h,ketu_policy=ketu_policy))
