"""Source-separated Zi Wei trajectory and decade-half diagnostics.

No output evaluates a person's wealth, career, health, fortune, or event timing.
The source prerequisites are supplied as independent chart-condition hypotheses.
"""
from __future__ import annotations

QUANSHU_WITNESSES = {
    "wikisource_vol3": {
        "url": "https://zh.wikisource.org/wiki/紫微斗數全書/卷三",
        "locator": "256/258; 262 comparison",
        "explicit_adverse_limit_wording": False,
    },
    "shidian_vol5": {
        "url": "https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm",
        "locator": "49/51; 54 comparison",
        "explicit_adverse_limit_wording": True,
    },
    "nanyang_section49": {
        "url": "https://www.chenshupaipan.com/books/1/3276.html",
        "locator": "section 49, line 9; section 50 separate decade comparison",
        "explicit_adverse_limit_wording": True,
    },
}
JIELAN_URL = "https://shixingji.club/public/ziweidoushujielan"
JIELAN_RISE_TIANJI = "https://tianjihq.com/zh-TW/learn/books/ziwei-jielan/99"
JIELAN_DECLINE_TIANJI = "https://tianjihq.com/zh-CN/learn/books/ziwei-jielan/100"
APPENDIX_PROVENANCE = "edited_composite_volume_five_not_original_jielan"


def _truth(value: bool | None) -> bool | None:
    if value is not None and type(value) is not bool:
        raise ValueError("each condition must be True, False or None")
    return value


def _and(*values: bool | None) -> bool | None:
    return False if False in values else None if None in values else True


def _or(*values: bool | None) -> bool | None:
    return True if True in values else None if None in values else False


def _not(value: bool | None) -> bool | None:
    return None if value is None else not value


def quanshu_trajectory_atoms(
    *, witness: str, natal_middle_classification: bool | None,
    subsequent_limits_supportive: bool | None,
    subsequent_good_dignified_stars: bool | None,
    later_three_period_conflict_contact: bool | None,
    later_adverse_star_presence: bool | None,
    later_limit_adverse: bool | None,
    earlier_prosperous_scenario: bool | None = None,
    earlier_modest_scenario: bool | None = None,
) -> dict:
    """Compare the two separate Quanshu prose scenarios.

    The source describes people's earlier circumstances, not a method for
    computing them. They remain separate scenario flags. The caller's
    composite three-period contact and qualified star classifications are
    hypotheses, never generated from pair geometry, or from actual events.
    """
    if not isinstance(witness, str) or witness not in QUANSHU_WITNESSES:
        raise ValueError("explicit Quanshu witness required")
    (middle, support, dignified, contact, stars, adverse_limit, prosperous,
     modest) = map(_truth, (
        natal_middle_classification, subsequent_limits_supportive,
        subsequent_good_dignified_stars, later_three_period_conflict_contact,
        later_adverse_star_presence, later_limit_adverse,
        earlier_prosperous_scenario, earlier_modest_scenario,
    ))
    explicit_adverse = QUANSHU_WITNESSES[witness]["explicit_adverse_limit_wording"]
    rise = _and(middle, support, dignified)
    decline_core = _and(contact, stars)
    # S/N add literal adverse-limit wording; whether it is an independent
    # condition is interpretive. Preserve both readings, not just one.
    decline_with_limit = _and(decline_core, adverse_limit) if explicit_adverse else None
    return {
        "witness": witness,
        "source": dict(QUANSHU_WITNESSES[witness]),
        "early_modest_context": modest,
        "early_prosperous_context": prosperous,
        "rise_chart_atoms_conjunction": rise,
        "decline_shared_chart_atoms_conjunction": decline_core,
        "decline_explicit_adverse_limit_additional_conjunction": decline_with_limit,
        "rise_scenario_conjunction": _and(modest, rise),
        "decline_shared_scenario_conjunction": _and(prosperous, decline_core),
        "decline_explicit_limit_scenario_conjunction": (
            _and(prosperous, decline_with_limit) if explicit_adverse else None
        ),
        "rise_source_stage": "middle_to_late_qualitative",
        "decline_source_stage": "partway_qualitative",
        "selected_decline_interpretation": None,
        "selected_age_boundary": None,
        "outcome": None,
        "score": None,
    }


def jielan_trajectory_atoms(
    *, natal_life_body_principal_good_star: bool | None,
    natal_principal_good_star_in_temple: bool | None,
    early_limit_unfavorable: bool | None,
    early_limit_fallen: bool | None,
    early_limit_adverse_star_contact: bool | None,
    midlife_limit_good: bool | None,
    early_limit_good: bool | None,
    early_favorable_transformed_star_contact: bool | None,
    subsequent_limit_waning: bool | None,
) -> dict:
    """Edited Jielan Vol II's two trajectory contexts, not outcomes.

    Strong/weak roots are explanatory prose, not a computed dignity score.
    Unsupported natal-star existence/dignity contradictions remain visible
    and don't create an additional inferred root-strength flag.
    """
    (principal, temple, poor, fallen, adverse, good_mid, good_early,
     transformed, waning) = map(_truth, (
        natal_life_body_principal_good_star, natal_principal_good_star_in_temple,
        early_limit_unfavorable, early_limit_fallen,
        early_limit_adverse_star_contact, midlife_limit_good,
        early_limit_good, early_favorable_transformed_star_contact,
        subsequent_limit_waning,
    ))
    early_difficult = _or(poor, fallen, adverse)
    early_favorable = _or(good_early, transformed)
    missing_major_good = _not(principal)
    present_not_temple = _and(principal, _not(temple))
    weak_root_context = _or(missing_major_good, present_not_temple)
    return {
        "witness": "edited_jielan_vol_ii",
        "source": {
            "url": JIELAN_URL, "locator": "1145-1151",
            "rise_parallel_transcription": JIELAN_RISE_TIANJI,
            "decline_parallel_transcription": JIELAN_DECLINE_TIANJI,
        },
        "early_difficulty_alternative_atoms": {
            "unfavorable": poor, "fallen": fallen, "adverse_contact": adverse,
        },
        "early_difficulty_at_least_one_candidate": early_difficult,
        "early_favorability_at_least_one_candidate": early_favorable,
        "missing_principal_good_atom": missing_major_good,
        "present_not_temple_atom": present_not_temple,
        "principal_absent_but_temple_declared": _and(_not(principal), temple),
        "weak_root_wording_union_candidate": weak_root_context,
        "rise_chart_atoms_conjunction": _and(principal, early_difficult, good_mid),
        "decline_chart_atoms_conjunction": _and(weak_root_context, early_favorable, waning),
        "rise_source_stage": "midlife_qualitative",
        "decline_source_stage": "limit_waning_qualitative",
        "selected_root_strength": None,
        "selected_age_boundary": None,
        "outcome": None,
        "score": None,
    }


def _count(value: int | None) -> int | None:
    if value is not None and (type(value) is not int or value < 0):
        raise ValueError("a count must be a nonnegative integer or None")
    return value


def composite_decade_half_atoms(
    *, major_year_ordinal: int | None,
    abundant_favorable: bool | None,
    abundant_adverse: bool | None,
    favorable_count: int | None = None,
    adverse_count: int | None = None,
) -> dict:
    """Source-local appended-Vol-V half-year-group clause activation.

    Two abundance labels can coexist and are not inferred from counts.
    Relative comparison (not a majority of all stars) is a separately
    identified hypothesis. No star roster, count threshold or actual year
    mapping is selected.
    """
    if major_year_ordinal is not None and (
        type(major_year_ordinal) is not int or not 1 <= major_year_ordinal <= 10
    ):
        raise ValueError("major-limit year ordinal must be 1-10 or None")
    favored, adverse = map(_truth, (abundant_favorable, abundant_adverse))
    fc, ac = map(_count, (favorable_count, adverse_count))
    earlier = None if major_year_ordinal is None else major_year_ordinal <= 5
    later = _not(earlier)
    more_favored = None if fc is None or ac is None else fc > ac
    more_adverse = None if fc is None or ac is None else ac > fc

    def clause_atoms(favor: bool | None, harm: bool | None) -> dict:
        return {
            "favorable_abundance_first_five_clause": _and(favor, earlier),
            "favorable_abundance_second_five_clause": _and(favor, later),
            "adverse_abundance_first_five_clause": _and(harm, earlier),
            "adverse_abundance_second_five_clause": _and(harm, later),
        }

    return {
        "source": {
            "url": JIELAN_URL, "locator": "4367; editorial provenance 4019",
            "provenance": APPENDIX_PROVENANCE,
        },
        "ordinal": major_year_ordinal,
        "first_five_atom": earlier,
        "second_five_atom": later,
        "supplied_favorable_abundance": favored,
        "supplied_adverse_abundance": adverse,
        "supplied_abundance_clause_atoms": clause_atoms(favored, adverse),
        "relative_count_hypothesis": {
            "favorable_count": fc, "adverse_count": ac,
            "favorable_outnumbers_adverse": more_favored,
            "adverse_outnumbers_favorable": more_adverse,
            "clause_atoms": clause_atoms(more_favored, more_adverse),
        },
        "selected_abundance_interpretation": None,
        "selected_star_roster": None,
        "outcome": None,
        "score": None,
    }
