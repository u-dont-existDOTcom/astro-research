"""Bounded BPHS 50 and Jaimini 2.4 source-indexed sign-period topics.

No personal record, exact-event mapping or validated forecast. The code
keeps source-level conditions, conflicting directions and unresolved
facts separate. A topic is not an assertion that an event occurred.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import Mapping

from bphs_planetary_friendship import PLANETS,SIGN_LORDS,EXALTATION,natural_relation
from jaimini_sign_periods import BODIES,CO_LORDS,Period,Schedule,_sign,_chart,rasi_aspects
from phaladeepika_house_lords import Tri,tri_and,tri_or,tri_not,state
from phaladeepika_outcome_topics import Topic,decode
from bphs_sudarshana_entry import HOUSE_TOPICS

WITNESSES=("grouped_english","els_literal_translation")
QUANTIFIERS=("any_house","all_houses")
COORDINATES=("rao_alias","lord_raw_pada","lord_bphs29_pada")
JUPITER_POLICIES=("same_sign","same_sign_or_rasi_aspect")
STRENGTHS=("full","intermediate","weak","unknown")
ASPECT_POLICIES=("rasi","classical_full")
AD_REFERENCES=("parent_sign","parent_lord_sign")

# Source topic registry uses original labels, not translated prose.
# Some BPHS 50 specific clauses use a separate source topic from Ch.11.
# In particular the ninth from Paka/Bhoga has father in v15; don't
# overwrite it with the generic tenth-house father label.
def topics(codes="",extra=()):
    return tuple(dict.fromkeys((*decode(codes),*(Topic(*t) for t in extra))))


@dataclass(frozen=True)
class Chart:
    lagna:int
    positions:Mapping[str,int]
    natures:Mapping[str,str]
    lords:Mapping[int,str]
    strengths:Mapping[str,str]
    node_own_policy:str
    # Optional source facts, absent means unknown; never infer a numeric
    # threshold for 'strong' from a favourable sign.
    combustions:Mapping[str,Tri]

    def __post_init__(self):
        _sign(self.lagna);_chart(self.positions)
        if set(self.natures)-set(BODIES) or any(v not in ("benefic","malefic","unknown") for v in self.natures.values()):
            raise ValueError("invalid nature")
        if set(self.lords)!=set(range(12)) or any(type(s) is not int for s in self.lords):
            raise ValueError("explicit selected lord for all signs required")
        for s,p in self.lords.items():
            if p not in CO_LORDS.get(s,(SIGN_LORDS[s],)):
                raise ValueError("invalid selected lord")
        if set(self.strengths)-set(BODIES) or any(v not in STRENGTHS for v in self.strengths.values()):
            raise ValueError("invalid strength category")
        if self.node_own_policy not in ("dual_ownership","unknown"):
            raise ValueError("explicit node own-sign policy required")
        if set(self.combustions)-set(BODIES):raise ValueError("invalid combustion planet")
        for v in self.combustions.values():state(v)


def lords_from_schedule(schedule:Schedule):
    """One coherent realization of the selected co-lords from calculation."""
    if len(schedule.durations)!=12 or {d.sign for d in schedule.durations}!=set(range(12)):
        raise ValueError("complete sign durations required")
    return {d.sign:d.lord for d in schedule.durations}


def hsign(sign,house):
    _sign(sign)
    if type(house) is not int or not 1<=house<=12:raise ValueError("house 1..12 required")
    return (sign+house-1)%12


def group(values,quantifier):
    vals=tuple(values)
    if not vals:raise ValueError("nonempty condition group required")
    if quantifier not in QUANTIFIERS:raise ValueError("explicit house quantifier required")
    return (tri_or if quantifier=="any_house" else tri_and)(*vals)


def nature(chart,p,wanted):
    if wanted not in ("benefic","malefic"):raise ValueError("invalid nature")
    n=chart.natures.get(p,"unknown")
    return None if n=="unknown" else n==wanted


def own(chart,p,s):
    if p in PLANETS:return SIGN_LORDS[s]==p
    if chart.node_own_policy=="unknown":return None
    return p in CO_LORDS.get(s,())


def dignity(p,s,kind):
    if kind not in ("exalted","debilitated"):raise ValueError("invalid dignity")
    if p not in EXALTATION:return None
    return s==(EXALTATION[p]+(6 if kind=="debilitated" else 0))%12


def occupants(chart,s):
    _sign(s)
    return tuple(p for p in BODIES if chart.positions[p]==s)


def any_planet(chart,s,predicate):
    return tri_or(*(predicate(p) for p in occupants(chart,s)))


def has_nature(chart,s,kind):
    return any_planet(chart,s,lambda p:nature(chart,p,kind))


def nature_houses(chart,s,hs,kind,quantifier):
    return group((has_nature(chart,hsign(s,h),kind) for h in hs),quantifier)


def aspect(chart,p,s,policy):
    if policy not in ASPECT_POLICIES:raise ValueError("explicit aspect policy required")
    a=chart.positions[p]
    if policy=="rasi":return rasi_aspects(a,s)
    if p not in PLANETS:return None
    h=(s-a)%12+1
    return h in ({7}|{"Mars":{4,8},"Jupiter":{5,9},"Saturn":{3,10}}.get(p,set()))


def relation_to_sign(chart,p,s,policy):
    return tri_or(chart.positions[p]==s,aspect(chart,p,s,policy))


def friendly(p,owner):
    if p==owner:return True
    if p not in PLANETS or owner not in PLANETS:return None
    return natural_relation(p,owner)=="friend"


def enemy(p,owner):
    if p==owner:return False
    if p not in PLANETS or owner not in PLANETS:return None
    return natural_relation(p,owner)=="enemy"


@dataclass(frozen=True)
class Coordinates:
    active:int
    dwara:int
    bahya:int
    paka:int
    bhoga:int
    reading:str


def pada(sign,lord_sign,*,reading):
    _sign(sign);_sign(lord_sign)
    raw=(2*lord_sign-sign)%12
    if reading=="raw":return raw
    if reading!="bphs29_exceptions":raise ValueError("explicit pada reading required")
    if raw==sign:return (sign+9)%12
    if raw==(sign+6)%12:return (sign+3)%12
    return raw


def coordinates(chart,sign,*,reading):
    _sign(sign)
    if reading not in COORDINATES:raise ValueError("explicit coordinate reading required")
    outside=(2*sign-chart.lagna)%12
    lord_sign=chart.positions[chart.lords[sign]]
    if reading=="rao_alias":
        return Coordinates(sign,sign,outside,sign,outside,reading)
    return Coordinates(sign,sign,outside,lord_sign,
                       pada(sign,lord_sign,reading="raw" if reading=="lord_raw_pada" else "bphs29_exceptions"),reading)


@dataclass(frozen=True)
class Flag:
    rule:str
    status:str
    topics:tuple[Topic,...]
    phase:str
    reference_signs:tuple[int,...]
    # Raw/cancellation/mixture diagnostics can be reported without
    # admitting a second independent copy to topical exposure.
    diagnostic_only:bool=False


def _flag(rule,predicate,refs,codes="",extra=(),phase="whole",diagnostic_only=False):
    return Flag(rule,state(predicate),topics(codes,extra),phase,tuple(refs),diagnostic_only)


def strength_modifier(chart,s,*,witness):
    """50.2–3: the literal weak-lord inversion differs from grouped English."""
    if witness not in WITNESSES:raise ValueError("explicit witness required")
    strength=chart.strengths.get(chart.lords[_sign(s)],"unknown")
    if strength=="unknown":return "unresolved"
    if strength=="weak":return "reverse" if witness=="els_literal_translation" else "attenuated_unspecified"
    return strength


def jaimini_flags(chart,sign,*,influence_policy,jupiter_policy,aspect_policy):
    """2.4.2–6: Dvara/Bahya are always the door/outside coordinates.

    Cancellation is a separate predicate. Raw afflicted flag is diagnostic
    only; the admitted residual requires unexempt malefics in both signs.
    No health or life-risk endpoint. The 'bondage' theme is not an arrest
    prediction. Exact nearness to Jupiter is not specified by the text.
    """
    if influence_policy not in ("occupation","occupation_or_aspect"):
        raise ValueError("explicit influence reading required")
    if jupiter_policy not in JUPITER_POLICIES or aspect_policy not in ASPECT_POLICIES:
        raise ValueError("explicit Jupiter/aspect policy required")
    c=coordinates(chart,sign,reading="rao_alias")
    refs=(c.dwara,c.bahya)
    def influences(p,s):
        return chart.positions[p]==s if influence_policy=="occupation" else relation_to_sign(chart,p,s,aspect_policy)
    def affliction(s):
        return tri_or(*(tri_and(influences(p,s),nature(chart,p,"malefic")) for p in BODIES))
    def exemption(p):
        here=chart.positions[p]
        j=chart.positions["Jupiter"]==here
        if jupiter_policy=="same_sign_or_rasi_aspect":
            j=tri_or(j,rasi_aspects(chart.positions["Jupiter"],here))
        return tri_or(own(chart,p,here),j)
    def residual(s):
        return tri_or(*(tri_and(influences(p,s),nature(chart,p,"malefic"),tri_not(exemption(p))) for p in BODIES))
    raw=tri_and(*(affliction(s) for s in refs))
    rest=tri_and(*(residual(s) for s in refs))
    mixed=tri_or(*(tri_and(affliction(s),tri_or(*(tri_and(influences(p,s),nature(chart,p,"benefic")) for p in BODIES))) for s in refs))
    return (_flag("JUS.2.4.4.raw",raw,refs,diagnostic_only=True),
            _flag("JUS.2.4.5.exemption",tri_and(raw,tri_not(rest)),refs,diagnostic_only=True),
            _flag("JUS.2.4.4-5.residual",rest,refs,"U-",(("constraint/general","adverse"),)),
            _flag("JUS.2.4.6.mixed",mixed,refs,diagnostic_only=True))


def jaimini_general_flags(chart,sign,*,reading):
    """JUS 2.4 closing shubha/anyatha sutras, numbering varies.

    Lord-in-own/exalted and sign-occupied-by-benefic are separate
    supportive conditions. The alternative literal sign nature
    reading uses the selected lord's supplied nature; no hidden
    assumption that strength or health can be inferred.
    """
    s=_sign(sign);p=chart.lords[s];ls=chart.positions[p]
    if reading=="lord_dignity":
        good=tri_or(has_nature(chart,s,"benefic"),own(chart,p,ls),dignity(p,ls,"exalted"))
    elif reading=="sign_nature_occupancy":
        good=tri_or(nature(chart,p,"benefic"),has_nature(chart,s,"benefic"),
                    any_planet(chart,s,lambda q:dignity(q,s,"exalted")))
    else:raise ValueError("explicit closing-sutra reading required")
    return (_flag("JUS.2.4.shubha",good,(s,),extra=(("fortune","favourable"),)),
            _flag("JUS.2.4.anyatha",tri_not(good),(s,),extra=(("fortune","adverse"),)))


def main_flags(chart,sign,*,witness,quantifier,coordinate_reading,aspect_policy):
    """Selected non-medical theme clauses of BPHS 50, natal-position layer.

    17 calls for transit consideration too; this function does not claim
    to supply that composition. Phase words are not silently assigned
    durations. The grouped English and ELS translation arms are witnesses
    to interpretation, not necessarily distinct Sanskrit recensions.
    """
    if witness not in WITNESSES or quantifier not in QUANTIFIERS or aspect_policy not in ASPECT_POLICIES:
        raise ValueError("explicit reading required")
    c=coordinates(chart,sign,reading=coordinate_reading)
    s=c.active;lord=chart.lords[s];ls=chart.positions[lord]
    en=witness=="grouped_english";out=[]
    def add(i,v,codes="",extra=(),refs=(s,),phase="whole",diagnostic_only=False):
        out.append(_flag("BPHS.50."+i,v,refs,codes,extra,phase,diagnostic_only))
    def h(hh,kind):return has_nature(chart,hsign(s,hh),kind)
    def hs(houses,kind):return nature_houses(chart,s,houses,kind,quantifier)
    def named(p,hh):return chart.positions[p]==hsign(s,hh)
    def dig(hh,k):return any_planet(chart,hsign(s,hh),lambda p:dignity(p,chart.positions[p],k))
    ben,mal=h(1,"benefic"),h(1,"malefic")
    lb,lm=nature(chart,lord,"benefic"),nature(chart,lord,"malefic")
    add("4",hs((5,8,9),"malefic"),"U-")
    m36,b36=hs((3,6),"malefic"),hs((3,6),"benefic")
    add("5a",m36,"X+ U+" if en else "U-")
    add("5b",b36 if en else tri_and(m36,b36),"SU-")
    add("6a",tri_or(h(11,"benefic"),h(11,"malefic")) if en else tri_and(h(11,"benefic"),h(11,"malefic")),"W+")
    add("6-7",tri_or(ben,lb) if en else tri_and(ben,lb),"U+")
    # Mixed benefic/malefic ownership and occupancy. Preserve separately
    # from broad positive/negative flags; no precedence by outcome fit.
    transition=tri_or(tri_and(lb,mal),tri_and(lm,ben))
    add("7-8.early",transition,"U+",phase="early")
    add("7-8.late",transition,"U-",phase="late")
    add("8b",tri_and(lm,mal),"U-")
    mixed=tri_and(lb,ben,mal)
    add("9-10.early",mixed,"U-",phase="early")
    add("9-10.late",mixed,"U+",phase="late")
    add("11a",hs((2,5),"benefic"),"A+ SU+")
    add("11b",hs((2,5),"malefic"),"U-")
    add("12a",h(4,"benefic"),"U+")
    add("12b",h(9,"benefic"),"D+ U+")
    refs=(c.paka,c.bhoga)
    def pair_h(hh,kind):return group((has_nature(chart,hsign(r,hh),kind) for r in refs),quantifier)
    add("13",tri_and(*(has_nature(chart,r,"malefic") for r in refs)),"U-",refs=refs)
    for hh,codes,extra in ((7,"S-",()),(4,"",(("property/residence","adverse"),("status/office","adverse"))),
                           (5,"C-",()),(10,"N-",()),(9,"P-",())):
        add(("14" if hh in (7,4,5) else "15")+f".h{hh}",pair_h(hh,"malefic"),codes,extra,refs)
    add("16a",group((pair_h(hh,"benefic") for hh in (4,5,7,9,10)),quantifier),"U+",refs=refs)
    add("16b",group((pair_h(hh,"benefic") for hh in (1,4,7,10)),quantifier),"W+ X+",refs=refs)
    add("18a", (tri_and if en else tri_or)(ben,h(12,"benefic")),"U+")
    add("18b",mal if en else tri_or(mal,h(12,"malefic")),"U-")
    trines=(5,9) if en else (5,8,9,12)
    add("19a",hs(trines,"benefic"),"U+")
    add("19b",hs(trines,"malefic"),"U-")
    # Ch.50.20 specifies only movable obstruction signs; do not infer
    # fixed/dual badhaka geometry from the unprovided later doctrine.
    obstruct=hsign(s,11) if s%3==0 else None
    obstruction_mal=None if obstruct is None else has_nature(chart,obstruct,"malefic")
    add("20-21",tri_or(has_nature(chart,ls,"malefic"),obstruction_mal),"U-",(("constraint/general","adverse"),),refs=(ls,)+( () if obstruct is None else (obstruct,)))
    good22=any_planet(chart,s,lambda p:tri_or(own(chart,p,s),dignity(p,s,"exalted")))
    add("22a",good22,"W+ U+")
    add("22b",not occupants(chart,s) if en else tri_not(good22),"U-")
    add("23",tri_or(*(named("Rahu",hh) for hh in (6,8,12)),None if obstruct is None else chart.positions["Rahu"]==obstruct),"U-",(("constraint/general","adverse"),("status/authority","adverse")))
    add("34",tri_and(h(2,"benefic"),h(12,"benefic")),"U+")
    add("35-37",hs((5,9),"benefic"),"U+")
    deb_lord=dignity(lord,ls,"debilitated")
    connected_deb=tri_or(*(tri_and(relation_to_sign(chart,p,ls,aspect_policy),dignity(p,chart.positions[p],"debilitated")) for p in BODIES if p!=lord))
    add("40-41",tri_or(dig(1,"debilitated"),dig(5,"debilitated"),dig(9,"debilitated"),deb_lord,connected_deb),"W- G-")
    # 42 concerns node-owned four-sign sets and commencement, not a
    # general replacement for the selected Rasi lord.
    if lord in ("Rahu","Ketu"):
        anchor=10 if lord=="Rahu" else 7
        add("42", (ls-anchor)%12<4,"SU+",phase="early",refs=(ls,))
    # 51-52 are separately callable boundary predicates below.
    add("55",tri_or(*(tri_and(aspect(chart,p,s,aspect_policy),nature(chart,p,"benefic")) for p in BODIES)),"U+")
    add("56",tri_or(tri_and(lb,relation_to_sign(chart,lord,s,aspect_policy)),dig(1,"exalted")),"W+")
    # The grouped English ties financial gain to the timed sign's
    # benefic lord/exaltation support; ELS describes a beneficial sign
    # occupied or aspected by its lord. Own-sign relation is a narrow
    # comparator for the latter, not an independently resolved reading.
    add("57.own_sign_support",tri_and(lb,relation_to_sign(chart,lord,s,aspect_policy)),"W+",diagnostic_only=not en)
    add("58a",ls==hsign(s,12),"W-")
    add("58-59",hs((5,9),"malefic"),"C- P- U-")
    # The grouped English reads nodal trine involvement; the literal
    # ELS conjunction cannot occur in a valid opposed-node chart.
    if en:
        node60=group((chart.positions[p] in {hsign(s,h) for h in (5,9)} for p in ("Rahu","Ketu")),quantifier)
    else:node60=chart.positions["Rahu"]==chart.positions["Ketu"]
    add("60",node60,"C- W- F~ U-",diagnostic_only=not en)
    add("61",group((tri_or(h(hh,"malefic"),dig(hh,"debilitated"),
                    any_planet(chart,hsign(s,hh),lambda p:chart.combustions.get(p))) for hh in (6,8)),quantifier),"X- U-")
    add("62a",tri_or(h(4,"malefic"),dig(4,"debilitated")),"L- G-",(("property/residence","adverse"),))
    add("62b",named("Mars",4),"",(("property/residence","adverse"),))
    add("63a",named("Sun",4),"A-")
    add("63b",named("Rahu",4),"W- U-")
    add("64a",named("Rahu",10),"D+",(("travel/pilgrimage","neutral"),))
    add("64-65a",hs((9,10,11),"benefic"),"W+ D+ N+ SU+" if en else "K+ W+ D+ N+ SU+")
    # The sixth/ninth wording and own/exalted/benefic grouping differ.
    targets=(5,7,9) if en else (5,7,6)
    def supportive(hh):
        target=hsign(s,hh)
        return any_planet(chart,target,lambda p:
            tri_or(nature(chart,p,"benefic"),dignity(p,target,"exalted")) if en else
            tri_and(nature(chart,p,"benefic"),tri_or(own(chart,p,target),dignity(p,target,"exalted"))))
    add("65-66a",group((supportive(hh) for hh in targets),quantifier),"C+ S+ A+")
    # 66b: actual occupancy by natal house lords (grouped-English house growth reading), not a generic
    # conclusion that each house topic is a concrete event.
    for hh in (1,4,5,9,10,11):
        p=chart.lords[hsign(chart.lagna,hh)]
        ts=tuple((t,"favourable") for t in HOUSE_TOPICS[hh] if not t.startswith(("health/","body/")))
        add(f"66b.h{hh}",chart.positions[p]==s,extra=ts)
    trinal_lords={chart.lords[hsign(chart.lagna,h)] for h in (1,5,9)}
    add("67",any_planet(chart,s,lambda p:p in {"Jupiter","Venus"}|trinal_lords),"D+ W+ U+")
    add("68-69",any_planet(chart,hsign(s,4),lambda p:tri_or(p in trinal_lords,dignity(p,chart.positions[p],"exalted"))),"L+",(("vehicles","favourable"),("agriculture/livestock","favourable")))
    add("69.moon",named("Moon",4),"G+ W+")
    add("70.venus",named("Venus",4),"U+",(("arts/music","favourable"),))
    add("71.jupiter",named("Jupiter",4),extra=(("vehicles","favourable"),))
    # 71-72 needs a Yoga relation; no arbitrary combination in this layer.
    return tuple(out)


def boundary_flags(chart,sign,*,epoch):
    """51–52 supplied boundary snapshot; no mid-period extrapolation."""
    if epoch not in ("entry","end"):raise ValueError("explicit boundary required")
    s=_sign(sign)
    # No temporal duration assigned: phase is boundary, not entire period.
    a=all(chart.positions[p]==hsign(s,12) for p in ("Moon","Venus"))
    b=all(chart.positions[p]==hsign(s,2) for p in ("Moon","Venus"))
    return (_flag("BPHS.50.51",a,(s,),"A- W-",phase=epoch),
            _flag("BPHS.50.52",b,(s,),"A+",phase=epoch))


def antar_flags(chart,parent_sign,child_sign,*,witness,reference,aspect_policy,topic_basis,bav_count=None):
    """50.24,26–28,90–94: explicit child sign and relative reference.

    Natural friendship is an engineering comparator for the incomplete
    29–32 enemy-sign table. Optional raw BAV >4/<4 is a separately
    labeled threshold arm, not a number specified in 93 itself.
    """
    p,s=_sign(parent_sign),_sign(child_sign)
    if reference not in AD_REFERENCES or aspect_policy not in ASPECT_POLICIES or witness not in WITNESSES:
        raise ValueError("explicit AD policy required")
    if topic_basis not in ("placement_direction_sensitivity","raw_bav_majority_sensitivity"):
        raise ValueError("explicit 94 topic basis required")
    if bav_count is not None and (type(bav_count) is not int or not 0<=bav_count<=8):
        raise ValueError("invalid raw BAV count")
    ref=p if reference=="parent_sign" else chart.positions[chart.lords[p]]
    lord=chart.lords[s];ls=chart.positions[lord]
    def add(i,pred,codes="",extra=(),diagnostic_only=False):
        return _flag("BPHS.50."+i,pred,(p,s,ref),codes,extra,diagnostic_only=diagnostic_only)
    ex=tri_or(*(any_planet(chart,hsign(s,h),lambda q:dignity(q,chart.positions[q],"exalted")) for h in (1,5,9)))
    supported=tri_and(nature(chart,chart.lords[ls],"benefic"),aspect(chart,"Jupiter",ls,aspect_policy))
    lord_support=tri_or(own(chart,lord,ls),friendly(lord,chart.lords[ls]))
    sign_support=any_planet(chart,s,lambda q:tri_or(own(chart,q,s),friendly(q,lord)))
    adverse=tri_or((s-ref)%12+1 in (6,8,12),has_nature(chart,s,"malefic"),
                   any_planet(chart,s,lambda q:tri_or(dignity(q,s,"debilitated"),enemy(q,lord))),
                   enemy(lord,chart.lords[ls]))
    favourable=sign_support if witness=="grouped_english" else lord_support
    good94,bad94=(favourable,adverse) if topic_basis=="placement_direction_sensitivity" else (
        None if bav_count is None else bav_count>4,None if bav_count is None else bav_count<4)
    h=(s-ref)%12+1
    ts=tuple(t for t in HOUSE_TOPICS[h] if not t.startswith(("health/","body/")))
    return (
        add("24",all(chart.positions[q]==s for q in ("Sun","Mars","Rahu","Saturn")),"A- U-"),
        add("26-27",ex,"U+ A+ C+ W+"),
        add("28",supported,"W+ U+ C+"),
        add("91-92",favourable,"A+ W+"),
        add("92-93",adverse,"Q- U-"),
        add("94.good",good94,extra=tuple((t,"favourable") for t in ts)),
        add("94.bad",bad94,extra=tuple((t,"adverse") for t in ts)),
        add("93.bav_gt4_sensitivity",None if bav_count is None else bav_count>4,diagnostic_only=True),
        add("93.bav_lt4_sensitivity",None if bav_count is None else bav_count<4,diagnostic_only=True),
    )


@dataclass(frozen=True)
class Binding:
    path:tuple[int,...]
    sign:int
    start:Fraction
    end:Fraction
    definite:tuple[Flag,...]
    possible:tuple[Flag,...]
    phase_unbound:tuple[Flag,...]


def bind_period(period,flags,*,phase_policy):
    """Partition an exact full interval; no phase fractions without policy.

    Return disjoint slices; both polarities may coexist. Diagnostic flags
    never contribute topical exposure. Possible is a superset of definite.
    Entry/end flags always remain phase-unbound.
    """
    if not isinstance(period,Period) or period.end-period.start!=period.years or period.years<0:
        raise ValueError("valid exact period required")
    if phase_policy not in ("unbound","equal_halves_sensitivity"):
        raise ValueError("explicit phase policy required")
    if period.years==0:return ()
    flags=tuple(f for f in flags if not f.diagnostic_only and f.status!="inactive" and f.topics)
    unbound=tuple(f for f in flags if f.phase!="whole" and (phase_policy=="unbound" or f.phase not in ("early","late")))
    pieces=[(period.start,period.end,("whole",))]
    if phase_policy=="equal_halves_sensitivity":
        mid=(period.start+period.end)/2
        pieces=[(period.start,mid,("whole","early")),(mid,period.end,("whole","late"))]
    return tuple(Binding(period.path,period.sign,a,b,
        tuple(f for f in flags if f.phase in phases and f.status=="active"),
        tuple(f for f in flags if f.phase in phases and f.status in ("active","unresolved")),unbound)
        for a,b,phases in pieces)


def bind_cycle(schedule:Schedule,chart:Chart,*,family,phase_policy,**policies):
    """Bind one finite complete cycle; selected lord realization must match."""
    if not isinstance(schedule,Schedule) or lords_from_schedule(schedule)!=dict(chart.lords):
        raise ValueError("chart must use the schedule's selected lords")
    if len(schedule.periods)!=12 or {p.sign for p in schedule.periods}!=set(range(12)):
        raise ValueError("one complete sign cycle required")
    cursor=Fraction(0);out=[]
    for i,p in enumerate(schedule.periods):
        if p.path!=(i,) or p.start!=cursor or p.lord!=chart.lords[p.sign]:
            raise ValueError("period occurrence mismatch")
        if family=="bphs50":flags=main_flags(chart,p.sign,**policies)
        elif family=="jaimini_dwara":flags=jaimini_flags(chart,p.sign,**policies)
        elif family=="jaimini_general":flags=jaimini_general_flags(chart,p.sign,**policies)
        else:raise ValueError("unknown outcome family")
        out.extend(bind_period(p,flags,phase_policy=phase_policy))
        cursor=p.end
    return tuple(out)


def exact_topic_exposure(bindings,domain,*,direction=None):
    """Definite/possible exposure on the contiguous source-year axis.

    Counts each disjoint interval once; multiple clauses, duplicate
    coordinates and correlated witnesses are not independent matches.
    Unbound phases are intentionally excluded, not coded as an inverse
    outcome. Returns durations rather than empirical event probabilities.
    """
    if direction not in (None,"favourable","adverse","neutral"):
        raise ValueError("invalid direction")
    if not isinstance(domain,str) or not domain:raise ValueError("topic required")
    bindings=tuple(bindings)
    if not bindings:return Fraction(0),Fraction(0),Fraction(0)
    start=cursor=bindings[0].start
    lower=upper=Fraction(0)
    for b in bindings:
        if b.start!=cursor or b.end<=b.start or not set(b.definite)<=set(b.possible):
            raise ValueError("invalid disjoint binding partition")
        cursor=b.end
        for k,rows in enumerate((b.definite,b.possible)):
            if any(t.domain==domain and (direction is None or t.direction==direction)
                   for r in rows for t in r.topics):
                if k==0:lower+=b.end-b.start
                else:upper+=b.end-b.start
    return lower,upper,cursor-start
