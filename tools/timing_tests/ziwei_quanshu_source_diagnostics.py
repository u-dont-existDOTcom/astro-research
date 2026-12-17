"""Source-level diagnostics for Quanshu ordinal time and one clamp example."""
from __future__ import annotations

from ziwei_quanshu_birth_branch_taboos import BRANCHES, WITNESSES, _branch


def classify_zi_hour_ke(ordinal: int, *, witness: str) -> dict:
    """Interpret a supplied ordinal 1..10, never derive it from a clock."""
    if type(ordinal) is not int or not 1 <= ordinal <= 10:
        raise ValueError("ordinal must be integer 1..10 within the source Zi hour")
    if not isinstance(witness, str) or witness not in WITNESSES:
        raise ValueError("explicit recognized witness required")
    upper = ordinal <= 5
    return {
        "ordinal": ordinal,
        "witness": witness,
        "source_url": ("https://www.chenshupaipan.com/books/1/3276.html" if witness == "nanyang_vol5"
                       else WITNESSES[witness]["url"]),
        "source_locator": ("Vol. III lines 241–245" if witness == "wikisource_vol3"
                           else "Vol. V section 49, line 9" if witness == "nanyang_vol5"
                           else "Vol. V lines 40–42"),
        "source_portion": (("上午刻" if upper else "下午刻") if witness == "wikisource_vol3"
                           else ("上五刻" if upper else "下五刻")),
        "classified_side_branch": "亥" if upper else "子",
        "textual_day_relation": "previous_night" if upper else "current_day",
        "ordinal_status": ("PARALLEL_WITNESS_NORMALIZATION" if witness == "wikisource_vol3"
                           else "EXPLICIT_FIVE_KE_PARTITION"),
        "civil_day_offset": None,
        "clock_minute_interval": None,
        "event_outcome": None,
        "score": None,
    }


def compare_clamp_example(*, tian_shang_branch: int, tian_shi_branch: int,
                          sui_limit_branch: int, witness: str) -> dict:
    """Compare one named worked example and separate circular-neighbor hypothesis.

    These are supplied placements, not natal or mobile star calculations.
    The direct example does not establish either general neighbor rule or
    interchangeability of the named stars, nor the layer of 歲限.
    """
    if not isinstance(witness, str) or witness not in WITNESSES:
        raise ValueError("explicit recognized witness required")
    labels = {
        name: _branch(value, name)
        for name, value in {"tian_shang_branch": tian_shang_branch,
                            "tian_shi_branch": tian_shi_branch,
                            "sui_limit_branch": sui_limit_branch}.items()
    }
    left = (sui_limit_branch - 1) % 12
    right = (sui_limit_branch + 1) % 12
    return {
        "witness": witness, "supplied_coordinates": labels,
        "source_url": ("https://www.chenshupaipan.com/books/1/3281.html" if witness == "nanyang_vol5"
                       else WITNESSES[witness]["url"]),
        "source_locator": ("Vol. III lines 259–262" if witness == "wikisource_vol3"
                           else "Vol. V section 50, line 6" if witness == "nanyang_vol5"
                           else "Vol. V lines 52–54"),
        "exact_named_example": (
            tian_shang_branch == 0 and sui_limit_branch == 1 and tian_shi_branch == 2),
        "external_named_neighbor_candidate": (
            tian_shang_branch == left and tian_shi_branch == right),
        "external_unordered_neighbor_candidate": (
            {tian_shang_branch, tian_shi_branch} == {left, right}),
        "candidate_status": "GENERALIZATION_NOT_SOURCE_ESTABLISHED",
        "star_layer": None, "sui_limit_role": None,
        "event_outcome": None, "score": None,
    }


__all__ = ["classify_zi_hour_ke", "compare_clamp_example"]
