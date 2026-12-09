"""Source-indexed Phaladeepika 15.30, 20.39, 45–54, 56–57.

Independent traditional-condition diagnostics, not an individual forecast.
Planetary strengths and aspect facts must be declared, not inferred by fit.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from typing import Mapping

from bphs_kalachakra_source import _fraction
from bphs_planetary_friendship import PLANETS, SIGN_LORDS, EXALTATION
from phaladeepika_house_lords import (
    KENDRA, TRIKONA, DUSTHANA, owned_houses, tri_and, tri_or, tri_not,
    state, strength_is, Qualities,
)
from phaladeepika_nakshatra_nisarga import VIM_ORDER, SEED_OFFSETS, vim_children

NODES = ("Rahu","Ketu")
RELATION_KINDS = ("exchange","cooccupation","mutual_aspect","mutual_kendra","mutual_trikona")
DEEP_EXALTATION = dict(zip(PLANETS,(10,33,298,165,95,357,200)))
# 4.22–23, source units, not provider-specific strength units.
MIN_RUPAS = {
    "sastri_equal_to_sun": dict(zip(PLANETS,map(Fraction,("6.5","6","5","7","6.5","5.5","5")))),
    "kapoor_printed": dict(zip(PLANETS,map(Fraction,("6.5","6","5","7","8.5","5.5","5")))),
}
COMBUSTION_DIRECT = {"Moon":12,"Mars":17,"Mercury":14,"Jupiter":11,"Venus":10,"Saturn":15}
COMBUSTION_RETRO = {**COMBUSTION_DIRECT,"Mercury":12,"Venus":8}


def _lord(p):
    if p not in VIM_ORDER: raise ValueError("unknown lord")
    return p


def _sign(s):
    if s is not None and (type(s) is not int or not 0<=s<12):
        raise ValueError("invalid sign")
    return s


def _lon(value):
    x=_fraction(value,"longitude")
    if not 0<=x<360:raise ValueError("longitude outside [0,360)")
    return x


def sign_of(value):
    return int(_lon(value)//30)


def navamsa_sign(value):
    """Equal 108-pada D9 sign mapping, half-open boundaries."""
    return int(_lon(value)*Fraction(3,10))%12


def strength_category(lord, total, *, unit, witness):
    _lord(lord)
    if unit not in ("rupa","virupa"):raise ValueError("explicit shadbala unit required")
    if witness not in MIN_RUPAS:raise ValueError("explicit strength witness required")
    thresholds=MIN_RUPAS[witness]
    if lord not in thresholds or total is None:return "unknown"
    x=_fraction(total,"strength")
    if x<0:raise ValueError("negative total")
    if unit=="virupa":x/=60
    # 4.22–23 says strong at stated total, weak below. Mapping to
    # existing 'full' gate is explicit, not a probability or exact magnitude.
    return "full" if x>=thresholds[lord] else "weak"


def bhava_strength(lord_rupas, dig_rupas, drig_rupas):
    """4.24 numerical total, not a new full/weak-house threshold."""
    if any(x is None for x in (lord_rupas,dig_rupas,drig_rupas)):return None
    a,b,c=(_fraction(x,"rupas") for x in (lord_rupas,dig_rupas,drig_rupas))
    return a+1+b+c


def combustion(lord, planet_lon, sun_lon, *, retrograde, convention):
    """Kapoor note after 2.36: shortest longitudinal distance, inclusive orb.

    Commentary sensitivity only. The source does not supply a cutoff
    inequality; inclusive equality is a declared numerical convention.
    """
    _lord(lord); state(retrograde)
    if convention!="kapoor_note_inclusive":raise ValueError("explicit convention required")
    if lord not in COMBUSTION_DIRECT or planet_lon is None or sun_lon is None:return None
    distance=abs((_lon(planet_lon)-_lon(sun_lon)+180)%360-180)
    a,b=(distance<=COMBUSTION_DIRECT[lord],distance<=COMBUSTION_RETRO[lord])
    if retrograde is None:return a if a==b else None
    return b if retrograde else a


@dataclass(frozen=True)
class Relation:
    exchange: bool|None
    cooccupation: bool|None
    mutual_aspect: bool|None
    mutual_kendra: bool|None
    mutual_trikona: bool|None

    @property
    def related(self):
        return tri_or(*vars(self).values())


def relationship(first,second,signs:Mapping,*,mutual_aspect:bool|None,angular_policy):
    """15.30: five independent relations. Only mutual aspect is supplied.

    Whole-sign policy includes relative angular signs (incl. conjunction)
    and trinal 5/9. Nonconjunctive angles is a narrower geometry sensitivity.
    """
    _lord(first);_lord(second);state(mutual_aspect)
    if first==second:raise ValueError("relationship requires two distinct planets")
    if angular_policy not in ("whole_sign","nonconjunctive_angles"):
        raise ValueError("explicit angular policy required")
    a,b=_sign(signs.get(first)),_sign(signs.get(second))
    if a is None or b is None:return Relation(None,None,mutual_aspect,None,None)
    # Under the declared seven-owner system no node can own a sign.
    # This exchange predicate is structurally false, not an assertion
    # that every historical tradition rejects node co-rulership.
    ex=SIGN_LORDS[a]==second and SIGN_LORDS[b]==first
    delta=(a-b)%12
    angular=delta in ({0,3,6,9} if angular_policy=="whole_sign" else {3,6,9})
    return Relation(ex,a==b,mutual_aspect,angular,delta in {4,8})


def full_aspect_matrix(signs, *, aspect_policy):
    """4.9: seventh-only or special full classical sign-aspect arm.

    This does not implement fractional aspects, or degree-orb aspects.
    No special node-aspect doctrine is supplied; retain unknown for
    directions from a node. Mutuality is evaluated as a conjunction.
    """
    if aspect_policy not in ("seventh_only","classical_special"):
        raise ValueError("explicit aspect policy required")
    def directed(a,b):
        x,y=_sign(signs.get(a)),_sign(signs.get(b))
        if x is None or y is None or a in NODES:return None
        h=(y-x)%12+1
        extra={"Mars":{4,8},"Jupiter":{5,9},"Saturn":{3,10}}
        return h in ({7}|extra.get(a,set()) if aspect_policy=="classical_special" else {7})
    return {frozenset((a,b)):tri_and(directed(a,b),directed(b,a)) for a,b in combinations(VIM_ORDER,2)}


def relation_matrix(signs, *, aspects:Mapping, angular_policy):
    """aspects keys are unordered frozensets of distinct named planets."""
    valid={frozenset(p) for p in combinations(VIM_ORDER,2)}
    if set(aspects)-valid:raise ValueError("invalid aspect key")
    return {frozenset((p,q)):relationship(p,q,signs,
                mutual_aspect=aspects.get(frozenset((p,q))),angular_policy=angular_policy)
            for p,q in combinations(VIM_ORDER,2)}


@dataclass(frozen=True)
class Rule:
    verse: str
    planets: tuple[str,...]
    status: str
    direction: str
    condition: str


def _rule(verse,planets,value,direction,condition):
    return Rule(verse,tuple(planets),state(value),direction,condition)


def yoga_rules(lagna, signs, strengths, relations, *, dual_owner_note,
               conjunction_policy, trine_policy, node53_reading, node_relation_universe, pair49_reading, natures):
    """20.45–53, independent flags; no fixed-point reinforcement.

    Node 53 connected reading requires one related planet; unconnected
    reading checks all distinct planets, not just a chosen partner.
    """
    if dual_owner_note not in (True,False) or type(dual_owner_note) is not bool:
        raise ValueError("explicit commentary inclusion required")
    if conjunction_policy not in ("cooccupation","any_relation"):
        raise ValueError("explicit conjunction interpretation required")
    if trine_policy not in ("five_nine","one_five_nine"):
        raise ValueError("explicit trinal ownership policy required")
    if node53_reading not in ("connected_sastri","unconnected_kapoor","unconnected_kapoor_auspicious_house"):
        raise ValueError("explicit node witness required")
    if pair49_reading not in ("kapoor_good","sastri_no_harm"):
        raise ValueError("explicit 20.49 witness required")
    if node_relation_universe not in ("seven_classical","all_nine"):
        raise ValueError("explicit node relationship universe required")
    valid={frozenset(pair) for pair in combinations(VIM_ORDER,2)}
    if set(relations)!=valid or any(not isinstance(v,Relation) for v in relations.values()):
        raise ValueError("complete distinct-planet relation matrix required")
    universe=PLANETS if node_relation_universe=="seven_classical" else VIM_ORDER
    if type(lagna) is not int or not 0<=lagna<12:raise ValueError("invalid Lagna")
    trines=TRIKONA|({1} if trine_policy=="one_five_nine" else set())
    own={p:set(owned_houses(lagna,p)) for p in VIM_ORDER}
    for p in VIM_ORDER:
        _sign(signs.get(p));strength_is(strengths.get(p,"unknown"),"full")
        if natures.get(p,"unknown") not in ("benefic","malefic","unknown"):
            raise ValueError("invalid nature")
    def r(p,q):
        if p==q:return False
        return relations[frozenset((p,q))].related
    def conjunct(p,q):
        return (relations[frozenset((p,q))].cooccupation if conjunction_policy=="cooccupation" else r(p,q))
    def role(p,q):return bool(own[p]&KENDRA and own[q]&trines)
    out=[]
    for p,q in combinations(VIM_ORDER,2):
        # Only distinct classical lords can fulfill ownership roles.
        kt=role(p,q) or role(q,p)
        if kt:
            out.append(_rule("20.45",(p,q),r(p,q),"favourable","related_distinct_owners"))
            out.append(_rule("20.47a",(p,q),conjunct(p,q),"favourable","associated_distinct_owners"))
            if pair49_reading=="kapoor_good":
                out.append(_rule("20.49",(p,q),True,"favourable","mutual_periods_even_without_relation"))
            else:
                out.append(_rule("20.49.related",(p,q),r(p,q),"favourable","related_mutual_periods"))
                out.append(_rule("20.49.unrelated",(p,q),tri_not(r(p,q)),"neutral","unrelated_no_harm_only"))
        for k,t in ((p,q),(q,p)):
            if own[k]&KENDRA and own[t]&TRIKONA:
                out.append(_rule("20.46",(k,t),tri_and(r(k,t),strength_is(strengths.get(k,"unknown"),"full")),
                                 "favourable","strong_angular_lord"))
    for k in PLANETS:
        if not own[k]&KENDRA:continue
        # One additional distinct trinal owner (5 and 9); don't
        # duplicate the dual-owner commentary as a three-planet relation.
        fifth=SIGN_LORDS[(lagna+4)%12];ninth=SIGN_LORDS[(lagna+8)%12]
        if len({k,fifth,ninth})==3:
            out.append(_rule("20.47b",(k,fifth,ninth),tri_and(r(k,fifth),r(k,ninth)),
                             "favourable","related_to_both_distinct_trinal_owners"))
        if dual_owner_note and own[k]&TRIKONA:
            out.append(_rule("20.47.note",(k,),True,"favourable","kapoor_dual_ownership"))
    for p in PLANETS:
        if own[p]&KENDRA:
            nature=natures.get(p,"unknown")
            ben=None if nature=="unknown" else nature=="benefic"
            mal=None if nature=="unknown" else nature=="malefic"
            out.append(_rule("20.50–51",(p,),ben,"adverse","angular_benefic"))
            out.append(_rule("20.51",(p,),mal,"favourable","angular_malefic"))
    for p in NODES:
        s=signs.get(p)
        h=None if s is None else (s-lagna)%12+1
        elig=None if h is None else h in KENDRA|trines
        linked=tri_or(*(r(p,q) for q in PLANETS if own[q]&(KENDRA|trines)))
        out.append(_rule("20.52",(p,),tri_and(elig,linked),"favourable","node_house_and_lord_relation"))
        if s is None:good_owner=None
        else:
            nature=natures.get(SIGN_LORDS[s],"unknown")
            good_owner=None if nature=="unknown" else nature=="benefic"
        if node53_reading=="connected_sastri":
            for q in universe:
                if q==p:continue
                out.append(_rule("20.53.connected",(q,p),tri_and(good_owner,r(p,q)),
                                 "favourable","related_planet_MD_node_AD"))
        else:
            no_rel=tri_not(tri_or(*(r(p,q) for q in universe if q!=p)))
            good_house=None if h is None else h not in DUSTHANA
            out.append(_rule("20.53.unconnected",(p,),tri_and(good_owner,good_house,no_rel),
                             "favourable","unconnected_node_AD"))
            if node53_reading=="unconnected_kapoor_auspicious_house":
                out.append(_rule("20.53.note_eligibility",(p,),tri_and(elig,no_rel),
                                 "neutral","node_MD_eligibility_only; AD_yogakaraka_required"))
    return tuple(out)


def yoga_pair_48(parent,child,*,parent_yogakaraka,child_malefic,related):
    _lord(parent);_lord(child)
    return _rule("20.48",(parent,child),
                 False if parent==child else tri_and(parent_yogakaraka,child_malefic,related),
                 "favourable","related_malefic_AD")


def yoga_phases_54(parent,*,yogakaraka,natures,karaka_facts,reading):
    """Evaluate the actual child order, including prebirth children.

    The first eligible karaka AD initiates; later malefic ADs are distinct
    stages. The Ojha note is a separate qualification of the initial
    stage, requiring an additional supplied fact; it is not auto-applied.
    """
    if reading not in ("base_karaka_then_malefic","ojha_opening_qualification"):
        raise ValueError("explicit reading required")
    state(yogakaraka)
    started=False;out=[]
    for c in vim_children(parent):
        k=karaka_facts.get(c.lord);state(k)
        n=natures.get(c.lord,"unknown")
        if n not in ("benefic","malefic","unknown"):raise ValueError("invalid nature")
        init=tri_and(yogakaraka,tri_not(started),k)
        amplify=tri_and(yogakaraka,started,None if n=="unknown" else n=="malefic")
        out.append((c.path,c.visible_start,c.visible_end,
                    state(init),state(amplify),
                    "separate_opening_qualification_unresolved" if reading=="ojha_opening_qualification" else "base"))
        started=tri_or(started,k)
    return tuple(out)


def rahu_association_39(lord,signs,*,association_policy,related=None):
    """Separate same-sign association versus wider-relation sensitivity."""
    _lord(lord)
    if association_policy not in ("same_sign","wider_relation"):
        raise ValueError("explicit association policy required")
    if lord=="Rahu":raise ValueError("supply another planet")
    a,b=_sign(signs.get(lord)),_sign(signs.get("Rahu"))
    value=(None if a is None or b is None else a==b) if association_policy=="same_sign" else related
    return _rule("20.39",(lord,"Rahu"),value,"mixed","terminal_portion_duration_not_specified")


def dignity_arc(lord,longitude):
    _lord(lord)
    if lord not in DEEP_EXALTATION or longitude is None:return "unknown"
    d=(_lon(longitude)-DEEP_EXALTATION[lord])%360
    # Preserve exact boundary state rather than deciding by motion.
    return "deep_exaltation" if d==0 else "deep_debilitation" if d==180 else "descending" if d<180 else "ascending"


def dignity_56_57(lord,longitude,*,rasi:Qualities,d9:Qualities,
                  auspicious_house,auspicious_d9,full_start,full_end,middling_reading):
    """56 arc and 57 mixed/late-half condition remain separate."""
    _lord(lord)
    a,b=_fraction(full_start,"start"),_fraction(full_end,"end")
    if b<=a:raise ValueError("invalid full period")
    if not isinstance(rasi,Qualities) or not isinstance(d9,Qualities):raise ValueError("explicit qualities required")
    arc=dignity_arc(lord,longitude)
    if middling_reading=="sastri_rasi":
        middling=tri_or(rasi.exalted,rasi.friendly)
    elif middling_reading=="kapoor_commentary_d9":
        middling=tri_or(d9.exalted,d9.friendly)
    else:raise ValueError("explicit 20.56 reading required")
    worst=tri_or(rasi.debilitated,rasi.enemy,d9.debilitated,d9.enemy)
    mixed=tri_and(tri_or(rasi.debilitated,rasi.enemy,rasi.combust),
                  tri_or(auspicious_house,auspicious_d9))
    return dict(arc=arc,middling=state(middling),worst=state(worst),mixed=state(mixed),
                late_half=((a+b)/2,b),late_half_favourable=state(mixed))
