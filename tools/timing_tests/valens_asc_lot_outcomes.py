"""Valens IV.19, IV.25: selected Ascendant and Lot local outcome clauses.

Distinct source actors; no invented planetary period length for a Lot or ASC.
The general chart/context caveat of IV.17 remains unresolved.
"""
from dataclasses import dataclass
from math import isfinite
from collections.abc import Mapping

from .valens_transmission_outcomes import ACTORS

@dataclass(frozen=True)
class LocalClause:
    endpoint: str
    polarity: str
    # Disjunction of conjunctions of three-valued predicates.
    alternatives: tuple[tuple[str,...],...] = ((),)
    note: str = ""

def C(endpoint, polarity, *alternatives, note=""):
    return LocalClause(endpoint, polarity, alternatives or ((),), note)

# IV.19, Riley printed p.86. Reverse direction explicitly authorized at
# conclusion of section; context must still be evaluated for actual roles.
ASC={
    "Saturn": (C("livelihood_instability","adverse"), C("disruptive_period","adverse",note="Especially emphasized for night births.")),
    "Mars": (C("livelihood_instability","adverse"), C("disruptive_period","adverse",note="Especially emphasized for day births.")),
    "Jupiter": (C("career_advancement","favorable"), C("financial_gain","favorable"),
                C("help_from_authority","favorable"), C("crisis_relief","favorable")),
    "Venus": (C("relationship_association","favorable"), C("financial_purchase","neutral"),
              C("crisis_relief","favorable")),
    "Sun": (C("help_from_authority","favorable"), C("career_success","favorable"),
            C("career_advancement","favorable",("established_high_rank",))),
    "Moon": (C("help_from_women","favorable"), C("new_activity","favorable"),
             C("successful_travel","favorable"), C("prosperity_abroad","favorable",("benefic_aspect",),
               note="Especially qualifier; this is the bounded favorable setting."),
             C("travel_difficulty","adverse",("malefic_aspect",)),
             C("disruptive_period","adverse",("malefic_aspect",))),
    "Mercury": (C("career_success","favorable"), C("financial_gain","favorable"),
                C("legal_penalty","adverse",("malefic_harms_transmission",))),
}

# IV.25, Riley printed p.90. Lots are either giving or receiving; the
# counterparty is not specified by this general topical passage.
GOOD=("operative_place","benefic_conjunction_or_aspect")
GOOD_ASPECT=("operative_place","benefic_aspect")
BAD_F=(("precedes_angle",),("malefic_aspect",))
LOTS={
    "Fortune": (
        C("career_advancement","favorable",GOOD), C("employment","favorable",GOOD),
        C("career_success","favorable",GOOD), C("inheritance_gain","favorable",GOOD),
        C("lower_employment_or_rank","adverse",*BAD_F), C("unstable_accomplishment","adverse",*BAD_F),
        C("legal_dispute","adverse",*BAD_F)),
    "Daimon": (
        C("desired_opportunity","favorable",GOOD_ASPECT), C("successful_plans","favorable",GOOD_ASPECT),
        C("help_from_friends","favorable",GOOD_ASPECT), C("career_advancement","favorable",GOOD_ASPECT),
        C("unstable_fortunes","adverse",("unfavorable_configuration","malefic_aspect")),
        C("thwarted_plans","adverse",("unfavorable_configuration","malefic_aspect"))),
    "Love": (
        C("education_or_artistic_training","favorable",GOOD),
        C("intimate_relationship","favorable",GOOD),
        C("relationship_intimacy","neutral",("venus_conjunction_or_aspect",)),
        C("legal_penalty","adverse",("malefic_conjunction_or_aspect",)),
        C("desire_related_disturbance","adverse",("malefic_conjunction_or_aspect",))),
    "Necessity": (
        C("family_ties","favorable",GOOD), C("association_with_authority","favorable",GOOD),
        C("legal_dispute","adverse",("malefic_conjunction",)),
        C("financial_expense","adverse",("malefic_conjunction",)),
        C("thwarted_plans","adverse",("malefic_conjunction",)),
        C("legal_penalty","adverse",("afflicted_configuration",))),
}
CONDITIONS=frozenset(k for registry in (ASC,LOTS) for rows in registry.values()
                     for c in rows for alt in c.alternatives for k in alt) | {"day_birth"}

def _evaluate(rows, context):
    if not isinstance(context,Mapping) or not set(context)<=CONDITIONS or any(
        v is not None and type(v) is not bool for v in context.values()):
        raise ValueError("named three-valued context required")
    def status(clause):
        groups=[]
        for alt in clause.alternatives:
            values=[context.get(key) for key in alt]
            groups.append(False if False in values else None if None in values else True)
        return "local_match" if True in groups else "unknown" if None in groups else "not_matched"
    return tuple((c,status(c)) for c in rows)

def inspect_ascendant(transmitter,receiver,context):
    if transmitter=="ASC" and receiver in ACTORS:
        planet=receiver
    elif receiver=="ASC" and transmitter in ACTORS:
        planet=transmitter
    else:
        raise ValueError("one ASC and one classical planet required")
    rows=_evaluate(ASC[planet],context)
    day=context.get("day_birth")
    # Source's especially emphasis is not a necessary condition for adversity.
    emphasized=None if planet not in ("Saturn","Mars") or day is None else (
        not day if planet=="Saturn" else day)
    return {"source":"IV.19 p86","transmitter":transmitter,"receiver":receiver,
            "sect_emphasis":emphasized,"global_context_resolved":False,"rows":rows}

def inspect_lot(lot,role,context):
    if lot not in LOTS or role not in ("transmitter","receiver"):
        raise ValueError("named Lot and explicit transmission role required")
    return {"source":"IV.25 p90","lot":lot,"role":role,"counterparty":None,
            "global_context_resolved":False,"rows":_evaluate(LOTS[lot],context)}

def love_necessity(asc,fortune,daimon,*,day_birth):
    """Directed arcs in Riley IV.25 marginal notes 17–18 (not body text).

    Explicit normalized longitudes; no decision here on alternative Lots
    or natal sect calculation.
    """
    if type(day_birth) is not bool or any(not isfinite(x) or not 0<=x<360
                                         for x in (asc,fortune,daimon)):
        raise ValueError("normalized chart longitudes and explicit sect required")
    delta=(daimon-fortune) if day_birth else (fortune-daimon)
    return {"Love":(asc+delta)%360,"Necessity":(asc-delta)%360}
