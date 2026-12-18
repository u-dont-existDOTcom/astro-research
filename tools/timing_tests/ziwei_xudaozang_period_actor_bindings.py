"""Conditional period-actor bindings from 1607 Xudaozang, not a timing engine.

The unpunctuated period passage and the natal construction remain different
witnesses. A branch-name reading and a shared count-step reading are named
comparators, never selected as a source-wide placement algorithm.
"""
from __future__ import annotations

from tools.timing_tests.ziwei_xudaozang_18 import (
    BRANCH_INDEX, LIUHE_PARTNER, month_based_star_positions,
)
from tools.timing_tests.ziwei_xudaozang_hour_evidence import SourceLocator

_PERIOD = SourceLocator(167, (110, 111), (1475,))
_NATAL_QUARTET = SourceLocator(167, (29, 30), (209, 211, 233, 235))
_NATAL_CRY = SourceLocator(167, (31,), (241, 243))
_THREE_DAY = SourceLocator(167, (111,), (1477, 1479))
_THREE_DAY_PALACE = SourceLocator(167, (57,), (577,))
_QUARTET = ("天杖", "天异", "毛头", "天刃")


def _branch_or_none(branch: int | None) -> int | None:
    if branch is not None and (type(branch) is not int or not 0 <= branch < 12):
        raise ValueError("branch must be None or a branch index 0..11")
    return branch


def period_quartet_binding_diagnostic() -> dict[str, object]:
    """Conditional branch-pair readings, tested against every natal rotation.

    The scanned text groups 杖異寅申 and 毛巳刃亥. Pair-order and reversed
    pair-order for the first group are separately exposed. No fixed-placement
    reading, common counting index, or actor binding is selected.
    """
    yin, shen, si, hai = (BRANCH_INDEX[b] for b in "寅申巳亥")
    assignments = {
        "first_pair_in_printed_order": (yin, shen, si, hai),
        "first_pair_in_reversed_order": (shen, yin, si, hai),
    }
    rows = {}
    for name, positions in assignments.items():
        compatible_months = tuple(
            month for month in range(1, 13)
            if tuple(dict(month_based_star_positions(month))[actor] for actor in _QUARTET)
            == positions
        )
        rows[name] = {
            "conditional_positions": dict(zip(_QUARTET, positions)),
            "zhang_yi_opposite": (positions[0] - positions[1]) % 12 == 6,
            "mao_ren_opposite": (positions[2] - positions[3]) % 12 == 6,
            "compatible_natal_month_ordinals": compatible_months,
        }
    return {
        "period_locator": _PERIOD,
        "natal_locator": _NATAL_QUARTET,
        "period_branch_pair_candidates": rows,
        "branch_as_fixed_position_selected": None,
        "actor_binding_selected": None,
    }


def period_reverse_anchor_comparator(step: int | None) -> dict[str, object]:
    """Compare explicit 俱從午逆 / 刑酉姚丑亦逆 with the natal anchors.

    step is a caller-supplied displacement count of 0..11, not
    a birth month, age, day, time or period number. The named actor anchors
    for 刑 and 姚 are conditional on parsing adjacent branch tokens that way.
    """
    if step is not None and (type(step) is not int or not 0 <= step < 12):
        raise ValueError("step must be None or an integer in 0..11")
    def move(anchor: str, sign: int) -> int | None:
        return None if step is None else (BRANCH_INDEX[anchor] + sign * step) % 12
    period = {"common_wu": move("午", -1), "天刑": move("酉", -1),
              "天姚": move("丑", -1)}
    natal = {"天杖": move("子", -1), "天刑": move("酉", 1),
             "天姚": move("丑", 1)}
    return {
        "period_locator": _PERIOD,
        "natal_locator": SourceLocator(167, (29, 30, 31), (223, 233, 239)),
        "shared_step_comparator": step,
        "period_reverse_candidates": period,
        "natal_anchor_comparators": natal,
        "xing_same_coordinate": None if step is None else period["天刑"] == natal["天刑"],
        "yao_same_coordinate": None if step is None else period["天姚"] == natal["天姚"],
        "common_wu_actor_assignment_selected": None,
        "historical_count_index_selected": None,
    }


def period_small_cry_candidates(tai_sui_branch: int | None) -> dict[str, object]:
    """太歲合者小哭位, with a named conventional 六合 comparator only.

    Natal 天哭 uses a birth-year 合 relation and provides a 子/丑 example.
    The later passage names 小哭 and the Tai Sui anchor. No full 六合 table,
    exact annual example, opposite actor, or natal-to-period identity is
    supplied by the later passage.
    """
    branch = _branch_or_none(tai_sui_branch)
    return {
        "period_locator": _PERIOD,
        "natal_cry_locator": _NATAL_CRY,
        "tai_sui_branch": branch,
        "conventional_liuhe_candidate": None if branch is None else LIUHE_PARTNER[branch],
        "natal_cry_identity_selected": None,
        "he_relation_selected": None,
    }


def three_day_locus_evidence(
    *, auspicious_star_present: bool | None, in_migration_palace: bool | None,
) -> dict[str, object]:
    """Keep p111's star condition and migration emphasis independent.

    The text again treats 三日 as something that has stars; p57 writes
    三日官 in a high/strong context. No day-to-palace conversion is supplied.
    """
    for condition in (auspicious_star_present, in_migration_palace):
        if condition is not None and type(condition) is not bool:
            raise ValueError("condition must be bool or None")
    conditions = (auspicious_star_present, in_migration_palace)
    both = False if False in conditions else None if None in conditions else True
    return {
        "period_locator": _THREE_DAY,
        "palace_term_comparator_locator": _THREE_DAY_PALACE,
        "auspicious_star_condition": auspicious_star_present,
        "migration_palace_condition": in_migration_palace,
        "both_conditions": both,
        "three_day_definition_selected": None,
        "temporal_index_conversion_selected": None,
    }
