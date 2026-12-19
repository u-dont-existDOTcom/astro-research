"""Bounded Valens IV.17-18 and IV.20-24 planetary transmission clauses.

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
# IV.20–24: distinct transmitter rows; selected nonmedical local clauses.
# A compound named predicate is explicitly supplied rather than silently
# resolving a disputed aspect/operative-place interpretation.
CLAUSES += (
    *_row("Saturn","Saturn","IV.20 p86",
          ("employment_setback","adverse"),("authority_conflict","adverse"),
          ("document_legal_dispute","adverse",("mercury_or_mars_beholds_saturn",)),
          ("crisis_mitigation","mixed",("benefic_aspect",))),
    *_row("Saturn","Sun","IV.20 p86",
          ("legal_penalty","adverse"),("legal_dispute","adverse"),
          ("family_conflict","adverse"),
          ("career_success_with_effort","mixed",("day_birth","favorable_configuration"))),
    *_row("Saturn","Moon","IV.20 p86",
          ("interpersonal_conflict","adverse"),("separation","adverse"),("career_setback","adverse")),
    *_row("Saturn","Mars","IV.20 p86",
          ("family_conflict","adverse"),("family_legal_dispute","adverse"),
          ("authority_conflict","adverse"),("travel_difficulty","adverse"),
          ("crisis_mitigation","favorable",("well_configured_in_operative_signs_or_benefic_aspect",))),
    *_row("Saturn","Jupiter","IV.20 pp86-87",
          ("inheritance","favorable"),("property_acquisition_or_management","favorable"),
          ("help_from_elders","favorable"),
          ("legal_dispute","adverse",("mars_or_mercury_together_and_in_aspect",)),
          ("financial_expense","adverse",("mars_or_mercury_together_and_in_aspect",))),
    *_row("Saturn","Venus","IV.20 p87",
          ("marital_separation","adverse"),("relationship_conflict","adverse"),
          ("legal_dispute","adverse")),
    *_row("Saturn","Mercury","IV.20 p87",
          ("financial_dispute","adverse"),("religious_dispute","adverse"),
          ("career_setback","adverse"),("debt_or_loan","neutral"),
          ("inheritance_dispute","adverse",("pair_square_or_opposition",))),
    *_row("Jupiter","Jupiter","IV.21 p87",
          ("friendship_support","favorable"),("financial_gain","favorable"),
          ("career_success","favorable"),("child_conception","favorable"),
          ("financial_expense","adverse",("mars_beholds_jupiter",))),
    *_row("Jupiter","Sun","IV.21 p87",
          ("career_advancement","favorable",("established_high_rank",)),
          ("financial_gain","favorable",("established_high_rank",)),
          ("employment","favorable",("average_rank",)),
          ("friendship_alliance","favorable",("average_rank",)),
          ("childbirth","favorable",("average_rank",))),
    *_row("Jupiter","Saturn","IV.21 p87",
          ("relocation","neutral"),("business_change","mixed"),("financial_expense","adverse"),
          ("family_conflict","adverse"),("career_delay_or_failure","adverse")),
    *_row("Jupiter","Mars","IV.21 p87",
          ("authority_conflict","adverse"),("legal_penalty","adverse"),
          ("livelihood_instability","adverse"),("financial_expense","adverse"),
          ("career_advancement","favorable",("governing_or_public_class","favorable_configuration"))),
    *_row("Jupiter","Venus","IV.21 p87",
          ("financial_gain","favorable"),("friendship_alliance","favorable"),
          ("marriage","favorable",("unmarried",)),
          ("conception_or_childbirth","favorable",("married",)),
          ("career_advancement","favorable",("established_high_rank",))),
    *_row("Jupiter","Mercury","IV.21 p87",
          ("career_success","favorable"),("financial_gain","favorable"),
          ("reputational_conflict","adverse"),
          ("career_advancement","favorable",("favorable_configuration",)),
          ("legal_dispute","adverse",("bad_configuration_or_malefic_hard_contact",))),
    *_row("Jupiter","Moon","IV.21 p87",
          ("career_advancement","favorable"),("financial_gain","favorable"),
          ("conception_or_childbirth","favorable"),("benefit_to_mother","favorable",("mother_living",)),
          ("asset_custody","favorable",("favorable_configuration",))),
    *_row("Mars","Mars","IV.22 pp87-88",
          ("authority_conflict","adverse",("day_birth",)),("financial_expense","adverse",("day_birth",)),
          ("legal_penalty","adverse",("day_birth",)),("career_success","favorable",("night_birth",))),
    *_row("Mars","Sun","IV.22 p88",
          ("authority_conflict","adverse"),("friendship_separation","adverse"),
          ("travel_difficulty","adverse"),
          ("employment","favorable",("operative_signs_or_benefic_aspect",)),
          ("career_advancement","favorable",("operative_signs_or_benefic_aspect",)),
          ("workplace_conflict","adverse",("operative_signs_or_benefic_aspect",))),
    *_row("Mars","Moon","IV.22 p88",
          ("legal_dispute","adverse"),("travel_difficulty","adverse"),("separation","adverse"),
          ("career_advancement","mixed",("benefic_aspect","operative_places"))),
    *_row("Mars","Saturn","IV.22 p88",
          ("legal_dispute","adverse"),("legal_penalty","adverse"),
          ("travel_difficulty","adverse"),
          ("crisis_mitigation","mixed",("proper_signs_or_benefic_aspect",))),
    *_row("Mars","Jupiter","IV.22 p88",
          ("career_success","favorable"),("authority_support","favorable"),
          ("career_advancement","favorable",("established_high_rank",)),
          ("legal_penalty","adverse",("opposition_unspecified_star",),
           "Source does not clearly identify the star; no automatic aspect binding.")),
    *_row("Mars","Venus","IV.22 p88",
          ("separation_from_female_person","adverse"),("family_conflict","adverse"),
          ("unstable_friendships","adverse"),("career_setback","adverse",("pair_affinity",))),
    *_row("Mars","Mercury","IV.22 p88",
          ("document_legal_dispute","adverse"),("financial_dispute","adverse"),
          ("debt_or_loan","neutral"),("legal_penalty","adverse"),
          ("career_setback","adverse",("three_aphetic_points_badly_situated",))),
    *_row("Venus","Venus","IV.23 p88",
          ("marriage","favorable",("favorable_configuration",)),
          ("friendship_alliance","favorable",("favorable_configuration",)),
          ("family_harmony","favorable",("favorable_configuration",)),
          ("financial_gain","favorable",("favorable_configuration",)),
          ("relationship_conflict","adverse",("saturn_mars_contact_or_inoperative_sign",)),
          ("legal_penalty","adverse",("saturn_mars_contact_or_inoperative_sign",))),
    *_row("Venus","Sun","IV.23 p88",
          ("marriage","favorable"),("childbirth","favorable"),
          ("father_status_advancement","favorable",("father_living",)),
          ("career_advancement","favorable",("established_high_rank",)),
          ("religious_association","neutral")),
    *_row("Venus","Moon","IV.23 pp88-89",
          ("financial_gain","favorable",("venus_favorable_in_auspicious_places",)),
          ("career_advancement","favorable",("venus_favorable_in_auspicious_places",)),
          ("interpersonal_conflict","adverse"),
          ("family_conflict","adverse",("venus_unfavorably_configured",))),
    *_row("Venus","Saturn","IV.23 p89",
          ("separation_from_female_person","adverse"),("family_conflict","adverse"),
          ("legal_dispute","adverse"),("relocation","neutral"),("career_setback","adverse")),
    *_row("Venus","Jupiter","IV.23 p89",
          ("financial_gain","favorable"),("career_advancement","favorable"),
          ("marriage","favorable"),("friendship_alliance","favorable"),("conception_or_childbirth","favorable")),
    *_row("Venus","Mars","IV.23 p89",
          ("separation_from_female_person","adverse"),("legal_dispute","adverse"),
          ("marital_separation","mixed"),("reputational_conflict","adverse")),
    *_row("Venus","Mercury","IV.23 p89",
          ("commercial_exchange","favorable"),
          ("friendship_alliance","favorable",("letters_or_education_activity",)),
          ("career_success","favorable",("letters_or_education_activity",)),
          ("family_harmony","favorable",("letters_or_education_activity",))),
    *_row("Mercury","Mercury","IV.24 p89",
          ("career_success","favorable"),("income_from_words_or_accounts","favorable"),
          ("financial_gain","favorable",("mercury_rising_operative_or_both_benefics_aspect",)),
          ("career_setback","adverse",("malefic_beholds_mercury",))),
    *_row("Mercury","Sun","IV.24 p89",
          ("authority_support","favorable"),("financial_gain_with_delay","mixed"),
          ("religious_knowledge","neutral"),("education_or_letters_success","favorable",("letters_or_education_activity",))),
    *_row("Mercury","Moon","IV.24 p89",
          ("friendship_alliance","favorable"),("career_success","favorable"),("financial_gain","favorable"),
          ("legal_penalty","adverse",("mercury_inappropriate","malefic_beholds_mercury")),
          ("financial_expense","adverse",("mercury_inappropriate","malefic_beholds_mercury"))),
    *_row("Mercury","Saturn","IV.24 p89",
          ("career_setback","adverse"),("document_legal_dispute","adverse"),
          ("inheritance_dispute","adverse"),
          ("career_success_with_delay","mixed",("favorable_configuration",))),
    *_row("Mercury","Jupiter","IV.24 p89",
          ("friendship_alliance","favorable"),("career_success","favorable"),
          ("income_from_words_or_accounts","favorable"),("reputational_conflict","adverse"),
          ("financial_expense","adverse"),("family_conflict","adverse")),
    *_row("Mercury","Mars","IV.24 pp89-90",
          ("legal_dispute","adverse"),("legal_penalty","adverse"),("debt_or_loan","neutral"),
          ("family_conflict","adverse")),
    *_row("Mercury","Venus","IV.24 p90",
          ("commercial_exchange","favorable"),("education_or_letters_success","favorable",("letters_or_education_activity",)),
          ("friendship_alliance","favorable"),("career_advancement","favorable",("established_high_rank",))),
)
ACTORS=("Sun","Moon","Mercury","Venus","Mars","Jupiter","Saturn")
PAIRS=tuple((a,b) for a in ACTORS for b in ACTORS)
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
