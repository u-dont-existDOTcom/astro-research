"""Jaimini/Parashara sign-period arithmetic, explicit source choices.

No individual interpretation or event scoring. One finite sign cycle;
no automatic lifetime cutoff, second-round complement or recirculation.
Unresolved co-lord choices are retained, not chosen by event fit.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from typing import Mapping

from bphs_planetary_friendship import PLANETS, SIGN_LORDS, EXALTATION
from bphs_kalachakra_source import _fraction

BODIES=PLANETS+("Rahu","Ketu")
CO_LORDS={7:("Mars","Ketu"),10:("Saturn","Rahu")}
ODD_FOOTED=frozenset((0,1,2,6,7,8))
PARITIES=("odd_footed","ordinal_odd")
DURATION_READINGS=("exclusive","inclusive")
MODALITY_ORDERS=("dual_strongest","movable_strongest")
CO_LORD_ORDERS=("exaltation_first","exaltation_after_strength","no_exaltation_test","rao_support_then_exaltation")
EXALTATION_ADJUSTMENTS=("none","literal","clamp_1_12")
NODE_DIGNITIES=("classical_only","nodes_unresolved")
SAME_SIGN_POLICIES=("adjust_chosen_lord","fixed_twelve")
CLOCKS={"savana_360":Fraction(360),"julian_365.25":Fraction(1461,4)}
SUBPERIOD_SHAPES=("straight","modality")
STHIRA_YEARS=(7,8,9)


def _sign(s):
    if type(s) is not int or not 0<=s<12:raise ValueError("sign index must be 0..11")
    return s


def _chart(positions:Mapping[str,int]):
    if set(positions)!=set(BODIES):raise ValueError("seven classical planets and both nodes required")
    for s in positions.values():_sign(s)
    if (positions["Rahu"]-positions["Ketu"])%12!=6:
        raise ValueError("nodes must occupy opposite signs")
    return dict(positions)


def direction(sign:int,parity:str)->int:
    _sign(sign)
    if parity not in PARITIES:raise ValueError("explicit parity required")
    return 1 if (sign in ODD_FOOTED if parity=="odd_footed" else sign%2==0) else -1


def sign_sequence(start:int,*,direction_:int,shape:str="straight"):
    _sign(start)
    if type(direction_) is not int or direction_ not in (-1,1):raise ValueError("invalid direction")
    if shape not in SUBPERIOD_SHAPES:raise ValueError("invalid shape")
    if shape=="straight" or start%3==0:
        offsets=tuple(range(12))
    elif start%3==1:
        # Sixth inclusive = five steps. Five is coprime to twelve.
        offsets=tuple(5*i for i in range(12))
    else:
        # Angular groups anchored at 1, 5, 9; not simple +4 order.
        offsets=tuple(a+b for a in (0,4,8) for b in (0,3,6,9))
    return tuple((start+direction_*i)%12 for i in offsets)


def chara_sequence(lagna:int,*,parity:str):
    return sign_sequence(lagna,direction_=direction((_sign(lagna)+8)%12,parity))


def count_years(sign:int,destination:int,*,parity:str,reading:str)->int:
    _sign(sign);_sign(destination)
    if reading not in DURATION_READINGS:raise ValueError("explicit counting reading required")
    d=(destination-sign)*direction(sign,parity)%12
    return 12 if d==0 else d+int(reading=="inclusive")


def rasi_aspects(a:int,b:int)->bool:
    """Movable/fixed cross aspects exclude adjacency; dual aspects dual."""
    _sign(a);_sign(b)
    if a==b:return False
    if a%3==b%3==2:return True
    return {a%3,b%3}=={0,1} and (a-b)%12 not in (1,11)


@dataclass(frozen=True)
class Rules:
    sequence_parity:str
    count_parity:str
    count_reading:str
    modality_order:str
    co_lord_order:str
    adjustment:str
    node_dignity:str
    same_sign_policy:str
    lordship:str="dual"
    adjustment_basis:str="chosen_lord"

    def __post_init__(self):
        for value,choices in ((self.sequence_parity,PARITIES),(self.count_parity,PARITIES),
             (self.count_reading,DURATION_READINGS),(self.modality_order,MODALITY_ORDERS),
             (self.co_lord_order,CO_LORD_ORDERS),(self.adjustment,EXALTATION_ADJUSTMENTS),
             (self.node_dignity,NODE_DIGNITIES),(self.same_sign_policy,SAME_SIGN_POLICIES),
             (self.lordship,("dual","classical_only")),
             (self.adjustment_basis,("chosen_lord","timed_sign_occupants"))):
            if value not in choices:raise ValueError("unknown rule choice")


@dataclass(frozen=True)
class Duration:
    sign:int
    lord:str
    lord_sign:int
    base_years:int
    years:int
    decision:str
    dignity:str


def _dignities(lord,s,rules):
    if lord in EXALTATION:
        return ("exalted",) if s==EXALTATION[lord] else ("debilitated",) if s==(EXALTATION[lord]+6)%12 else ("ordinary",)
    # A classical-only rule explicitly leaves nodes unadjusted; another
    # arm retains unresolved possibilities instead of inventing node signs.
    return ("ordinary",) if rules.node_dignity=="classical_only" else ("ordinary","exalted","debilitated")


def _strength_key(lord,sign,positions,rules,dignity):
    s=positions[lord]
    companions=sum(p!=lord and t==s for p,t in positions.items())
    modal=s%3 if rules.modality_order=="dual_strongest" else 2-s%3
    years=count_years(sign,s,parity=rules.count_parity,reading=rules.count_reading)
    exalted=int(dignity=="exalted")
    if rules.co_lord_order=="rao_support_then_exaltation":
        # Rao p.174 counts three *roles*, even when two share a planet.
        # Classical dispositor is a declared bounded choice for dual signs.
        support=sum(positions[p]==s or rasi_aspects(positions[p],s)
                    for p in ("Jupiter","Mercury",SIGN_LORDS[s]))
        return (companions,support,exalted,modal,years)
    if rules.co_lord_order=="exaltation_first":
        return (exalted,companions,modal,years)
    if rules.co_lord_order=="exaltation_after_strength":
        return (companions,modal,exalted,years)
    return (companions,modal,years)


def _dur(sign,lord,positions,rules,dignity,decision,*,both_home=False):
    s=positions[lord]
    base=count_years(sign,s,parity=rules.count_parity,reading=rules.count_reading)
    delta={"ordinary":0,"exalted":1,"debilitated":-1}[dignity]
    if rules.adjustment_basis=="timed_sign_occupants":
        # Venkatesha alternative: dignity of a planet in the timed sign.
        # Multiple exalted/debilitated classical planets count once per
        # category. Node dignity is not inferred by this occupant arm.
        has_ex=any(positions[p]==sign==EXALTATION[p] for p in PLANETS)
        has_deb=any(positions[p]==sign==(EXALTATION[p]+6)%12 for p in PLANETS)
        delta=int(has_ex)-int(has_deb)
    years=base if (rules.adjustment=="none" or both_home or
                    (s==sign and rules.same_sign_policy=="fixed_twelve")) else base+delta
    if rules.adjustment=="clamp_1_12":years=min(12,max(1,years))
    return Duration(sign,lord,s,base,years,decision,dignity)


def duration_options(sign:int,positions:Mapping[str,int],rules:Rules)->tuple[Duration,...]:
    """1.1.28/46.155–166: retain ties and explicit uncertain dignity arms."""
    _sign(sign);p=_chart(positions)
    if not isinstance(rules,Rules):raise ValueError("explicit rules required")
    lords=CO_LORDS.get(sign,(SIGN_LORDS[sign],)) if rules.lordship=="dual" else (SIGN_LORDS[sign],)
    if len(lords)==1:
        l=lords[0]
        return tuple(_dur(sign,l,p,rules,d,"single_lord") for d in _dignities(l,p[l],rules))
    a,b=lords
    ha,hb=p[a]==sign,p[b]==sign
    if ha and hb:
        return tuple(_dur(sign,l,p,rules,d,"both_home",both_home=True)
                     for l in lords for d in _dignities(l,p[l],rules))
    if ha!=hb:
        l=b if ha else a
        return tuple(_dur(sign,l,p,rules,d,"other_lord_outside") for d in _dignities(l,p[l],rules))
    # Co-location outside produces the same base period; retain distinct
    # lord/adjustment identities if the witnesses imply different effects.
    if p[a]==p[b]:
        return tuple(_dur(sign,l,p,rules,d,"both_same_external_sign")
                     for l in lords for d in _dignities(l,p[l],rules))
    out=[]
    for da,db in product(_dignities(a,p[a],rules),_dignities(b,p[b],rules)):
        ka=_strength_key(a,sign,p,rules,da);kb=_strength_key(b,sign,p,rules,db)
        if ka>=kb:out.append(_dur(sign,a,p,rules,da,"hierarchy_tie" if ka==kb else "hierarchy"))
        if kb>=ka:out.append(_dur(sign,b,p,rules,db,"hierarchy_tie" if ka==kb else "hierarchy"))
    return tuple(dict.fromkeys(out))


@dataclass(frozen=True)
class Period:
    path:tuple[int,...]
    sign:int
    start:Fraction
    end:Fraction
    years:Fraction
    lord:str|None=None

    @property
    def zero_duration(self):return self.start==self.end


@dataclass(frozen=True)
class Schedule:
    rules:Rules
    periods:tuple[Period,...]
    durations:tuple[Duration,...] # zodiac sign order, not traversal order


def chara_schedules(lagna:int,positions:Mapping[str,int],rules:Rules):
    order=chara_sequence(lagna,parity=rules.sequence_parity)
    p=_chart(positions)
    choices=[duration_options(s,p,rules) for s in range(12)]
    for durations in product(*choices):
        cursor=Fraction(0);periods=[]
        for i,s in enumerate(order):
            d=durations[s];width=Fraction(d.years)
            periods.append(Period((i,),s,cursor,cursor+width,width,d.lord))
            cursor+=width
        yield Schedule(rules,tuple(periods),durations)


def static_sign_strength(sign:int,positions:Mapping[str,int],*,modality_order:str,policy:str="occupancy_modality"):
    """Declared limited comparator; not the whole historical Bala hierarchy."""
    _sign(sign);p=_chart(positions)
    if modality_order not in MODALITY_ORDERS:raise ValueError("modality order required")
    base=(sum(t==sign for t in p.values()),
          sign%3 if modality_order=="dual_strongest" else 2-sign%3)
    if policy=="occupancy_modality":return base
    if policy!="venkatesha_classical_owner_override":
        raise ValueError("explicit strength policy required")
    # 1.1.28: own lord overrides other occupants; a vacant sign with
    # exalted lord overrides a populated sign lacking its own lord.
    owner=SIGN_LORDS[sign]
    return (int(p[owner]==sign),int(p[owner]==EXALTATION[owner]),*base)


def strongest_signs(signs,positions,*,modality_order,policy="occupancy_modality"):
    ss=tuple(dict.fromkeys(signs))
    if not ss:raise ValueError("no candidates")
    keys={s:static_sign_strength(s,positions,modality_order=modality_order,policy=policy) for s in ss}
    best=max(keys.values())
    return tuple(s for s in ss if keys[s]==best)


def sign_family_periods(family,lagna,*,seed,parity,durations=None,brahma_sign=None,positions=None):
    """Separate BPHS 46.168–184 arithmetic; explicit eligibility/seed.

    Sthira uses a caller-supplied Brahma sign, not a claimed Brahma selector.
    Trikona/Yogardha seeds must be among the allowed positions; selection
    by a caller-supplied strength policy is recorded separately.
    """
    _sign(lagna);_sign(seed)
    if family=="sthira":
        if seed!=_sign(brahma_sign):raise ValueError("Brahma sign required")
        weights=tuple(Fraction(STHIRA_YEARS[s%3]) for s in range(12))
    elif family in ("yogardha","trikona"):
        allowed={(lagna+d)%12 for d in ((0,6) if family=="yogardha" else (0,4,8))}
        if seed not in allowed:raise ValueError("seed outside source set")
        if durations is None or len(durations)!=12:raise ValueError("twelve Chara weights required")
        weights=tuple(_fraction(w,"duration") for w in durations)
        if any(w<0 for w in weights):raise ValueError("negative weight")
        if family=="yogardha":weights=tuple((w+STHIRA_YEARS[s%3])/2 for s,w in enumerate(weights))
    else:raise ValueError("unknown family")
    order=sign_sequence(seed,direction_=direction(seed,parity))
    cursor=Fraction(0);out=[]
    for i,s in enumerate(order):
        w=weights[s];out.append(Period((i,),s,cursor,cursor+w,w));cursor+=w
    return tuple(out)


def bphs_antar_orders(parent_sign,positions,*,strength_modality,parity,reference,shape,strength_policy="occupancy_modality"):
    """51.6–9: stronger 1/7 seed. Direction reference is a separate reading."""
    _sign(parent_sign)
    if reference not in ("selected_seed","parent_sign"):raise ValueError("explicit reference required")
    for seed in strongest_signs((parent_sign,(parent_sign+6)%12),positions,modality_order=strength_modality,policy=strength_policy):
        # The two antipodes have equal modality and simple ordinal parity.
        ref=seed if reference=="selected_seed" else parent_sign
        yield seed,sign_sequence(seed,direction_=direction(ref,parity),shape=shape)


def proportional_weights(parent_years,weights,*,policy):
    """1.1.34 proportional interpretation vs literal denominator diagnostic."""
    p=_fraction(parent_years,"parent years")
    if p<0 or len(weights)!=12:raise ValueError("invalid parent or weights")
    ws=tuple(_fraction(w,"weight") for w in weights)
    if any(w<0 for w in ws):raise ValueError("invalid weights")
    if policy=="equal_twelfths":return (p/12,)*12
    if sum(ws)<=0:raise ValueError("zero proportional denominator")
    if policy=="normalized_proportional":return tuple(p*w/sum(ws) for w in ws)
    if policy=="fixed_144_diagnostic":return tuple(p*w/144 for w in ws)
    raise ValueError("explicit subperiod policy required")


def subperiods(parent:Period,order,weights,*,policy):
    order=tuple(order)
    if len(order)!=12 or any(type(s) is not int for s in order) or set(order)!=set(range(12)):raise ValueError("order must be permutation")
    if parent.end-parent.start!=parent.years or parent.years<0:raise ValueError("invalid parent")
    if policy=="fixed_144_diagnostic":raise ValueError("fixed denominator is diagnostic, not a full partition")
    ws=proportional_weights(parent.years,weights,policy=policy)
    cursor=parent.start;out=[]
    for i,s in enumerate(order):
        w=ws[s]
        out.append(Period(parent.path+(i,),s,cursor,cursor+w,w))
        cursor+=w
    if cursor!=parent.end:raise AssertionError("subperiod partition error")
    return tuple(out)


def rao_antar_order(lagna,parent_sign,*,origin,orientation):
    """Translation 1.1.34: right/left from Lagna; chart convention explicit.

    Translation does not uniquely specify seed or chart-page orientation.
    The two origins/directions here are engineering sensitivities, not a
    claim that the translation states all four choices.
    """
    _sign(lagna);_sign(parent_sign)
    if origin not in ("lagna","parent") or orientation not in ("odd_forward","odd_reverse"):
        raise ValueError("explicit orientation and origin required")
    d=direction(lagna,"ordinal_odd")*(1 if orientation=="odd_forward" else -1)
    return sign_sequence(lagna if origin=="lagna" else parent_sign,direction_=d)


def project_days(periods,*,clock):
    if clock not in CLOCKS:raise ValueError("explicit year clock required")
    return tuple((p.path,p.sign,p.start*CLOCKS[clock],p.end*CLOCKS[clock]) for p in periods)


def narayana_sequence(seed:int, positions:Mapping[str,int], *, exception_policy:str):
    """Rao ch.18: trines-first dual progression, separate from BPHS 51.

    Caller supplies the selected seed. Neither text nor this bounded
    adapter settles simultaneous Saturn and Ketu; retain both alternatives.
    """
    _sign(seed);p=_chart(positions)
    if exception_policy not in ("normal_only","rao_exceptions"):
        raise ValueError("explicit exception policy required")
    d=direction((seed+8)%12,"odd_footed")
    def sequence(d):
        if seed%3!=2:return sign_sequence(seed,direction_=d,shape="modality")
        offsets=(a+b for a in (0,9,6,3) for b in (0,4,8))
        return tuple((seed+d*i)%12 for i in offsets)
    if exception_policy=="normal_only" or (p["Saturn"]!=seed and p["Ketu"]!=seed):
        return (("normal",sequence(d)),)
    out=[]
    if p["Saturn"]==seed:
        out.append(("saturn",sign_sequence(seed,direction_=1)))
    if p["Ketu"]==seed:
        out.append(("ketu",sequence(-d)))
    return tuple(out)


def narayana_schedules(lagna,positions,rules,*,seed,exception_policy):
    """Rao sequence with declared duration arm; no invented seed strength."""
    _sign(lagna);_sign(seed)
    if seed not in (lagna,(lagna+6)%12):
        raise ValueError("seed must be Lagna or seventh")
    for schedule in chara_schedules(lagna,positions,rules):
        for reading,order in narayana_sequence(seed,positions,exception_policy=exception_policy):
            cursor=Fraction(0);periods=[]
            for i,s in enumerate(order):
                d=schedule.durations[s];w=Fraction(d.years)
                periods.append(Period((i,),s,cursor,cursor+w,w,d.lord))
                cursor+=w
            yield reading,Schedule(rules,tuple(periods),schedule.durations)


def narayana_antar_orders(parent_sign,positions,rules,*,selected_seed,exception_policy):
    """Rao 18.3: seed lord's natal sign, ordinary sign parity, equal lengths.

    The caller declares the stronger seed. The exception is evaluated
    at that seed (not the lord's location), as in the worked example.
    """
    _sign(parent_sign);_sign(selected_seed);p=_chart(positions)
    if selected_seed not in (parent_sign,(parent_sign+6)%12):
        raise ValueError("seed must be parent or seventh")
    if exception_policy not in ("normal_only","rao_exceptions"):
        raise ValueError("explicit exception policy required")
    out=[]
    for opt in duration_options(selected_seed,p,rules):
        start=opt.lord_sign;d=direction(start,"ordinal_odd")
        choices=[]
        if exception_policy=="rao_exceptions":
            if p["Saturn"]==selected_seed:choices.append(("saturn",1))
            if p["Ketu"]==selected_seed:choices.append(("ketu",-d))
        if not choices:choices=[("normal",d)]
        for reading,d in choices:
            out.append((opt.lord,reading,sign_sequence(start,direction_=d)))
    return tuple(dict.fromkeys(out))


def narayana_second_cycle(schedule:Schedule):
    """Rao 18.2.2, repeated order with 12-first years.

    A literal first-period duration above twelve makes this complement
    unavailable, not negative or silently clipped. Not a lifespan rule.
    """
    if not isinstance(schedule,Schedule) or len(schedule.periods)!=12:
        raise ValueError("first complete twelve-sign schedule required")
    cursor=schedule.periods[-1].end;result=[]
    for i,p in enumerate(schedule.periods):
        w=12-p.years
        if w<0:raise ValueError("negative second-cycle complement; incompatible literal arm")
        result.append(Period((12+i,),p.sign,cursor,cursor+w,w,p.lord))
        cursor+=w
    if cursor!=144:raise ValueError("inconsistent first cycle")
    return tuple(result)
