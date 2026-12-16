"""Coordinate-only calculations for the 1607 Xudaozang 18-Flying-Stars text.

This is a separate historical method, not the modern 14-major-star Zi Wei
engine. Ambiguous source rules remain explicit variants; this module does not
produce event outcomes or scores.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
BRANCH_INDEX = {name: i for i, name in enumerate(BRANCHES)}

YEAR_SEQUENCE_VERSE = (
    "紫微", "天虚", "天贵", "天印", "天寿", "天空",
    "红鸾", "天库", "天贯", "文昌", "天福", "天禄",
)
YEAR_SEQUENCE_PROSE = (
    "紫微", "虚", "实", "印", "寿", "空",
    "鸾", "库", "贯", "文", "福", "禄",
)
ANNUAL_SEQUENCE_A = (
    "太岁", "太阳", "丧门", "太阴", "官符", "死符",
    "岁破", "龙德", "白虎", "福星", "吊客", "病符",
)
ANNUAL_SEQUENCE_B = (
    "太岁", "太阳", "丧门", "大阴", "官符", "死符",
    "岁破", "龙德", "白虎", "福星", "吊客", "病符",
)

# Conventional 六合 pairs. The text gives 子丑 as its example but does not
# enumerate all twelve branches; this map is a separately declared convention.
LIUHE_PARTNER = {
    0: 1, 1: 0, 2: 11, 11: 2, 3: 10, 10: 3,
    4: 9, 9: 4, 5: 8, 8: 5, 6: 7, 7: 6,
}

Gender = Literal["male", "female"]
Polarity = Literal["yin", "yang"]
YearSequenceVariant = Literal["verse", "prose"]


def _branch(value: int, label: str) -> int:
    if type(value) is not int or not 0 <= value < 12:
        raise ValueError(f"{label} must be an integer branch index in 0..11")
    return value


def _month(value: int) -> int:
    if type(value) is not int or not 1 <= value <= 12:
        raise ValueError("birth_lunar_month must be an integer in 1..12")
    return value



STEMS = ("甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸")

def stem_polarity_variants(stem: int) -> dict[str, str | None]:
    """Expose the 1607 text's reversed/ambiguous stem-polarity readings.

    The NLC scan p.32 prints 甲丙戊庚王 as Yin and 乙丁己辛癸 as Yang. 王 may be
    壬; the standard Heavenly-Stem polarity table is the opposite. No default
    is selected for the timing engine.
    """
    if type(stem) is not int or not 0 <= stem < 10:
        raise ValueError("stem must be an integer in 0..9")
    name = STEMS[stem]
    source_raw = (
        "yin" if name in {"甲", "丙", "戊", "庚"}
        else "yang" if name in {"乙", "丁", "己", "辛", "癸"}
        else None
    )
    source_if_wang_is_ren = "yin" if name == "壬" else source_raw
    standard = "yang" if name in {"甲", "丙", "戊", "庚", "壬"} else "yin"
    return {
        "source_literal_raw": source_raw,
        "source_literal_if_王_is_壬": source_if_wang_is_ren,
        "conventional_standard": standard,
    }

def year_based_star_positions(
    birth_year_branch: int,
    *,
    sequence_variant: YearSequenceVariant = "verse",
) -> tuple[tuple[str, int], ...]:
    """Place the 12 year-based names from 未-as-子 to the natal year branch.

    The text says to place 紫微 at the branch reached by counting forward from
    未, then reverse-place the remaining names one per branch. The verse uses
    天贵; the prose 起紫微例 uses 实. Both arms are retained.
    """
    year = _branch(birth_year_branch, "birth_year_branch")
    if sequence_variant == "verse":
        names = YEAR_SEQUENCE_VERSE
    elif sequence_variant == "prose":
        names = YEAR_SEQUENCE_PROSE
    else:
        raise ValueError("sequence_variant must be 'verse' or 'prose'")
    ziwei_branch = (BRANCH_INDEX["未"] + year) % 12
    return tuple((name, (ziwei_branch - offset) % 12)
                 for offset, name in enumerate(names))


def month_based_star_positions(
    birth_lunar_month: int,
) -> tuple[tuple[str, int], ...]:
    """Place Tian Zhang/Yi/Mao/Ren, Tian Xing and Tian Yao by lunar month."""
    month = _month(birth_lunar_month)
    tianzhang = (BRANCH_INDEX["子"] - (month - 1)) % 12
    return (
        ("天杖", tianzhang),
        ("天异", (tianzhang - 1) % 12),
        ("毛头", (tianzhang - 2) % 12),
        ("天刃", (tianzhang - 3) % 12),
        ("天刑", (BRANCH_INDEX["酉"] + month - 1) % 12),
        ("天姚", (BRANCH_INDEX["丑"] + month - 1) % 12),
    )


def tian_ku_branch(birth_year_branch: int) -> int:
    """Return the 六合 partner branch for Tian Ku, preserving the source scope."""
    year = _branch(birth_year_branch, "birth_year_branch")
    return LIUHE_PARTNER[year]


def life_palace_branch(
    tianzhang_branch: int,
    birth_hour_branch: int,
) -> int:
    """Implement the Volume I verse's forward counting rule.

    Assign the natal double-hour label to Tian Zhang's palace, then count
    forward in both palace and hour labels until the hour label 卯 is reached.
    NLC 167 PDF p.29 states the anchor/direction/target; p.31's worked count
    places 申 at 子 and reaches 卯 at 未. The preceding 印時 glyph is printed
    as such, not silently normalized to 寅. This coordinate rule follows the
    verse and explicit count, and does not resolve raw historical clock inputs.
    """
    start = _branch(tianzhang_branch, "tianzhang_branch")
    hour = _branch(birth_hour_branch, "birth_hour_branch")
    return (start + BRANCH_INDEX["卯"] - hour) % 12


def body_palace_branch(
    tianzhang_branch: int,
    lunar_day: int,
    birth_hour_branch: int,
) -> int:
    """Return the source-composed Body-palace branch from Tian Zhang.

    One palace is counted backward per 2.5 lunar days. On days 3, 8, 13, 18,
    23 and 28, the transition occurs at 未 rather than 午. Branch indexes use
    Rat=0, Horse=6, Goat=7. This is a historical branch/ke rule, not a modern
    minute conversion.
    """
    start = _branch(tianzhang_branch, "tianzhang_branch")
    hour = _branch(birth_hour_branch, "birth_hour_branch")
    if type(lunar_day) is not int or not 1 <= lunar_day <= 30:
        raise ValueError("lunar_day must be an integer in 1..30")
    half_day_after_noon = 1 if hour >= BRANCH_INDEX["未"] else 0
    palace_steps = (2 * (lunar_day - 1) + half_day_after_noon) // 5
    return (start - palace_steps) % 12


def major_limit_branch(
    life_branch: int,
    gender: Gender,
    birth_year_polarity: Polarity,
    decade_index: int,
) -> int:
    """Place the 10-year major limit from the 1607 source's two directions.

    Yang male/Yin female: Life palace forward. Yin male/Yang female: fixed Shen
    branch backward. The caller supplies polarity explicitly because the text's
    printed ten-stem polarity list conflicts with the conventional classification.
    decade_index=0 denotes the starting palace; the age boundary is not inferred.
    """
    life = _branch(life_branch, "life_branch")
    if gender not in ("male", "female"):
        raise ValueError("gender must be 'male' or 'female'")
    if birth_year_polarity not in ("yin", "yang"):
        raise ValueError("birth_year_polarity must be 'yin' or 'yang'")
    if type(decade_index) is not int or decade_index < 0:
        raise ValueError("decade_index must be a non-negative integer")
    forward = ((gender == "male" and birth_year_polarity == "yang")
               or (gender == "female" and birth_year_polarity == "yin"))
    if forward:
        start, direction = life, 1
    else:
        start, direction = BRANCH_INDEX["申"], -1
    return (start + direction * decade_index) % 12


def small_fortune_contract(
    gender: Gender,
    birth_year_polarity: Polarity,
    life_branch: int,
    body_branch: int,
) -> dict[str, object]:
    """Return the source's 小运 rule without inventing the ambiguous second arm."""
    life = _branch(life_branch, "life_branch")
    body = _branch(body_branch, "body_branch")
    if gender not in ("male", "female"):
        raise ValueError("gender must be 'male' or 'female'")
    if birth_year_polarity not in ("yin", "yang"):
        raise ValueError("birth_year_polarity must be 'yin' or 'yang'")
    first_arm = ((gender == "male" and birth_year_polarity == "yang")
                 or (gender == "female" and birth_year_polarity == "yin"))
    if first_arm:
        return {
            "status": "SOURCE_RULE_MAPPED",
            "start_branch": BRANCH_INDEX["申"],
            "direction": -1,
            "resolution": "one palace per year",
            "life_branch": life,
            "body_branch": body,
        }
    return {
        "status": "UNRESOLVED_SOURCE_WORDING",
        "start_branch_candidates": {"Life": life, "Body": body},
        "direction": None,
        "resolution": "one palace per year",
        "raw_source_phrase": "从命宫身，数，一年一宫",
    }


def annual_star_sequence(variant: Literal["太阴", "大阴"] = "太阴") -> tuple[str, ...]:
    """Return the source's ordered annual-star names; placement anchor unresolved."""
    if variant == "太阴":
        return ANNUAL_SEQUENCE_A
    if variant == "大阴":
        return ANNUAL_SEQUENCE_B
    raise ValueError("variant must be '太阴' or '大阴'")

def annual_star_positions(
    tai_sui_branch: int,
    *,
    variant: Literal["太阴", "大阴"],
) -> tuple[tuple[str, int], ...]:
    """Forward sequence from an explicitly supplied Tai Sui branch.

    NLC Vol I pp.28 and 33 print 順排; anchor remains an explicit input.
    The separate Qing calendar comparator (Xieji Bianfangshu vol.9 p.64)
    directly supports using the current-year branch as a candidate but does
    not make the 1607 edition's implicit anchor a proven rule. No date
    boundary or source variant is selected by this function.
    """
    start = _branch(tai_sui_branch, "tai_sui_branch")
    return tuple((name, (start + step) % 12)
                 for step, name in enumerate(annual_star_sequence(variant)))


def annual_year_branch_candidate(
    current_year_branch: int, *, variant: Literal["太阴", "大阴"],
) -> dict[str, object]:
    """A named historical-comparator candidate, not a default Xudaozang anchor."""
    year = _branch(current_year_branch, "current_year_branch")
    return {
        "status": "EXTERNAL_HISTORICAL_COMPARATOR_CANDIDATE",
        "anchor_basis": "Xieji Bianfangshu vol.9 table, PDF p.64",
        "star_positions": annual_star_positions(year, variant=variant),
        "year_boundary": "caller_supplied_not_inferred",
    }


def small_fortune_branches(
    gender: Gender, birth_year_polarity: Polarity,
    life_branch: int, body_branch: int, year_index: int,
) -> dict[str, int]:
    """One palace per supplied year index (Vol I p.32).

    The first arm is source-explicit. For the ambiguous second arm return
    four labeled candidate interpretations, not one silently chosen path.
    An index of zero means the stated/hypothesized start, not a civil age.
    """
    if type(year_index) is not int or year_index < 0:
        raise ValueError("year_index must be a nonnegative integer")
    contract = small_fortune_contract(gender, birth_year_polarity,
                                      life_branch, body_branch)
    if contract["status"] == "SOURCE_RULE_MAPPED":
        return {"source_explicit_shen_reverse":
                (contract["start_branch"] - year_index) % 12}
    return {
        f"hypothesis_{name.lower()}_{label}": (branch + direction * year_index) % 12
        for name, branch in contract["start_branch_candidates"].items()
        for label, direction in (("forward", 1), ("reverse", -1))
    }


def opposite_branch(branch: int) -> int:
    """Six-branch opposition, as exemplified by Leo/Aquarius in Vol I pp.34–35.

    The same-edition zodiac table (Vol I pp.26–27) explicitly labels 午 as
    獅子 and 子 as 寶瓶; the contemporary Gujin Lüli Kao vol.28 is independent
    corroboration. No generic 照 or 拱 equivalence is inferred.
    """
    return (_branch(branch, "branch") + 6) % 12


def gong_trine_comparator_candidate(reference_branch: int, star_branch: int) -> dict[str, object]:
    """Historical cross-tradition 三合曰拱 candidate; never generic 照.

    The Zhang Guo Xing Zong passage calls a Three Harmony relation gong.
    This is explicit candidate geometry from another source, not a proven
    equivalence for every Xudaozang contact phrase or the source's star layer.
    """
    a = _branch(reference_branch, "reference_branch")
    b = _branch(star_branch, "star_branch")
    return {"status": "EXTERNAL_LEXICAL_COMPARATOR_CANDIDATE",
            "trine_partner": (b - a) % 12 in (4, 8),
            "source_contact_equivalence": "NOT_ESTABLISHED_FOR_XUDAOZANG"}


def yun_limit_star_placement_contract(
    supplied_xiaoxian_branch: int, gender: Gender, birth_year_polarity: Polarity,
    natal_life_branch: int,
) -> dict[str, object]:
    """Separate 運限定論 (Vol I p.110), not 起小運例 on p.32.

    Its explicitly named small-limit opposition and sex/polarity direction
    concern the one-star-per-palace layout. Whether the direction also
    governs the small-limit cycle itself is not established; this contract
    supplies the coordinate only, not a full star-placement sequence or age.
    """
    small = _branch(supplied_xiaoxian_branch, "supplied_xiaoxian_branch")
    life = _branch(natal_life_branch, "natal_life_branch")
    if gender not in ("male", "female"):
        raise ValueError("gender must be 'male' or 'female'")
    if birth_year_polarity not in ("yin", "yang"):
        raise ValueError("birth_year_polarity must be 'yin' or 'yang'")
    forward = ((gender == "male" and birth_year_polarity == "yang")
               or (gender == "female" and birth_year_polarity == "yin"))
    return {
        "status": "SOURCE_ANCHOR_AND_LAYOUT_DIRECTION_ONLY",
        "named_xiaoxian_start_branch": life,
        "supplied_xiaoxian_branch": small,
        "opposed_layout_start_branch": opposite_branch(small),
        "layout_direction": 1 if forward else -1,
        "cycle_direction": None,
        "cycle_rate": None,
        "star_sequence_status": "UNRESOLVED_PROSE",
    }


__all__ = [
    "BRANCHES", "BRANCH_INDEX", "YEAR_SEQUENCE_VERSE", "YEAR_SEQUENCE_PROSE",
    "ANNUAL_SEQUENCE_A", "ANNUAL_SEQUENCE_B", "year_based_star_positions",
    "month_based_star_positions", "tian_ku_branch", "life_palace_branch", "body_palace_branch",
    "major_limit_branch", "small_fortune_contract", "annual_star_sequence",
    "stem_polarity_variants", "annual_star_positions", "annual_year_branch_candidate",
    "small_fortune_branches", "opposite_branch", "yun_limit_star_placement_contract",
    "gong_trine_comparator_candidate", "natal_prose_dignity_status",
    "natal_prose_dignity_evidence", "preferred_place_summary_evidence",
    "longchi_fengge_positions", "santai_bazuo_position_candidates",
    "xudaozang_sanfang_trine_candidate", "birth_year_age_palm_residue_candidate",
    "xudaozang_sizheng_house_candidate", "xudaozang_zodiac_table_evidence",
    "xudaozang_branch_chart_layout_evidence",
]


def natal_prose_dignity_status(star: str, branch: int) -> str | None:
    """Return one explicit scan-checked opening-prose status, or unknown.

    Do not confuse this partial historical witness with table/verse statuses
    or turn unlisted branches into unfavorable conditions.
    """
    import json
    from pathlib import Path

    name = BRANCHES[_branch(branch, "branch")]
    registry = Path(__file__).with_name("ziwei_xudaozang_18_flying_stars.json")
    rows = json.loads(registry.read_text(encoding="utf-8"))["natal_prose_dignity_checks"]["rows"]
    matches = [
        status for row in rows if row["star"] == star
        for status, branches in row["explicit_branch_statuses"].items()
        if name in branches
    ]
    if len(matches) > 1:
        raise ValueError("conflicting opening-prose status evidence")
    return matches[0] if matches else None

def natal_prose_dignity_evidence(star: str, branch: int) -> dict[str, object]:
    """Keep the explicit status and unresolved combined status groups distinct.

    A combined group does not establish either individual status; no status
    or adverse interpretation follows from a missing entry.
    """
    import json
    from pathlib import Path

    name = BRANCHES[_branch(branch, "branch")]
    registry = Path(__file__).with_name("ziwei_xudaozang_18_flying_stars.json")
    rows = json.loads(registry.read_text(encoding="utf-8"))["natal_prose_dignity_checks"]["rows"]
    row = next((r for r in rows if r["star"] == star), None)
    groups = () if row is None else tuple(
        tuple(g["status_labels"]) for g in row.get("combined_status_groups", ())
        if name in g["branches"]
    )
    return {
        "star": star, "branch": branch,
        "explicit_individual_status": natal_prose_dignity_status(star, branch),
        "unallocated_status_groups": groups,
        "source_locator": None if row is None else {
            "source_id": row["source_id"], "pdf_page_1_based": row["pdf_page_1_based"],
            "raw_wikitext_line_1_based": row["raw_wikitext_line_1_based"],
        },
        "status": "PARTIAL_OPENING_PROSE_WITNESS_ONLY",
    }


def preferred_place_summary_evidence(row_id: str, branch: int) -> dict[str, object]:
    """Expose selected positive mention per source group, never union groups.

    The caller must identify the exact registered row (not a guessed star
    alias). A True is explicit membership in a selected normalized list;
    None means no positive mention in that list, not unfavorable. Combined
    source headings stay combined. This is not an individual dignity lookup.
    """
    import json
    from pathlib import Path

    name = BRANCHES[_branch(branch, "branch")]
    registry = Path(__file__).with_name("ziwei_xudaozang_18_flying_stars.json")
    witness = json.loads(registry.read_text(encoding="utf-8"))["preferred_place_summary_witness"]
    rows = [row for row in witness["rows"] if row["row_id"] == row_id]
    if len(rows) != 1:
        raise ValueError("exact registered preferred-place row_id required")
    row = rows[0]
    return {
        "row_id": row_id,
        "source_group": row["source_group"],
        "branch": branch,
        "positive_mentions_by_group": tuple(
            True if name in group else None
            for group in row["selected_normalized_branch_groups"]
        ),
        "unresolved_printed_glyphs": tuple(row["unresolved_printed_glyphs"]),
        "source_locator": {
            "source_id": witness["source_id"],
            "pdf_page_1_based": row["pdf_page_1_based"],
            "raw_wikitext_lines_1_based": tuple(row["raw_wikitext_lines_1_based"]),
        },
        "status": "SELECTED_PREFERRED_GROUP_WITNESS_ONLY",
    }

def longchi_fengge_positions(birth_hour_branch: int) -> dict[str, int]:
    """Vol I p40: 龍池, 鳳閣, birth-hour-based placement for both sexes.

    Start at 辰 and 戌 respectively, assign 子 there, and count forward
    and backward respectively to the supplied birth hour. No civil-time
    or hour-boundary mapping is implied.
    """
    hour = _branch(birth_hour_branch, "birth_hour_branch")
    return {"龙池": (BRANCH_INDEX["辰"] + hour) % 12,
            "凤阁": (BRANCH_INDEX["戌"] - hour) % 12}


def santai_bazuo_position_candidates(
    birth_lunar_month: int, birth_lunar_day: int,
) -> dict[str, object]:
    """Vol I pp38–39: month start and forward count are explicit.

    The day count restarts at 初一; its direction is not separately
    specified. Expose the inherited-forward reading and reverse hypothesis
    independently for each star, rather than import modern 八座 rules.
    Lunar day/month inputs are already resolved; leap-month policy is
    not supplied by this passage.
    """
    month = _month(birth_lunar_month)
    if type(birth_lunar_day) is not int or not 1 <= birth_lunar_day <= 30:
        raise ValueError("birth_lunar_day must be an integer in 1..30")
    result = {}
    for star, anchor in (("三台", "戌"), ("八座", "辰")):
        start = (BRANCH_INDEX[anchor] + month - 1) % 12
        result[star] = {
            "month_count_end_branch": start,
            "inherited_forward_day": (start + birth_lunar_day - 1) % 12,
            "reverse_day_hypothesis": (start - birth_lunar_day + 1) % 12,
        }
    return {"star_candidates": result,
            "status": "DAY_DIRECTION_NOT_SEPARATELY_STATED",
            "source_id": "nlc_xudaozang_vol167", "pdf_pages_1_based": (38, 39)}


def xudaozang_sanfang_trine_candidate(
    reference_branch: int, star_branch: int,
) -> dict[str, object]:
    """Source-internal evidence for 三方 and 三合-qualified 拱, not all contacts.

    Vol III pp52–53 gives 亥卯三方 (a four-branch separation); p57
    uses 三合-qualified 拱, without specifying star-target coordinates.
    Generalize the 4/8 modular relation only as a named coordinate candidate.
    The complete 三方 triple, target identity, layers, 正照 and 傍照
    are not established by these anchors.
    """
    a = _branch(reference_branch, "reference_branch")
    b = _branch(star_branch, "star_branch")
    return {"trine_partner": (b - a) % 12 in (4, 8),
            "status": "SOURCE_INTERNAL_TRINE_COORDINATE_CANDIDATE",
            "source_locator": {"source_id": "nlc_xudaozang_vol169",
                               "pdf_pages_1_based": (52, 53, 57),
                               "raw_wikitext_lines_1_based": (2933, 2997)},
            "generic_contact_equivalence": "NOT_ESTABLISHED",
            "target_or_star_layer": None}

def birth_year_age_palm_residue_candidate(birth_cycle_index: int) -> dict[str, object]:
    """Reconstruct the six decade anchors of 推論生歲掌法 (Vol I pp9–10).

    Index 0 denotes 甲子; 1 乙丑, etc. All six stated anchors fit one
    reverse sixty-pair residue. The incomplete prose does not tell us
    which current year or actual age convention to use.
    """
    if type(birth_cycle_index) is not int or not 0 <= birth_cycle_index < 60:
        raise ValueError("birth_cycle_index must be an integer in 0..59")
    return {
        "age_residue_mod_60": (20 - birth_cycle_index) % 60,
        "status": "SIX_DECADE_ANCHOR_RECONSTRUCTION_ONLY",
        "absolute_age": None, "current_year_anchor": None,
        "age_convention": None,
        "source_locator": {"source_id": "nlc_xudaozang_vol167",
                           "pdf_pages_1_based": (9, 10),
                           "raw_wikitext_lines_1_based": (61, 63, 65, 67, 69, 71)},
    }

def xudaozang_sizheng_house_candidate(life_branch: int) -> dict[str, object]:
    """Four named angular houses in Vol II p27, numbered in Vol I.

    Literal source house indices 1,4,7,10 are known. If the numbered
    houses occupy consecutive branches, either direction gives steps
    of three from Life. Keep their labeled assignments in both variants;
    do not identify this candidate with modern opposition-plus-trines.
    """
    life = _branch(life_branch, "life_branch")
    numbers = {"命宫":1, "田宅":4, "妻妾":7, "官禄":10}
    variants = {
        label: {house: (life + sign*(num-1)) % 12 for house,num in numbers.items()}
        for label, sign in (("forward_consecutive",1),("reverse_consecutive",-1))
    }
    return {"source_house_numbers": numbers,
            "branch_map_candidates": variants,
            "common_branch_group": tuple(sorted(variants["forward_consecutive"].values())),
            "status": "SOURCE_HOUSE_GROUP_CONSECUTIVE_BRANCH_CANDIDATE",
            "generic_contact_equivalence": "NOT_ESTABLISHED"}


def _zodiac_table_witness() -> dict[str, object]:
    import json
    from pathlib import Path

    registry = Path(__file__).with_name("ziwei_xudaozang_18_flying_stars.json")
    return json.loads(registry.read_text(encoding="utf-8"))[
        "contact_geometry_evidence"]["internal_zodiac_table_witness"]


def xudaozang_zodiac_table_evidence(branch: int) -> dict[str, object]:
    """Direct Vol I pp26–27 chart labels; not an outcome or contact selector.

    Preserve diplomatic glyphs, normalized names and the modern English
    correspondence separately. The competing Vol III p19 丑/金牛 heading
    disagrees with the table, so expose that conflict for both implicated
    branches without silently choosing which source statement is authoritative.
    """
    branch_name = BRANCHES[_branch(branch, "branch")]
    witness = _zodiac_table_witness()
    row = next(row for row in witness["rows"] if row["branch"] == branch_name)
    conflict = witness["competing_heading"] if branch_name in ("丑", "酉") else None
    return {
        **row,
        "status": witness["status"],
        "source_id": witness["source_id"],
        "competing_heading": conflict,
        "functional_house_allocation_direction": None,
        "generic_contact_equivalence": "NOT_ESTABLISHED",
        "prediction_default": None,
    }


def xudaozang_branch_chart_layout_evidence() -> dict[str, object]:
    """Return the two scan-specific grids without selecting house direction.

    The increasing earthly-branch order is clockwise in both diagrams,
    but the printed branch layouts are rotated relative to each other and
    contain no functional house labels. No temporal or natal house-allocation
    direction is inferred from their graphical orientation.
    """
    witness = _zodiac_table_witness()
    return {
        "status": "DIRECT_PRIMARY_SCAN_LAYOUT_ONLY",
        "layouts": witness["chart_layouts"],
        "functional_house_allocation_direction": None,
        "prediction_default": None,
    }
