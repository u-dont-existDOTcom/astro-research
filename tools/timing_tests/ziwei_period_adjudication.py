"""Source-local Quanshu period judgment and edited Jielan priority diagnostics.

The source separately asks for three solo judgments, three pair judgments and
exact opposition checks. Supplied labels are not combined into a score. The
Nanyang rendering's 順逆 is retained independently from the other witnesses'
吉凶; it is not mapped to motion direction or favorable/adverse by the code.
"""
from __future__ import annotations

from collections.abc import Mapping
from itertools import product

WITNESSES = {
    "wikisource_vol3": {
        "url":"https://zh.wikisource.org/wiki/紫微斗數全書/卷三",
        "period_locator":"267","annual_locator":"279",
        "judgment_axis":"吉凶","major_annual_pair_wording":"大限",
        "allowed_judgment_labels":("吉","凶"),
    },
    "shidian_vol5":{
        "url":"https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm",
        "period_locator":"58","annual_locator":"66–68",
        "judgment_axis":"吉凶","major_annual_pair_wording":"太限",
        "allowed_judgment_labels":("吉","凶"),
    },
    "nanyang_section51":{
        "url":"https://www.chenshupaipan.com/books/1/3282.html",
        "period_locator":"section 51, line 9","annual_locator":"section 51, line 9",
        "judgment_axis":"順逆","major_annual_pair_wording":"太限",
        "allowed_judgment_labels":("順","逆"),
    },
}
PERIODS=("major","minor","tai_sui")
PAIRS={
    "major_minor":("major","minor"),
    "major_tai_sui":("major","tai_sui"),
    "minor_tai_sui":("minor","tai_sui"),
}
ACTORS=("yang","tuo","qi_sha")
ACTOR_LAYERS={"natal","annual","major_limit","minor_limit"}
GEOMETRIES={
    "same_palace_hypothesis":frozenset({0}),
    "same_trine_hypothesis":frozenset({0,4,8}),
    "same_trine_opposition_hypothesis":frozenset({0,4,6,8}),
}
JIELAN="https://shixingji.club/public/ziweidoushujielan"
TIANJI="https://tianjihq.com/zh-CN/learn/books/ziwei-jielan/74"


def _integer(value: int | None, size: int, name: str) -> int | None:
    if value is not None and (type(value) is not int or not 0 <= value < size):
        raise ValueError(f"{name} must be None or integer 0..{size-1}")
    return value


def _bool(value: bool | None) -> bool | None:
    if value is not None and type(value) is not bool:
        raise ValueError("condition must be True, False, or None")
    return value


def _fields(values: Mapping, keys, validator):
    if not isinstance(values,Mapping) or any(k not in keys for k in values):
        raise ValueError("mapping contains unrecognized source-local field")
    return {k:validator(values.get(k)) for k in keys}


def _and(*values: bool | None) -> bool | None:
    return False if False in values else None if None in values else True


def _or(*values: bool | None) -> bool | None:
    return True if True in values else None if None in values else False


def _eq(value, expected):
    return None if value is None or expected is None else value==expected


def _contact(first,second,deltas):
    return None if first is None or second is None else (first-second)%12 in deltas


def _adverse_scope_candidates(values):
    """Different possible referents of 歲限俱凶, not a selected reading."""
    return {
        "all_three_independent_periods_adverse":_and(*(values[k] for k in PERIODS)),
        "tai_sui_and_at_least_one_limit_adverse":_and(values["tai_sui"],
            _or(values["major"],values["minor"])),
    }


def quanshu_period_adjudication(*, witness: str, period_branches: Mapping,
                                solo_judgments: Mapping, pair_judgments: Mapping,
                                explicitly_adverse: Mapping, actor_branches: Mapping,
                                actor_layer: str, pair_geometry: str,
                                natal_life_branch: int | None,
                                natal_year_stem: int | None) -> dict:
    """Keep supplied judgments separate from computed positional atoms.

    The source does not assign a general geometry to 逢, specify the entire
    star set for each judgment, or define the exact referent of 歲限俱凶.
    The caller separately supplies the actor layer and pair-geometry
    hypothesis. No chart judgment is made or inferred from missing inputs.
    """
    if not isinstance(witness,str) or witness not in WITNESSES:
        raise ValueError("explicit recognized witness required")
    if not isinstance(actor_layer,str) or actor_layer not in ACTOR_LAYERS:
        raise ValueError("explicit actor layer required")
    if not isinstance(pair_geometry,str) or pair_geometry not in GEOMETRIES:
        raise ValueError("explicit pair geometry required")
    _integer(natal_life_branch,12,"natal_life_branch")
    _integer(natal_year_stem,10,"natal_year_stem")
    rows=WITNESSES[witness]

    def valid_label(value):
        if value is not None and (not isinstance(value,str) or value not in rows["allowed_judgment_labels"]):
            raise ValueError("label must belong to witness judgment axis")
        return value
    def valid_branch(value):
        return _integer(value,12,"coordinate")

    periods=_fields(period_branches,PERIODS,valid_branch)
    solo=_fields(solo_judgments,PERIODS,valid_label)
    pair_labels=_fields(pair_judgments,PAIRS,valid_label)
    adverse=_fields(explicitly_adverse,PERIODS,_bool)
    actors=_fields(actor_branches,ACTORS,valid_branch)

    # Literal 凶 in W/S allows a label comparison. The Nanyang 順逆
    # witnesses retain the separate adverse clause but no unique mapping
    # from their individual/pair labels to literal 凶 is imposed.
    label_adverse={k:(_eq(v,"凶") if rows["judgment_axis"]=="吉凶" else None)
                   for k,v in solo.items()}
    judgment_disagreement={k:(None if label_adverse[k] is None or adverse[k] is None
                            else label_adverse[k]!=adverse[k]) for k in PERIODS}
    pair_rows={}
    for key,(a,b) in PAIRS.items():
        pa,pb=periods[a],periods[b]
        pair_rows[key]={
            "independently_supplied_judgment":pair_labels[key],
            "same_palace_atom":_eq(pa,pb),
            "trine_atom":_contact(pa,pb,frozenset({4,8})),
            "opposition_atom":_contact(pa,pb,frozenset({6})),
            "declared_encounter_candidate":_contact(pa,pb,GEOMETRIES[pair_geometry]),
        }

    tai_sui=periods["tai_sui"]
    exact_oppositions={
        "major":_contact(tai_sui,periods["major"],frozenset({6})),
        "minor":_contact(tai_sui,periods["minor"],frozenset({6})),
        **{k:_contact(tai_sui,v,frozenset({6})) for k,v in actors.items()},
    }
    at_life=_eq(tai_sui,natal_life_branch)
    return {
        "witness":witness,"source_url":rows["url"],
        "period_locator":rows["period_locator"],"annual_locator":rows["annual_locator"],
        "judgment_axis":rows["judgment_axis"],
        "major_annual_pair_wording":rows["major_annual_pair_wording"],
        "period_branches":periods,"solo_judgments":solo,"pair_diagnostics":pair_rows,
        "label_derived_adversity":label_adverse,"explicit_adversity":adverse,
        "adversity_disagreements":judgment_disagreement,
        "label_adverse_scope_candidates":_adverse_scope_candidates(label_adverse),
        "explicit_adverse_scope_candidates":_adverse_scope_candidates(adverse),
        "selected_adverse_scope":None,
        "pair_contact_geometry":pair_geometry,"actor_layer_hypothesis":actor_layer,
        "actor_branches":actors,"tai_sui_exact_opposition_atoms":exact_oppositions,
        "tai_sui_at_natal_life_intensity_atom":at_life,
        "gui_birth_zi_life_and_zi_annual_fixture":_and(_eq(natal_year_stem,9),
                    _eq(natal_life_branch,0),_eq(tai_sui,0)),
        "annual_trines_opposition_candidate":None if tai_sui is None else
            tuple((tai_sui+d)%12 for d in (4,6,8)),
        "annual_self_trines_opposition_candidate":None if tai_sui is None else
            tuple((tai_sui+d)%12 for d in (0,4,6,8)),
        "selected_annual_geometry":None,"selected_pair_binding":None,
        "joint_judgment_composed":False,"complete_source_condition_evaluated":False,
        "event_outcome":None,"score":None,
    }


def pair_contact_grid_counts(*, pair_geometry: str) -> dict:
    """Counts of zero through three matching edges of 12^3 symbolic triples."""
    if not isinstance(pair_geometry,str) or pair_geometry not in GEOMETRIES:
        raise ValueError("explicit pair geometry required")
    deltas=GEOMETRIES[pair_geometry]
    counts=dict.fromkeys(range(4),0)
    for a,b,c in product(range(12),repeat=3):
        n=sum(_contact(i,j,deltas) for i,j in ((a,b),(a,c),(b,c)))
        counts[n]+=1
    return {"symbolic_triples":12**3,"matching_pair_count_histogram":counts,
            "geometry":pair_geometry,"empirical":False}


def jielan_priority_atoms(*, major_declining: bool | None, major_not_fallen: bool | None,
                          limit_firm: bool | None, annual_affliction: bool | None,
                          major_weak: bool | None, minor_favorable: bool | None,
                          natal_foundation_firm: bool | None = None,
                          unfavorable_limit: bool | None = None,
                          natal_lacks_favorable: bool | None = None,
                          natal_adverse_convergence: bool | None = None,
                          favorable_decade: bool | None = None) -> dict:
    """Preserve separate article contexts without equating their predicates.

    Article 1's major decline/not-fallen phrasing is rhetorical; article 8
    explicitly names a weak-major/favorable-minor case, with possible later
    reversal and a modern editor's textual warning. Decline and weakness are
    not synonyms forced by this function. Neither article fixes a numeric
    scale, a calendar cutoff, or a universal override priority.
    """
    atoms={k:_bool(v) for k,v in {
        "major_declining":major_declining,"major_not_fallen":major_not_fallen,
        "limit_firm":limit_firm,"annual_affliction":annual_affliction,
        "major_weak":major_weak,"minor_favorable":minor_favorable,
        "natal_foundation_firm":natal_foundation_firm,
        "unfavorable_limit":unfavorable_limit,
        "natal_lacks_favorable":natal_lacks_favorable,
        "natal_adverse_convergence":natal_adverse_convergence,
        "favorable_decade":favorable_decade}.items()}
    return {
        "source_locators":{"article_1":(JIELAN,"1036",TIANJI,"39–43"),
                           "article_6":(JIELAN,"1045",TIANJI,"68–70"),
                           "article_7":(JIELAN,"1047",TIANJI,"72–76"),
                           "article_8":(JIELAN,"1048",TIANJI,"78–85")},
        "supplied_atoms":atoms,
        "article_1_major_decline_rhetorical_atom":major_declining,
        "article_1_major_not_fallen_rhetorical_atom":major_not_fallen,
        "article_1_firm_limit_and_affliction_mitigation_candidate":_and(limit_firm,annual_affliction),
        "article_6_firm_natal_and_unfavorable_limit_candidate":_and(
            natal_foundation_firm,unfavorable_limit),
        "article_7_weak_natal_with_favorable_decade_candidate":_and(
            natal_lacks_favorable,natal_adverse_convergence,favorable_decade),
        "article_8_weak_major_favorable_minor_year_candidate":_and(major_weak,minor_favorable),
        "article_8_priority_wording":("minor","major"),
        "article_8_editorial_warning":True,
        "simultaneous_article_1_decline_article_8_year_candidate":_and(
            major_declining,major_weak,minor_favorable),
        "selected_priority":None,"exception_override":None,
        "event_outcome":None,"score":None,
    }
