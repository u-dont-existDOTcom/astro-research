"""Compare source-local natal/annual recurrence examples, not event forecasts.

Quanshu's annual flowing Yang/Tuo differ from Jielan's annual Qi Sha group.
The edited Jielan Geng footnote is a natal-only alternate reading, not a
correction accepted into the general position kernel. All contacts beyond the
literal examples are explicit geometry hypotheses; no event/score is returned.
"""
from __future__ import annotations

from ziwei_annual_stars import LU_CUN_BRANCH_BY_STEM
from ziwei_jielan_timing import BRANCHES, annual_jielan_auxiliary_positions

WIKISOURCE = "https://zh.wikisource.org/wiki/紫微斗數全書/卷三"
SHIDIAN = "https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm"
JIELAN = "https://shixingji.club/public/ziweidoushujielan"
TIANJI = "https://tianjihq.com/en/learn/books/ziwei-jielan/104"
GEOMETRIES = {
    "same_palace_hypothesis": frozenset({0}),
    "same_trine_hypothesis": frozenset({0,4,8}),
    "same_trine_opposition_hypothesis": frozenset({0,4,6,8}),
}
NATAL_POLICIES = {"general_plus_minus_verse", "jielan_editor_geng_only"}
FLOW_TARGETS = {"natal_life", "natal_qi_sha"}


def _integer(value: int | None, size: int, name: str) -> int | None:
    if value is not None and (type(value) is not int or not 0 <= value < size):
        raise ValueError(f"{name} must be None or integer 0..{size-1}")
    return value


def _bool(value: bool | None) -> bool | None:
    if value is not None and type(value) is not bool:
        raise ValueError("condition must be True, False, or None")
    return value


def _and(*values: bool | None) -> bool | None:
    return False if False in values else None if None in values else True


def _or(*values: bool | None) -> bool | None:
    return True if True in values else None if None in values else False


def _eq(value: int | None, expected: int | None) -> bool | None:
    return None if value is None or expected is None else value == expected


def _contact(actor: int | None, target: int | None, deltas: frozenset[int]) -> bool | None:
    return None if actor is None or target is None else (actor-target)%12 in deltas


def _positions(stem: int | None, *, reverse: bool = False) -> dict[str, int | None]:
    if stem is None:
        return dict(lu=None, yang=None, tuo=None)
    lu = LU_CUN_BRANCH_BY_STEM[stem]
    d = -1 if reverse else 1
    return dict(lu=lu, yang=(lu+d)%12, tuo=(lu-d)%12)


def recurrence_overlap_atoms(*, natal_stem: int | None, annual_stem: int | None,
                             life_branch: int | None, natal_policy: str) -> dict:
    """Compare the exact source examples and all four coordinate overlaps.

    The Geng-specific editorial note does not supply a new annual formula.
    Keep the annual plus/minus kernel fixed for both natal variants; this is
    a bounded sensitivity, not a source-established full Jielan system.
    """
    _integer(natal_stem,10,"natal_stem")
    _integer(annual_stem,10,"annual_stem")
    _integer(life_branch,12,"life_branch")
    if not isinstance(natal_policy,str) or natal_policy not in NATAL_POLICIES:
        raise ValueError("explicit recognized natal policy required")
    natal=_positions(natal_stem,reverse=natal_policy=="jielan_editor_geng_only" and natal_stem==6)
    annual=_positions(annual_stem)
    contacts={f"natal_{n}_annual_{a}":_eq(natal[n],annual[a])
              for n in ("yang","tuo") for a in ("yang","tuo")}
    geng_life=_and(_eq(natal_stem,6),_eq(life_branch,3))
    # Quanshu names natal Yang at Migration, not natal Lu/Tuo explicitly.
    geng_natal_w=_and(geng_life,_eq(natal["yang"],9))
    geng_natal_j_conventional=_and(geng_natal_w,_eq(natal["lu"],8),_eq(natal["tuo"],7))
    # Jielan's ambiguous Geng wording has the literal-ish conventional parse
    # and an explicitly proposed editorial reversal. Keep both separate.
    geng_natal_j_editor=_and(geng_life,_eq(natal["lu"],8),_eq(natal["yang"],7),_eq(natal["tuo"],9))
    annual_geng=_and(_eq(annual_stem,6),_eq(annual["lu"],8),
                     _eq(annual["yang"],9),_eq(annual["tuo"],7))
    annual_ding_ji=_and(_or(_eq(annual_stem,3),_eq(annual_stem,5)),
                         _eq(annual["lu"],6),_eq(annual["yang"],7))
    natal_jia=_and(_eq(natal_stem,0),_eq(natal["lu"],2),
                   _eq(natal["yang"],3),_eq(natal["tuo"],1))
    return {
        "natal_policy":natal_policy, "natal_positions":natal,
        "annual_position_policy":"general_plus_minus_verse",
        "annual_positions":annual,
        "same_palace_overlap_atoms":contacts,
        "same_role_pair_candidate":_and(contacts["natal_yang_annual_yang"],
                                         contacts["natal_tuo_annual_tuo"]),
        "cross_role_any_candidate":_or(contacts["natal_yang_annual_tuo"],
                                       contacts["natal_tuo_annual_yang"]),
        "quanshu_geng_literal_fixture":_and(geng_natal_w,annual_geng),
        "jielan_jia_gui_literal_fixture":_and(natal_jia,_eq(annual_stem,9),_eq(annual["lu"],0),
                                                _eq(annual["yang"],1)),
        "jielan_jia_jia_literal_fixture":_and(natal_jia,_eq(annual_stem,0),
                                                _eq(annual["yang"],3),_eq(annual["tuo"],1)),
        "jielan_geng_natal_conventional_parse_candidate":geng_natal_j_conventional,
        "jielan_geng_natal_editor_candidate":geng_natal_j_editor,
        "jielan_geng_ding_ji_annual_arm":_and(geng_life,annual_ding_ji),
        "jielan_geng_geng_annual_arm":_and(geng_life,annual_geng),
        "jielan_geng_ambiguous_binding":None,
        "source_locators":{"Quanshu": (WIKISOURCE,"290",SHIDIAN,"76"),
                           "Jielan":(JIELAN,"336, 1920–1924",TIANJI,"33–47")},
        "event_outcome":None,"score":None,
    }


def recurrence_contact_candidates(*, life_branch: int | None, natal_qi_sha_branch: int | None,
                                  annual_stem: int | None, annual_branch: int | None,
                                  flow_geometry: str, flow_target: str, qi_sha_geometry: str,
                                  major_branch: int | None = None, minor_branch: int | None = None,
                                  natal_qi_sha_in_temple: bool | None = None,
                                  favorable_rescue_contact: bool | None = None) -> dict:
    """Compare two source-local recurrence readings; period/actor scopes differ.

    The user must declare contact geometry and reference target for Flow
    Yang/Tuo. The annual Qi Sha group is not a single verified star placement.
    Any/all group matches indicate possibility/necessity under a supplied
    geometry, not proof of an actual branch. Annual stem/branch labels are
    independent inputs here, not a validated calendar conversion.
    """
    for name,value in (("life",life_branch),("natal_qi_sha",natal_qi_sha_branch),
                       ("annual_branch",annual_branch),("major",major_branch),("minor",minor_branch)):
        _integer(value,12,name)
    _integer(annual_stem,10,"annual_stem")
    _bool(natal_qi_sha_in_temple)
    _bool(favorable_rescue_contact)
    if (not isinstance(flow_geometry,str) or flow_geometry not in GEOMETRIES
        or not isinstance(qi_sha_geometry,str) or qi_sha_geometry not in GEOMETRIES
        or not isinstance(flow_target,str) or flow_target not in FLOW_TARGETS):
        raise ValueError("explicit recognized geometry and Flow Yang/Tuo target required")
    annual=_positions(annual_stem)
    natal_same=_eq(natal_qi_sha_branch,life_branch)
    natal_trine=_contact(natal_qi_sha_branch,life_branch,frozenset({4,8}))
    natal_same_trine=_or(natal_same,natal_trine)
    reference=life_branch if flow_target=="natal_life" else natal_qi_sha_branch
    flow={a:_contact(annual[a],reference,GEOMETRIES[flow_geometry]) for a in ("yang","tuo")}
    group=(None if annual_branch is None else tuple(BRANCHES.index(x) for x in
           annual_jielan_auxiliary_positions(annual_branch)["flow_qi_sha_branches"]))
    def group_contacts(target):
        if group is None:
            return None,None
        checks=tuple(_contact(a,target,GEOMETRIES[qi_sha_geometry]) for a in group)
        return _or(*checks),_and(*checks)
    group_qi_any,group_qi_all=group_contacts(natal_qi_sha_branch)
    # Jielan's Geng alternate specifically says the moving Qi Sha and Yang
    # arrive at Life; retain exact in-palace atoms separately from broader
    # contact hypotheses. No assumption that every group branch is occupied.
    j_life_any=None if group is None or life_branch is None else life_branch in group
    j_life_all=None if group is None or life_branch is None else all(a==life_branch for a in group)
    yang_at_life=_eq(annual["yang"],life_branch)
    return {
        "source_locators":{"Quanshu":(WIKISOURCE,"296",SHIDIAN,"79"),
                           "Jielan":(JIELAN,"1920–1930",TIANJI,"33–47")},
        "natal_same_as_life":natal_same,"natal_trine_to_life":natal_trine,
        "natal_same_or_trine_candidate":natal_same_trine,
        "flow_geometry":flow_geometry,"flow_target":flow_target,
        "flow_yang_tuo_contacts":flow,
        "quanshu_any_flow_candidate":_and(natal_same_trine,_or(*flow.values())),
        "quanshu_both_flow_candidate":_and(natal_same_trine,_and(*flow.values())),
        "qi_sha_group_geometry":qi_sha_geometry,"jielan_annual_qi_sha_group":group,
        "jielan_annual_qi_sha_matches_natal_any":group_qi_any,
        "jielan_annual_qi_sha_matches_natal_all":group_qi_all,
        "jielan_qi_sha_any_candidate":_and(natal_same_trine,group_qi_any),
        "jielan_qi_sha_all_candidate":_and(natal_same_trine,group_qi_all),
        "jielan_geng_second_arm_group_contains_life":j_life_any,
        "jielan_geng_second_arm_group_all_at_life":j_life_all,
        "jielan_geng_second_arm_yang_at_life":yang_at_life,
        "jielan_life_contact_pair_possible":_and(j_life_any,yang_at_life),
        "major_at_life_atom":_eq(major_branch,life_branch),
        "minor_at_life_atom":_eq(minor_branch,life_branch),
        "natal_qi_sha_in_temple_atom":natal_qi_sha_in_temple,
        "favorable_rescue_contact_atom":favorable_rescue_contact,
        "selected_geometry":None,"selected_group_binding":None,"exception_override":None,
        "complete_source_condition_evaluated":False,"event_outcome":None,"score":None,
    }


def overlap_stem_grid_counts(*, natal_policy: str) -> dict:
    """100 synthetic independent natal/annual stem pairs; not a cohort."""
    pairs=[recurrence_overlap_atoms(natal_stem=n,annual_stem=a,life_branch=None,
                                   natal_policy=natal_policy)
           for n in range(10) for a in range(10)]
    return {"pairs":len(pairs),
            "same_role_pair":sum(r["same_role_pair_candidate"] is True for r in pairs),
            "cross_role_any":sum(r["cross_role_any_candidate"] is True for r in pairs),
            "either_candidate":sum(r["same_role_pair_candidate"] is True or
                                   r["cross_role_any_candidate"] is True for r in pairs)}
