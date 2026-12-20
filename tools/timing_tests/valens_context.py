"""Bounded natal geometry for Valens clause queries, no universal verdict.

III.2 degree sectors and explicit whole-sign aspect sensitivity. Other
general and time-varying IV.17 qualifications remain unknown.
"""
from math import floor,isfinite
from .valens_transmission_outcomes import ACTORS,CONDITIONS,inspect_transmission
from .valens_asc_lot_outcomes import CONDITIONS as AL_CONDITIONS,inspect_ascendant,inspect_lot

SECTOR_MODES=("binary_first_third","graded_thirds")
ASPECT_STEPS=frozenset((2,3,4,6,8,9,10))

def _lon(x):
    x=float(x)
    if not isfinite(x) or not 0<=x<360:raise ValueError("normalized longitude required")
    return x

def operative_sector(point,asc,mc,*,mode):
    """III.2: ASC→IC and MC→ASC arcs, reflected at opposition.

    Half-open sectors are an explicit implementation convention. In
    the second reading distinguish middle/average and final/inoperative.
    """
    point,asc,mc=map(_lon,(point,asc,mc))
    if mode not in SECTOR_MODES:raise ValueError("explicit sector mode required")
    mc_to_asc=(asc-mc)%360
    if not 0<mc_to_asc<180:raise ValueError("normal nondegenerate ordered angles required")
    x=(point-mc)%180
    if x<mc_to_asc:start=0.;length=mc_to_asc
    else:start=mc_to_asc;length=180-mc_to_asc
    third=min(2,floor(3*(x-start)/length))
    if third==0:return "operative"
    if third==1 and mode=="graded_thirds":return "average"
    return "inoperative"

def whole_sign_contact(actor,target):
    step=(floor(_lon(actor)/30)-floor(_lon(target)/30))%12
    if step==0:return "conjunction"
    if step in ASPECT_STEPS:return "aspect"
    return "aversion"

def _tri_or(a,b):
    if True in (a,b):return True
    if None in (a,b):return None
    return False

def _tri_and(a,b):
    if False in (a,b):return False
    if None in (a,b):return None
    return True

def natal_context(positions,*,day_birth,asc,mc,point,sector_mode,point_actor=None):
    """Calculate only explicit geometry; point may be a planet, ASC or Lot.

    Self-contact is excluded when point_actor is named. Whole-sign
    conjunction is co-presence, not precise degree conjunction.
    """
    if type(day_birth) is not bool or set(positions)!=set(ACTORS) or point_actor not in (*ACTORS,None):
        raise ValueError("seven planets, sect and explicit actor required")
    p={k:_lon(v) for k,v in positions.items()}
    point=_lon(point);asc=_lon(asc);mc=_lon(mc)
    if point_actor is not None and p[point_actor]!=point:raise ValueError("actor/point mismatch")
    contacts={k:whole_sign_contact(v,point) for k,v in p.items() if k!=point_actor}
    def has(group,allowed):return any(contacts.get(k) in allowed for k in group)
    b=("Jupiter","Venus");m=("Saturn","Mars")
    aspect={"aspect"};co={"conjunction"};either=aspect|co
    phase=(p["Moon"]-p["Sun"])%360
    sect=operative_sector(point,asc,mc,mode=sector_mode)
    return {"day_birth":day_birth,"night_birth":not day_birth,
            "waning_or_approaching_new":None if phase in (0,180) else phase>180,
            "benefic_aspect":has(b,aspect),"benefic_conjunction_or_aspect":has(b,either),
            "malefic_aspect":has(m,aspect),"malefic_conjunction":has(m,co),
            "malefic_conjunction_or_aspect":has(m,either),
            "venus_conjunction_or_aspect":has(("Venus",),either),
            "operative_place":sect=="operative","sector_category":sect,
            "contacts":contacts}

def inspect_planetary_context(positions,transmitter,receiver,*,day_birth,asc,mc,sector_mode,scope):
    """Named transmitter/receiver/either/both geometry hypotheses.

    Do not transfer 'harm', 'affliction', 'fit', life history or transit
    predicates from generic aspects. Scope alternatives remain separate.
    """
    if scope not in ("transmitter","receiver","either","both"):raise ValueError("explicit scope required")
    if transmitter not in ACTORS or receiver not in ACTORS:raise ValueError("classical actors required")
    a=natal_context(positions,day_birth=day_birth,asc=asc,mc=mc,point=positions[transmitter],
                    point_actor=transmitter,sector_mode=sector_mode)
    b=natal_context(positions,day_birth=day_birth,asc=asc,mc=mc,point=positions[receiver],
                    point_actor=receiver,sector_mode=sector_mode)
    context={}
    for k in CONDITIONS & a.keys() & b.keys():
        context[k]=a[k] if scope=="transmitter" else b[k] if scope=="receiver" else (
                     _tri_or(a[k],b[k]) if scope=="either" else _tri_and(a[k],b[k]))
    step=(floor(_lon(positions[transmitter])/30)-floor(_lon(positions[receiver])/30))%12
    context["pair_square_or_opposition"]=step in (3,6,9)
    # Specific source term "operative places" is a pair condition.
    context["operative_places"]=a["operative_place"] and b["operative_place"]
    result=inspect_transmission(transmitter,receiver,context)
    return {"scope":scope,"sector_mode":sector_mode,"geometry":"whole_sign_contact",
            "context":context,"inspection":result}

def inspect_lot_context(positions,lot,role,longitude,*,day_birth,asc,mc,sector_mode):
    g=natal_context(positions,day_birth=day_birth,asc=asc,mc=mc,point=longitude,sector_mode=sector_mode)
    context={k:g[k] for k in AL_CONDITIONS & g.keys()}
    # "Precedes angle" has a separate historical meaning; never equate
    # this general clause with the degree-sector last third automatically.
    return {"context":context,"sector_category":g["sector_category"],
            "inspection":inspect_lot(lot,role,context)}

def period_transmissions(state,*,previous_state=None):
    """Distinct proposed source-actor bindings, not a chosen universal layer.

    Never derive a self-transmission from a single Critodemus period
    duplicated into a state adapter; distinct nested periods may share
    a ruler and yield a legitimate candidate self-pair.
    """
    from .valens_time_lords import State
    if not isinstance(state,State) or (previous_state is not None and not isinstance(previous_state,State)):
        raise ValueError("clock State evidence required")
    layers={}
    for name,a,b in (("major_to_month",state.major,state.month),
                     ("major_to_sub",state.major,state.sub),
                     ("month_to_sub",state.month,state.sub),
                     ("cycle_to_sub",state.cycle,state.sub)):
        if a is None or b is None or a==b:continue
        if a.start<=b.start and b.end<=a.end:layers[name]=(a.ruler,b.ruler)
        else:raise ValueError("non-nested named clock periods")
    if previous_state is not None:
        if previous_state.sub.end!=state.sub.start:raise ValueError("adjacent previous subperiod required")
        layers["previous_sub_to_current"]=(previous_state.sub.ruler,state.sub.ruler)
    return layers

def inspect_state_context(positions,state,*,day_birth,asc,mc,sector_mode,scope,previous_state=None):
    """Map each hypothesized actor binding to its separate local clauses."""
    return {layer:inspect_planetary_context(positions,a,b,day_birth=day_birth,asc=asc,mc=mc,
                        sector_mode=sector_mode,scope=scope)
            for layer,(a,b) in period_transmissions(state,previous_state=previous_state).items()}

def inspect_ascendant_context(positions,transmitter,receiver,*,day_birth,asc,mc,sector_mode,scope):
    if scope not in ("ASC","planet","either","both"):raise ValueError("explicit ASC scope required")
    if transmitter=="ASC" and receiver in ACTORS:planet=receiver
    elif receiver=="ASC" and transmitter in ACTORS:planet=transmitter
    else:raise ValueError("one ASC and one planet required")
    a=natal_context(positions,day_birth=day_birth,asc=asc,mc=mc,point=asc,sector_mode=sector_mode)
    b=natal_context(positions,day_birth=day_birth,asc=asc,mc=mc,point=positions[planet],
                    point_actor=planet,sector_mode=sector_mode)
    context={k:a[k] if scope=="ASC" else b[k] if scope=="planet" else
             _tri_or(a[k],b[k]) if scope=="either" else _tri_and(a[k],b[k])
             for k in AL_CONDITIONS & a.keys() & b.keys()}
    return {"scope":scope,"context":context,"inspection":inspect_ascendant(transmitter,receiver,context)}
