"""Source-separated Four Transformations and mobile star period overlays.

Transformations tag existing natal stars; they are not new placements.
Mobile stars have distinct branches. Do not merge natal and moving stars
with similar names, or count correlated witnesses as independent evidence.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Literal

from ziwei_annual_stars import LU_CUN_BRANCH_BY_STEM
from ziwei_calendar import CalendarCoordinates, calendar_snapshot
from ziwei_classical_cycles import ZiWeiCycleOutput
from ziwei_natal_core import NatalCore, TARGET_STARS, index, palace_stem, validate_ganzhi

TRANSFORMATIONS = ("lu", "quan", "ke", "ji")
# Source: Quanshu Volume II 安祿權科忌四星變化訣, SNDMP paragraphs 29–33.
_QUANSHU = (
    ("Lian Zhen", "Po Jun", "Wu Qu", "Tai Yang"),
    ("Tian Ji", "Tian Liang", "Zi Wei", "Tai Yin"),
    ("Tian Tong", "Tian Ji", "Wen Chang", "Lian Zhen"),
    ("Tai Yin", "Tian Tong", "Tian Ji", "Ju Men"),
    ("Tan Lang", "Tai Yin", "You Bi", "Tian Ji"),
    ("Wu Qu", "Tan Lang", "Tian Liang", "Wen Qu"),
    ("Tai Yang", "Wu Qu", "Tai Yin", "Tian Tong"),
    ("Ju Men", "Tai Yang", "Wen Qu", "Wen Chang"),
    ("Tian Liang", "Zi Wei", "Tian Fu", "Wu Qu"),
    ("Po Jun", "Ju Men", "Tai Yin", "Tan Lang"),
)


def _replace_rows(rows, changes):
    return tuple(changes.get(stem, row) for stem, row in enumerate(rows))


# Complete witnessed rows, no arbitrary Cartesian-product hybrid tables.
TRANSFORMATION_TABLES = {
    "quanshu_vol2_transcription": _QUANSHU,
    "iztro_southern_manual": _replace_rows(_QUANSHU, {
        8: ("Tian Liang", "Zi Wei", "Zuo Fu", "Wu Qu"),
    }),
    "ncc_manual": _replace_rows(_QUANSHU, {
        4: ("Tan Lang", "Tai Yin", "Tai Yang", "Tian Ji"),
        6: ("Tai Yang", "Wu Qu", "Tian Fu", "Tian Tong"),
    }),
    # Nanyang Hall seven-volume coarse electronic transcription, vol III.
    # The Geng Ji=Tian Xiang is unusual; no original page image verified.
    # Retain as a separately flagged exploratory literal transcription arm.
    "nanyang_7vol_transcription_provisional": _replace_rows(_QUANSHU, {
        6: ("Tai Yang", "Wu Qu", "Tian Tong", "Tian Xiang"),
    }),
}

KUI_YUE_TABLES = {
    "quanshu_literal_order": (
        (1, 7), (0, 8), (11, 10), (11, 10), (1, 7),
        (0, 8), (1, 7), (2, 6), (3, 5), (3, 5),
    ),
    "iztro_ncc_manual": (
        (1, 7), (0, 8), (11, 9), (11, 9), (1, 7),
        (0, 8), (1, 7), (6, 2), (3, 5), (3, 5),
    ),
}
# Ziweicn explicit placement tables, section 42; Wu and Ji repeat Bing
# and Ding. Counting ten distinct non-tomb branches would be incorrect.
FLOW_CHANG = (5, 6, 8, 9, 8, 9, 11, 0, 2, 3)
FLOW_QU = (9, 8, 6, 5, 6, 5, 3, 2, 0, 11)
HORSE = (2, 11, 8, 5, 2, 11, 8, 5, 2, 11, 8, 5)

def annual_chang_qu_contact_geometry(current_year_stem: int, anchor_branch: int) -> dict:
    """Modern Zhongzhou pair geometry; not a historical Quanshu outcome binding.

    The named Zhongzhou convention is explicit in Wang Tingzhi's attributed
    lecture transcription. Return distinct geometric sensitivities, without
    automatically interpreting the classical text's encounter predicate.
    """
    index(current_year_stem, 10, "current year stem")
    index(anchor_branch, 12, "explicit anchor")
    chang, qu = FLOW_CHANG[current_year_stem], FLOW_QU[current_year_stem]
    separation = min((chang-qu)%12, (qu-chang)%12)
    trine_opposition = {(anchor_branch+d)%12 for d in (0,4,6,8)}
    return {
        "source_arm": "modern_zhongzhou_flow_chang_qu",
        "current_year_stem": current_year_stem,
        "anchor_branch": anchor_branch,
        "chang_branch": chang,
        "qu_branch": qu,
        "pair_separation": separation,
        "pair_same_palace": separation == 0,
        "pair_opposite": separation == 6,
        "pair_trine": separation == 4,
        "either_at_anchor": anchor_branch in (chang,qu),
        "both_at_anchor": chang == qu == anchor_branch,
        "both_in_anchor_trine_opposition": chang in trine_opposition and qu in trine_opposition,
        "historical_qu_placement": None,
        "selected_encounter_predicate": None,
        "event_outcome": None,
        "score": None,
    }


Scope = Literal["decade", "annual", "month", "day", "hour"]


@dataclass(frozen=True)
class Transformation:
    kind: str
    natal_star: str
    branch: int | None
    natal_palace: int | None
    period_palace: int | None


@dataclass(frozen=True)
class MobileStar:
    star: str
    branch: int
    natal_palace: int
    period_palace: int


@dataclass(frozen=True)
class PeriodOverlay:
    scope: Scope
    stem: int
    branch: int
    period_life_branch: int
    transformation_witness: str
    kui_yue_witness: str
    include_flow_qu: bool
    transformations: tuple[Transformation, ...]
    mobile: tuple[MobileStar, ...]


def _palaces(palace_branches: tuple[int, ...]) -> dict[int, int]:
    if (len(palace_branches) != 12
        or any(type(b) is not int for b in palace_branches)
        or set(palace_branches) != set(range(12))):
        raise ValueError("expected twelve distinct natal branch positions")
    return {branch: palace for palace, branch in enumerate(palace_branches)}


def transformation_row(stem: int, witness: str) -> tuple[str, ...]:
    index(stem, 10, "transformation stem")
    if witness not in TRANSFORMATION_TABLES:
        raise ValueError("unknown transformation witness")
    return TRANSFORMATION_TABLES[witness][stem]


def bind_transformations(stem: int, witness: str, *,
                         natal_stars: Mapping[str, int],
                         palace_branches: tuple[int, ...],
                         period_life_branch: int) -> tuple[Transformation, ...]:
    """Partial maps preserve unknown branches as None; no invented star."""
    inverse = _palaces(palace_branches)
    index(period_life_branch, 12, "period Life branch")
    for name, branch in natal_stars.items():
        if name not in TARGET_STARS:
            raise ValueError("unrecognized natal transformation target")
        index(branch, 12, name)
    out = []
    for kind, star in zip(TRANSFORMATIONS, transformation_row(stem, witness)):
        branch = natal_stars.get(star)
        out.append(Transformation(kind, star, branch,
                                  inverse[branch] if branch is not None else None,
                                  (period_life_branch - branch) % 12 if branch is not None else None))
    return tuple(out)


def mobile_branches(stem: int, branch: int, *, kui_yue_witness: str,
                    include_flow_qu: bool) -> tuple[tuple[str, int], ...]:
    """Reuse natal placement rules with the declared period Gan-Zhi input."""
    validate_ganzhi(stem, branch)
    if kui_yue_witness not in KUI_YUE_TABLES:
        raise ValueError("unknown Kui/Yue witness")
    if type(include_flow_qu) is not bool:
        raise ValueError("explicit Boolean Flow Qu selection required")
    lu = LU_CUN_BRANCH_BY_STEM[stem]
    kui, yue = KUI_YUE_TABLES[kui_yue_witness][stem]
    result = (
        ("lu_cun", lu), ("qing_yang", (lu + 1) % 12), ("tuo_luo", (lu - 1) % 12),
        ("tian_kui", kui), ("tian_yue", yue), ("wen_chang", FLOW_CHANG[stem]),
        ("tian_ma", HORSE[branch]),
    )
    return result + (("wen_qu", FLOW_QU[stem]),) if include_flow_qu else result


def annual_jie_shen(current_year_branch: int) -> int:
    """Modern 年解, explicitly current-year keyed; not the legacy natal rule."""
    return (10 - index(current_year_branch, 12, "year branch")) % 12


def period_overlay(scope: Scope, stem: int, branch: int, *,
                   period_life_branch: int, natal_stars: Mapping[str, int],
                   palace_branches: tuple[int, ...], transformation_witness: str,
                   kui_yue_witness: str, include_flow_qu: bool,
                   include_mobile: bool = True,
                   mobile_star_names: tuple[str, ...] | None = None) -> PeriodOverlay:
    if scope not in ("decade", "annual", "month", "day", "hour"):
        raise ValueError("unknown period scope")
    inverse = _palaces(palace_branches)
    transformations = bind_transformations(
        stem, transformation_witness, natal_stars=natal_stars,
        palace_branches=palace_branches, period_life_branch=period_life_branch)
    if type(include_mobile) is not bool:
        raise ValueError("explicit Boolean mobile-star selection required")
    if mobile_star_names is not None:
        allowed_mobile = {"lu_cun", "qing_yang", "tuo_luo", "tian_kui",
                          "tian_yue", "wen_chang", "tian_ma", "wen_qu"}
        if (not isinstance(mobile_star_names, tuple)
            or len(set(mobile_star_names)) != len(mobile_star_names)
            or any(name not in allowed_mobile for name in mobile_star_names)):
            raise ValueError("invalid mobile-star selection")
        if "wen_qu" in mobile_star_names and not include_flow_qu:
            raise ValueError("Flow Qu requires the explicit Zhongzhou-school selection")
    if include_mobile or mobile_star_names is not None:
        candidates = dict(mobile_branches(
            stem, branch, kui_yue_witness=kui_yue_witness,
            include_flow_qu=include_flow_qu))
        selected = (tuple(candidates) if mobile_star_names is None
                    else mobile_star_names)
        mobile = tuple(MobileStar(name, candidates[name], inverse[candidates[name]],
                                  (period_life_branch - candidates[name]) % 12)
                       for name in selected if name in candidates)
    else:
        mobile = ()
    return PeriodOverlay(scope, stem, branch, period_life_branch,
                         transformation_witness, kui_yue_witness, include_flow_qu,
                         transformations, mobile)


@dataclass(frozen=True)
class TransitSnapshot:
    cycles: ZiWeiCycleOutput
    annual: PeriodOverlay
    decade: PeriodOverlay | None
    current_jie_shen_branch: int
    legacy_natal_jie_shen_branch: int


def transit_snapshot(coords: CalendarCoordinates, natal: NatalCore, *,
                     gender: str, decade_start_variant: str,
                     transformation_witness: str, kui_yue_witness: str,
                     include_flow_qu: bool) -> TransitSnapshot:
    """Use one coherent natal core for annual and decade overlays.

    Calendar witness/date coherence upstream is required; do not reuse a
    natal core built with a different stem convention.
    """
    if (natal.year_stem, natal.year_branch) != (coords.birth_stem, coords.birth_branch):
        raise ValueError("natal core and calendar coordinate years differ")
    cycles, stars, _, _, _ = calendar_snapshot(
        coords, natal_palace_branches=natal.palace_branches, gender=gender,
        five_element_bureau=natal.bureau, decade_start_variant=decade_start_variant,
        birth_lunar_month=natal.placement_month, birth_hour_branch=natal.hour_branch)
    args = dict(natal_stars=dict(natal.star_branches),
                palace_branches=natal.palace_branches,
                transformation_witness=transformation_witness,
                kui_yue_witness=kui_yue_witness, include_flow_qu=include_flow_qu)
    annual = period_overlay("annual", coords.current_stem, coords.current_branch,
                            period_life_branch=coords.current_branch, **args)
    b = cycles.decade_palace_branch
    decade = None if b is None else period_overlay(
        "decade", palace_stem(natal.year_stem, b), b, period_life_branch=b, **args)
    return TransitSnapshot(cycles, annual, decade,
                           annual_jie_shen(coords.current_branch), stars.jie_shen)


@dataclass(frozen=True)
class SubperiodGeometry:
    dou_jun: int
    month_life_branch: int
    day_life_branch: int
    hour_life_branch: int


def subperiod_geometry(annual_branch: int, natal: NatalCore, *,
                       effective_target_month: int, lunar_day: int,
                       hour_branch: int) -> SubperiodGeometry:
    """Iztro placement manual sections 45–47: lunar month/day/hour geometry.

    Calendar and leap-month policy supply the effective target month.
    This is placement only; it does not derive actual civil boundaries or
    day/hour Gan-Zhi. Do not substitute moving Life branch for a Gan-Zhi branch.
    """
    return ordinal_subperiod_geometry(annual_branch, natal.placement_month,
                                     natal.hour_branch,
                                     effective_target_month=effective_target_month,
                                     lunar_day=lunar_day, hour_branch=hour_branch)


def ordinal_subperiod_geometry(annual_branch: int, birth_month: int,
                               birth_hour_branch: int, *,
                               effective_target_month: int, lunar_day: int,
                               hour_branch: int) -> SubperiodGeometry:
    """Shared numeric kernel: edited Jielan Vol I (五) #zwjl-6-55..57
    explicitly supplies the same ordinal operations as Iztro. No calendar
    or leap-month policy is selected here; both month inputs are preselected.
    """
    index(annual_branch, 12, "annual branch")
    index(birth_hour_branch, 12, "birth hour branch")
    if type(birth_month) is not int or not 1 <= birth_month <= 12:
        raise ValueError("effective birth month must be 1..12")
    if type(effective_target_month) is not int or not 1 <= effective_target_month <= 12:
        raise ValueError("effective target month must be 1..12")
    if type(lunar_day) is not int or not 1 <= lunar_day <= 30:
        raise ValueError("target lunar day must be 1..30")
    index(hour_branch, 12, "target hour branch")
    dou_jun = (annual_branch - birth_month + 1 + birth_hour_branch) % 12
    month = (dou_jun + effective_target_month - 1) % 12
    day = (month + lunar_day - 1) % 12
    return SubperiodGeometry(dou_jun, month, day, (day + hour_branch) % 12)


def monthly_transformation_stem(annual_stem: int, natal: NatalCore, *,
                                effective_target_month: int, month_life_branch: int,
                                mode: Literal["five_tigers", "natal_palace_stem"]) -> int:
    """Two documented monthly Four Transformation stem readings.

    The palace-stem reading is an explicit natal-board interpretation of
    the manual's more general palace-stem wording, not a universal rule.
    """
    index(annual_stem, 10, "annual stem")
    index(month_life_branch, 12, "month Life branch")
    if type(effective_target_month) is not int or not 1 <= effective_target_month <= 12:
        raise ValueError("effective target month must be 1..12")
    if mode == "five_tigers":
        return (2 * (annual_stem % 5) + 2 + effective_target_month - 1) % 10
    if mode == "natal_palace_stem":
        return palace_stem(natal.year_stem, month_life_branch)
    raise ValueError("unknown monthly transformation stem reading")
