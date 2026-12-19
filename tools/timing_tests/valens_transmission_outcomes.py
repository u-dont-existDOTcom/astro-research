"""Bounded Valens IV.17-18 luminary transmission clauses.

Actor order, selected domains and condition scope retained. Clauses are
editorial paraphrases/operational codes, not a complete ancient judgment.
No health, death, lifespan, severity or modern life directive is inferred.
"""
from __future__ import annotations
from dataclasses import dataclass
from collections.abc import Mapping

@dataclass(frozen=True)
class Clause:
    transmitter: str
    receiver: str
    source: str
    endpoint: str
    polarity: str
    conditions: tuple[str,...]=()
    note: str=""


def _row(a,b,source,*items):
    return tuple(Clause(a,b,source,*item) for item in items)

# Named conditions intentionally require external binding. "No gates" means
# local clause has no narrower condition; IV.17 general context still applies.
CLAUSES=(
    *_row("Sun","Saturn","IV.17 pp84-85",
          ("employment_setback","adverse"),("livelihood_instability","adverse"),
          ("authority_conflict","adverse"),
          ("legal_penalty","adverse",("unfavorable_configuration",))),
    *_row("Sun","Jupiter","IV.17 p85",
          ("career_advancement","favorable"),("financial_gain","favorable"),
          ("marriage","favorable",("unmarried",)),
          ("child_conception","favorable"),
          ("father_status_advancement","favorable",("father_living",))),
    *_row("Sun","Mars","IV.17 p85",
          ("authority_conflict","adverse"),("financial_expense","adverse"),
          ("legal_penalty","adverse"),
          ("career_success","favorable",("uncertain_effective_period_reading",),
           "Riley marks uncertainty about the effective period; not an unconditional success rule.")),
    *_row("Sun","Venus","IV.17 p85",
          ("friendship_alliance","favorable"),("marriage","favorable"),
          ("childbirth","favorable"),("financial_gain","favorable"),
          ("career_advancement","favorable",("established_high_rank",))),
    *_row("Sun","Mercury","IV.17 p85",
          ("career_success","favorable"),("exchange_giving_receiving","neutral"),
          ("legal_penalty","adverse",("malefic_beholds_transmission",)),
          ("financial_expense","adverse",("malefic_beholds_transmission",))),
    *_row("Sun","Moon","IV.17 p85",
          ("financial_gain","favorable"),("marriage","favorable"),
          ("friendship_alliance","favorable"),("birth_event","favorable"),
          ("benefit_from_abroad","favorable")),
    *_row("Sun","Sun","IV.17 p85",
          ("career_success","favorable",("favorable_configuration",)),
          ("career_advancement","favorable",("benefic_conjunction_or_aspect",)),
          ("interpersonal_conflict","adverse",("night_birth",)),
          ("livelihood_instability","adverse",("malefic_conjunction_or_aspect",)),
          ("career_setback","adverse",("malefic_conjunction_or_aspect",))),
    *_row("Moon","Moon","IV.18 p85",
          ("authority_conflict","adverse"),("legal_dispute","adverse"),
          ("livelihood_instability","adverse"),("family_conflict","adverse"),
          ("crisis_relief","favorable",("benefic_transit",)),
          ("relocation_or_travel","neutral",("benefic_transit",))),
    *_row("Moon","Sun","IV.18 p85",
          ("livelihood_instability","adverse"),("financial_expense","adverse"),
          ("career_setback","adverse",("malefic_beholds_transmission",)),
          ("family_conflict","adverse",("malefic_beholds_transmission",)),
          ("marriage_or_affair","neutral",("malefic_beholds_transmission",),
           "Associated with adverse context; not a favorable marriage forecast."),
          ("career_success","favorable",("established_rank",)),
          ("financial_purchase","neutral",("established_rank",))),
    *_row("Moon","Saturn","IV.18 p85",
          ("career_setback","adverse"),
          ("relocation","neutral"),("interpersonal_conflict","adverse")),
    *_row("Moon","Jupiter","IV.18 p85",
          ("career_advancement","favorable"),("financial_gain","favorable"),
          ("marriage","favorable",("unmarried",)),
          ("child_related_family_event","favorable",("married",)),
          ("mother_status_advancement","favorable",("mother_living",)),
          ("friendship_alliance","favorable")),
    *_row("Moon","Mars","IV.18 pp85-86",
          ("family_conflict","adverse"),("legal_penalty","adverse"),
          ("separation_from_female_person","adverse"),
          ("career_success_with_effort","mixed",("waning_or_approaching_new",),
           "Night birth emphasizes, but does not solely define, the mitigating condition.")),
    *_row("Moon","Venus","IV.18 p86",
          ("career_advancement","favorable"),("marriage","favorable"),
          ("friendship_alliance","favorable"),("family_conflict","adverse"),
          ("relationship_conflict","adverse"),
          ("financial_expense","adverse",("unfavorable_configuration","malefic_beholds_transmission")),
          ("broken_relationship_promise","adverse",
           ("unfavorable_configuration","malefic_beholds_transmission"))),
    *_row("Moon","Mercury","IV.18 p86",
          ("success_in_associations","favorable"),("friendship_alliance","favorable"),
          ("legal_dispute","adverse",("malefic_beholds_transmission",)),
          ("financial_dispute","adverse",("malefic_beholds_transmission",)),
          ("financial_expense","adverse",("malefic_beholds_transmission","mercury_not_rightful_place"))),
)
ACTORS=("Sun","Moon","Mercury","Venus","Mars","Jupiter","Saturn")
PAIRS=tuple((a,b) for a in ("Sun","Moon") for b in ACTORS)
CONDITIONS=frozenset(k for c in CLAUSES for k in c.conditions)


def inspect_transmission(transmitter,receiver,context:Mapping[str,bool|None]):
    """Return three-valued clause applicability; absent source rows stay unknown.

    Never sum favorable and adverse clauses into a net score. Because general
    contextual rules in IV.17 are not fully bound, a matched local clause is
    a candidate, not an unconditional prediction or verdict.
    """
    if transmitter not in ACTORS or receiver not in ACTORS:
        raise ValueError("seven classical planets required")
    if not set(context)<=CONDITIONS or any(x is not None and type(x) is not bool for x in context.values()):
        raise ValueError("named three-valued source predicates required")
    rows=[]
    for c in CLAUSES:
        if (c.transmitter,c.receiver)!=(transmitter,receiver):
            continue
        observations=[context.get(k) for k in c.conditions]
        state="not_matched" if False in observations else "unknown" if None in observations else "local_match"
        rows.append((c,state))
    return {"source_coverage":"selected_local_clauses" if rows else "uncovered",
            "global_context_resolved":False,"rows":tuple(rows)}
