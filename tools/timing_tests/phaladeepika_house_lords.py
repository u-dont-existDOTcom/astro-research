"""Phaladeepika 20.2–20, 41–44: source-indexed house-lord diagnostics.

All inputs are generic. Topics are selective analytical metadata, not
specific event assertions. Whole-sign ownership is a declared calculation
arm; house/planet strength and dignity facts are supplied by the caller.
No personal chart, outcome score, mortality or medical-risk calculation.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Mapping

from bphs_planetary_friendship import SIGN_LORDS
from phaladeepika_nakshatra_nisarga import SEED_OFFSETS, VIM_ORDER, VIM_YEARS
from phaladeepika_outcome_topics import decode, Topic
from phaladeepika_placement import relative_house

DUSTHANA = frozenset((6, 8, 12))
KENDRA = frozenset((1, 4, 7, 10))
TRIKONA = frozenset((5, 9))
WITNESSES = ("sastri_local", "kapoor_local")
GATES = ("sastri_disjunctive", "kapoor_conservative")
Tri = bool | None


def tri_and(*values: Tri) -> Tri:
    _validate_tri(values)
    return False if False in values else True if all(v is True for v in values) else None


def tri_or(*values: Tri) -> Tri:
    _validate_tri(values)
    return True if True in values else False if all(v is False for v in values) else None


def tri_not(value: Tri) -> Tri:
    _validate_tri((value,))
    return None if value is None else not value


def _validate_tri(values):
    if any(v is not None and type(v) is not bool for v in values):
        raise ValueError("condition must be bool or None")


def state(value: Tri) -> str:
    _validate_tri((value,))
    return "active" if value is True else "inactive" if value is False else "unresolved"


@dataclass(frozen=True)
class Qualities:
    """Independent sign/motion facts; unknown is distinct from false."""
    own: Tri = None
    exalted: Tri = None
    friendly: Tri = None
    enemy: Tri = None
    debilitated: Tri = None
    retrograde: Tri = None
    combust: Tri = None

    def __post_init__(self):
        _validate_tri(tuple(vars(self).values()))
        if self.exalted is True and self.debilitated is True:
            raise ValueError("incompatible dignity facts")


@dataclass(frozen=True)
class NatalLord:
    sign: int | None
    strength: str = "unknown"
    qualities: Qualities = Qualities()

    def __post_init__(self):
        if self.sign is not None:
            relative_house(0, self.sign)
        if self.strength not in ("full", "weak", "intermediate", "unknown"):
            raise ValueError("explicit strength category required")
        if not isinstance(self.qualities, Qualities):
            raise ValueError("invalid qualities")


def strength_is(value: str, target: str) -> Tri:
    if value not in ("full", "weak", "intermediate", "unknown"):
        raise ValueError("invalid strength")
    return None if value == "unknown" else value == target


def house_owners(lagna: int) -> dict[int, str]:
    relative_house(0, lagna)
    return {h: SIGN_LORDS[(lagna+h-1)%12] for h in range(1,13)}


def owned_houses(lagna: int, lord: str) -> tuple[int, ...]:
    if lord not in VIM_ORDER:
        raise ValueError("unknown planetary lord")
    return tuple(h for h,p in house_owners(lagna).items() if p == lord)


def placement_gates(natal: NatalLord, lagna: int, reading: str) -> tuple[Tri,Tri]:
    """20.14. Good/bad conditions are independent, not complements."""
    if reading not in GATES:
        raise ValueError("explicit gate reading required")
    relative_house(0,lagna)
    q=natal.qualities
    good_house=None if natal.sign is None else relative_house(lagna,natal.sign) not in DUSTHANA
    if reading=="sastri_disjunctive":
        positive=tri_or(q.own,q.exalted,q.friendly,q.retrograde,good_house)
    else:
        # Conservative operational reading of Kapoor's conjunctive wording;
        # not asserted as an independently attested Sanskrit lineage.
        positive=tri_and(good_house,tri_or(q.own,q.exalted,q.retrograde))
    negative=tri_or(q.enemy,q.debilitated,q.combust,tri_not(good_house))
    return positive,negative


# Source-local predicates as stated in the English readings, additional to
# the common 20.14 gate. The chapter's opening strength theme is not turned
# into an invented numerical threshold. 19/21 tags reused as a vocabulary.
# Each entry (topic tags, local condition, witness alternative).
POSITIVE = (
    ("N+ U+ W+", "house_full", "house_full"),          # 20.2
    ("R+ C+ W+ N+", "none", "none"),                   # 20.3
    ("SB+ U+ N+ O+", "lord_full", "both_full"),        # 20.4
    ("R+ G+ V+ L+ W+ O+", "none", "house_full"),       # 20.5
    ("C+ R+ A+ O+ N+", "none", "house_full"),          # 20.6
    ("X+ U+ W+", "none", "house_full"),                # 20.7
    ("W+ S+ U+ T~", "none", "house_full"),             # 20.8
    ("W+ N+ Q+", "lord_full", "lord_full"),            # 20.9
    ("W+ S+ C+ R+ D+ A+ U+", "none", "lord_full"),     # 20.10
    ("B+ SU+ U+ N+ O+", "none", "both_full"),          # 20.11
    ("W+ R+ U+", "none", "lord_full"),                # 20.12
    ("D+ A+ N+", "none", "none"),                    # 20.13
)
NEGATIVE = (
    ("O- U-", "none", "none"),                         # 20.15a
    ("R- W- A- U-", "none", "none"),                   # 20.15b
    ("SB- X- N- U-", "dusthana", "lord_weak"),         # 20.16a
    ("P- R- L- WA-", "lord_weak", "lord_weak"),         # 20.16b
    ("C- U- T~ A-", "lord_weak", "lord_weak"),          # 20.17a
    ("TH- W- X- N- U-", "lord_weak", "lord_weak"),           # 20.17b
    ("R- S- V- T~ U-", "lord_weak", "lord_weak"),        # 20.18a
    ("U- W- T~ N-", "lord_weak", "lord_weak"),               # 20.18b
    ("D- S- C- P- W-", "lord_weak", "lord_weak"),        # 20.19a
    ("SU- N- M- U-", "lord_weak", "lord_weak"),          # 20.19b
    ("SB- C- U-", "lord_weak", "lord_weak"),                # 20.20a
    ("N- W- U-", "lord_weak", "lord_weak"),                # 20.20b
)


@dataclass(frozen=True)
class HouseRule:
    identifier: str
    house: int
    lord: str
    direction: str
    topics: tuple[Topic,...]
    status: str
    local_condition: str


def _local_condition(name: str, natal: NatalLord, hstrength: str, lagna: int) -> Tri:
    if name == "none": return True
    if name == "house_full": return strength_is(hstrength,"full")
    if name == "lord_full": return strength_is(natal.strength,"full")
    if name == "lord_weak": return strength_is(natal.strength,"weak")
    if name == "both_full": return tri_and(strength_is(hstrength,"full"),strength_is(natal.strength,"full"))
    if name == "dusthana":
        return None if natal.sign is None else relative_house(lagna,natal.sign) in DUSTHANA
    raise ValueError("unknown local condition")


def house_rules(lagna: int, natal: Mapping[str,NatalLord],
                house_strength: Mapping[int,str], *, witness: str, gate: str) -> tuple[HouseRule,...]:
    if witness not in WITNESSES or gate not in GATES:
        raise ValueError("explicit witness and gate required")
    if set(natal)-set(VIM_ORDER) or any(not isinstance(v,NatalLord) for v in natal.values()):
        raise ValueError("invalid natal facts")
    if any(type(h) is not int or h not in range(1,13) for h in house_strength):
        raise ValueError("invalid house index")
    for v in house_strength.values(): strength_is(v,"full")
    result=[]
    for h,p in house_owners(lagna).items():
        n=natal.get(p,NatalLord(None)); hs=house_strength.get(h,"unknown")
        good,bad=placement_gates(n,lagna,gate)
        for direction,table,global_value in (("favourable",POSITIVE,good),("adverse",NEGATIVE,bad)):
            codes,sa,ka=table[h-1]
            local=sa if witness==WITNESSES[0] else ka
            # 20.5: Sanskrit/Sastri's female association is broader than
            # Kapoor's marital rendering. 20.19a elder referent differs.
            if h==4 and direction=="favourable" and witness==WITNESSES[1]:
                codes=codes.replace("V+","S+")
            if h==9 and direction=="adverse":
                codes+=" SB-" if witness==WITNESSES[1] else " R-"
            ident=(f"20.{h+1}" if direction=="favourable"
                   else f"20.{15+(h-1)//2}{'a' if h%2 else 'b'}")
            result.append(HouseRule(ident,h,p,direction,decode(codes),
                                    state(tri_and(global_value,_local_condition(local,n,hs,lagna))),local))
    assert len(result)==24
    return tuple(result)


@dataclass(frozen=True)
class HouseBinding:
    path: tuple[int,...]
    start: Fraction
    end: Fraction
    active: tuple[HouseRule,...]
    unresolved: tuple[HouseRule,...]
    inactive: tuple[HouseRule,...]


def bind_major_periods(periods, rules) -> tuple[HouseBinding,...]:
    """Keep both owned houses and both polarities; nodes get no invented ownership."""
    rules=tuple(rules)
    if len(rules)!=24 or len({r.identifier for r in rules})!=24:
        raise ValueError("complete 24-row registry required")
    out=[]; last=None
    for p in periods:
        if p.system not in SEED_OFFSETS or p.lord not in VIM_ORDER or len(p.path)!=1 or p.full_end-p.full_start!=VIM_YEARS[p.lord]:
            raise ValueError("expected valid major period")
        if last is not None and (p.system!=last.system or p.full_start!=last.full_end or p.path!=(last.path[0]+1,) or p.lord!=VIM_ORDER[(VIM_ORDER.index(last.lord)+1)%9]):
            raise ValueError("noncontiguous or mixed periods")
        last=p
        if p.visible_end is None:continue
        matches=[r for r in rules if r.lord==p.lord]
        groups={s:tuple(r for r in matches if r.status==s)
                for s in ("active","unresolved","inactive")}
        out.append(HouseBinding(p.path,p.visible_start,p.visible_end,**groups))
    return tuple(out)


def manifestation_gate(parent: str, child: str, *, related: Tri, similarly_placed: Tri) -> str:
    """20.43–44: separate later-subperiod manifestation diagnostic.

    Explicitly do not infer relation or similar circumstances, or silently
    substitute this gate for the whole-major-period outcome model.
    """
    if parent not in VIM_ORDER or child not in VIM_ORDER:raise ValueError("unknown lord")
    _validate_tri((related,similarly_placed))
    return "inactive" if parent==child else state(tri_or(related,similarly_placed))


def functional_lord_flags(lagna: int, lord: str, *, nature: str) -> tuple[tuple[str,str],...]:
    """20.41: independent functional-lord clauses, no forced precedence."""
    if nature not in ("benefic","malefic","unknown"):raise ValueError("invalid nature")
    h=set(owned_houses(lagna,lord)); result=[]
    if h&KENDRA:
        result.append(("20.41.kendra", {"benefic":"adverse","malefic":"favourable","unknown":"unresolved"}[nature]))
    if h&({1}|TRIKONA):result.append(("20.41.trikona","favourable"))
    if h&{3,6,11}:result.append(("20.41.upachaya_subset","adverse"))
    if 8 in h and (1 in h or lord in ("Sun","Moon")):
        result.append(("20.41.eighth_exception","favourable"))
    return tuple(result)


def kendra_trikona_pair_42(lagna: int, parent: str, child: str,
                           natal: Mapping[str,NatalLord], *, reading: str) -> str:
    """20.42 mutual period relationship with an explicit placement reading.

    The two different lords must fill the kendra/trikona roles. Preserve
    the disjunctive placement reading and the more restrictive joint one.
    Do not conflate this with 20.45–49's broader relation doctrine.
    """
    if reading not in ("either_placement","both_placements"):
        raise ValueError("explicit placement reading required")
    hp,hc=set(owned_houses(lagna,parent)),set(owned_houses(lagna,child))
    if parent==child:return "inactive"
    pp=natal.get(parent,NatalLord(None));pc=natal.get(child,NatalLord(None))
    if not isinstance(pp,NatalLord) or not isinstance(pc,NatalLord):
        raise ValueError("invalid natal facts")
    def occupied(p, targets):
        return None if p.sign is None else relative_house(lagna,p.sign) in targets
    def candidate(tri_owner,ken_owner,tri_pos,ken_pos):
        return tri_and(bool(tri_owner&TRIKONA),bool(ken_owner&KENDRA),
                       (tri_or if reading=="either_placement" else tri_and)(
                           occupied(tri_pos,KENDRA),occupied(ken_pos,TRIKONA)))
    return state(tri_or(candidate(hp,hc,pp,pc),candidate(hc,hp,pc,pp)))
