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



# Eight individually located worked examples, not a universal geometry rule.
# Branch indices are Rat=0; preserve the anomalous last example's target overlap.
CLAMP_FIXTURES = (
    ("tian_shang_tian_shi", "歲限", 1, "天傷", 0, "天使", 2, 262),
    ("chang_qu", "命", 1, "文昌", 2, "文曲", 0, 584),
    ("yang_tuo", "命/忌", 8, "擎羊", 9, "陀羅", 7, 701),
    ("kui_yue", "命", 4, "天魁", 3, "天鉞", 5, 723),
    ("zuo_you", "命", 1, "左輔", 0, "右弼", 2, 733),
    ("lu_quan", "命", 0, "祿", 11, "權", 1, 763),
    ("sun_moon", "財帛", 7, "太陽", 6, "太陰", 8, 804),
    ("jie_kong_anomaly", "命", 11, "劫", 0, "空", 11, 771),
)


def paired_flank_candidate(*, target_branch: int, actor_a_branch: int,
                           actor_b_branch: int) -> bool:
    """Compare supplied placements to the unordered bilateral-neighbor candidate."""
    for n,v in (("target",target_branch),("actor_a",actor_a_branch),("actor_b",actor_b_branch)):
        _branch(v,n)
    return {actor_a_branch,actor_b_branch}=={(target_branch-1)%12,(target_branch+1)%12}


def clamp_fixture_comparisons() -> list[dict]:
    """Return eight textual fixtures and geometry results; no outcomes."""
    rows=[]
    for key,role,target,a,ab,b,bb,line in CLAMP_FIXTURES:
        rows.append(dict(fixture_id=key,target_role=role,target_branch=target,
                         actor_a=a,actor_a_branch=ab,actor_b=b,actor_b_branch=bb,
                         source_url=WITNESSES["wikisource_vol3"]["url"],source_line=line,
                         reported_as_clamp=True,
                         paired_flank_candidate_match=paired_flank_candidate(target_branch=target,
                             actor_a_branch=ab,actor_b_branch=bb),
                         star_layer=None,event_outcome=None,score=None))
    return rows


# Source Vol II headings lines 58–69 supply this zero-indexed order; actual
# childhood verse (l304) supplies 1–6 and 15 only.
CHILDHOOD_LITERAL_PALACES = {1:0, 2:4, 3:5, 4:2, 5:10, 6:8, 15:0}


def childhood_literal_placement(age_ordinal: int) -> dict:
    """Recover only attested mnemonic slots, no actual age convention or interpolation."""
    if type(age_ordinal) is not int or not 1<=age_ordinal<=15:
        raise ValueError("age ordinal must be 1..15")
    return {"ordinal":age_ordinal,"named_house_index":CHILDHOOD_LITERAL_PALACES.get(age_ordinal),
            "age_convention":None,"event_outcome":None,"score":None}


def childhood_adjacent_endpoint_diagnostic() -> tuple[dict,dict]:
    """Both uninterrupted one-house continuations fail the age-15 anchor."""
    return tuple({"direction":d,"age6_house_index":8,"steps":9,
                  "candidate_age15_house_index":(8+9*d)%12,
                  "source_age15_house_index":0,"match":(8+9*d)%12==0}
                 for d in (1,-1))


__all__ = ["classify_zi_hour_ke", "compare_clamp_example", "CLAMP_FIXTURES",
           "paired_flank_candidate","clamp_fixture_comparisons","childhood_literal_placement",
           "childhood_adjacent_endpoint_diagnostic", "named_natal_house_geometry",
           "natal_jie_kong_coordinates","jie_kong_literal_fixture_reachability"]


def named_natal_house_geometry(life_branch: int) -> dict:
    """Vol II reverse allocation + Vol III named relation roles only."""
    _branch(life_branch, "life")
    role = {name:(life_branch-ordinal)%12 for name,ordinal in
            {"life":0,"wealth":4,"health":5,"movement":6,"servants":7,
             "career":8,"fortune":10}.items()}
    return {"role_branches":role,
            "life_named_three":tuple(role[k] for k in ("movement","wealth","career")),
            "life_named_arch_pair":tuple(role[k] for k in ("wealth","career")),
            "natal_tian_shang":role["servants"],"natal_tian_shi":role["health"],
            "midpoint_movement":role["movement"],
            "generic_contact_rule":None,"score":None}


def natal_jie_kong_coordinates(hour_branch: int) -> tuple[int,int]:
    """Vol II l210–214: both Pig at Rat hour, Jie forward, Kong reverse."""
    _branch(hour_branch, "birth hour branch")
    return (11+hour_branch)%12,(11-hour_branch)%12


def jie_kong_literal_fixture_reachability() -> dict:
    """Literal Vol III l771 versus the same-source natal candidate; no silent repair."""
    literal=(0,11)
    secondary=(0,10)
    return {"literal_pair":literal,
            "literal_natal_hours":tuple(h for h in range(12) if natal_jie_kong_coordinates(h)==literal),
            "secondary_quotation_pair":secondary,
            "secondary_natal_hours":tuple(h for h in range(12) if natal_jie_kong_coordinates(h)==secondary),
            "secondary_is_source_correction":False,
            "possible_natal_clamps":tuple((target,h) for target in range(12) for h in range(12)
                if paired_flank_candidate(target_branch=target,
                   actor_a_branch=natal_jie_kong_coordinates(h)[0],actor_b_branch=natal_jie_kong_coordinates(h)[1])),
            "actual_source_star_layer":None,"score":None}
