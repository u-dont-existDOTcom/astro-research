"""Source-local Quanshu timing-condition diagnostics; never forecast outcomes.

Two digital text witnesses, not a critical edition. Explicitly supplied star
layers/contacts and period coordinates are hypotheses, not text-established
implementations. Missing input is unknown rather than a negative event.
"""
from __future__ import annotations

WITNESSES = {
    "wikisource_vol2": "https://zh.wikisource.org/wiki/紫微斗數全書/卷二",
    "shidian_vol3": "https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh",
}
SHIDIAN = "https://www.shidianguji.com/zh/book/SDZJ0170/chapter/"
GEOMETRIES = {
    "same_palace_hypothesis": {0},
    "same_trine_opposition_hypothesis": {0, 4, 6, 8},
}
LAYERS = {"natal", "major_limit", "minor_limit", "annual", "monthly"}
# Source outcome labels are textual hypotheses, not measured effects.
DOU_JUN = {
    "wealth": (1402, "1jvzop13hxgqx", 47, "month",
               ("financial_gain",), ("financial_loss", "financial_dispute")),
    "property": (1557, "1jvzop13hz7yh", 46, "year",
                 ("property_gain",), ("property_loss",)),
    "fortune": (1586, "1jvzop13hzkll", 47, "year",
                ("tranquility",), ("unrest",)),
}


def _branch(value: int | None) -> int | None:
    if value is not None and (type(value) is not int or not 0 <= value < 12):
        raise ValueError("branch must be None or an integer 0..11")
    return value


def _tri(value: bool | None) -> bool | None:
    if value is not None and type(value) is not bool:
        raise ValueError("a contact atom must be True, False, or None")
    return value


def _and(*values: bool | None) -> bool | None:
    if False in values:
        return False
    return None if None in values else True


def _contact(actor: int | None, target: int | None, geometry: str) -> bool | None:
    if actor is None or target is None:
        return None
    return (actor - target) % 12 in GEOMETRIES[geometry]


def transformation_limit_diagnostic(
    *, witness: str, layer: str, geometry: str,
    hua_lu_branch: int | None, hua_ji_branch: int | None,
    major_branch: int | None, minor_branch: int | None, tai_sui_branch: int | None,
) -> dict:
    """Compare explicit period contacts. Keep narrow palace verse separate.

    The source does not settle the transformation layer, general contact
    geometry, how favorable exceptions override adverse passages, or whether
    combined-limit prose demands simultaneous contact. The AND arm is an
    explicit interpretation of the combined clauses, not a default.
    """
    if witness not in WITNESSES or layer not in LAYERS or geometry not in GEOMETRIES:
        raise ValueError("explicit recognized witness, layer and geometry required")
    for v in (hua_lu_branch, hua_ji_branch, major_branch, minor_branch, tai_sui_branch):
        _branch(v)
    loc = (1222, 1263, 1276) if witness == "wikisource_vol2" else (877, 919, 930)
    lu_minor = ("official_advancement",) if witness == "wikisource_vol2" else (
        "official_advancement", "financial_gain")
    contact = lambda actor, target: _contact(actor, target, geometry)
    def row(key, scope, line, condition, claims, narrow=False):
        return dict(clause_id=key, source_line=line, scope=scope,
                    condition_candidate=condition, source_claims=claims,
                    geometry="literal_in_palace" if narrow else geometry,
                    event_outcome=None, score=None)
    rows = (
        row("hua_lu_minor", "minor_limit_year", loc[0], contact(hua_lu_branch, minor_branch), lu_minor),
        row("hua_lu_major", "major_limit_decade", loc[0], contact(hua_lu_branch, major_branch), ("general_favor",)),
        row("hua_ji_minor", "minor_limit_year", loc[1], contact(hua_ji_branch, minor_branch), ("insufficiency",)),
        row("hua_ji_major", "major_limit_decade", loc[1], contact(hua_ji_branch, major_branch), ("general_setback",)),
        row("hua_ji_combined", "annual_with_both_limits", loc[1],
            _and(*(contact(hua_ji_branch, b) for b in (major_branch, minor_branch, tai_sui_branch))),
            ("compounded_setback",)),
        row("hua_ji_both_palaces", "combined_limits_no_extra_year_assertion", loc[2],
            _and(*(_contact(hua_ji_branch, b, "same_palace_hypothesis") for b in (major_branch, minor_branch))),
            ("household_disruption", "loss_of_office_if_official"), True),
    )
    return dict(witness=witness, source_url=WITNESSES[witness], layer=layer,
                geometry=geometry, rows=rows, exceptions_resolved=False,
                complete_source_condition_evaluated=False, event_outcome=None, score=None)


def hua_ji_named_exception_atoms(*, transformed_star: str | None, star_branch: int | None,
                                  birth_stem: str | None, water_person: bool | None) -> dict:
    """Textual exceptions in both witness prose; no global cancellation rule.

    Water-person basis is caller-supplied; it is not silently mapped to a bureau,
    birth-year Na Yin, or other element system.
    """
    _branch(star_branch)
    _tri(water_person)
    if birth_stem is not None and (not isinstance(birth_stem, str) or
                                   birth_stem not in tuple("甲乙丙丁戊己庚辛壬癸")):
        raise ValueError("birth stem must be an exact stem or None")
    if transformed_star is not None and (not isinstance(transformed_star, str) or not transformed_star.strip()):
        raise ValueError("supply a canonical star label or None")
    def equal(value, expected):
        return None if value is None else value == expected
    def in_branches(indices):
        return None if star_branch is None else star_branch in indices
    atoms = {
        "tian_tong_dog_ding": _and(equal(transformed_star, "天同"), in_branches({10}), equal(birth_stem, "丁")),
        "ju_men_dragon_xin": _and(equal(transformed_star, "巨門"), in_branches({4}), equal(birth_stem, "辛")),
        "tai_yang_named_branches": _and(equal(transformed_star, "太陽"), in_branches({2,3,4,5,6})),
        "tai_yin_named_branches": _and(equal(transformed_star, "太陰"), in_branches({9,10,11,0})),
        "lian_zhen_pig_water_person": _and(equal(transformed_star, "廉貞"), in_branches({11}), water_person),
    }
    return dict(atoms=atoms, overriding_effect=None, source_locator="Wikisource II line 1263; Shidian III line 919",
                event_outcome=None, score=None)


def dou_jun_palace_diagnostic(*, witness: str, palace: str, coordinate_basis: str,
                             dou_jun_branch: int | None, palace_branch: int | None,
                             favorable_contact: bool | None, adverse_contact: bool | None,
                             layer: str, contact_hypothesis: str) -> dict:
    """Three bounded outcome-scope arms; no inferred classification or weights.

    Palace-heading attribution and seed/cursor allocation are explicit
    candidate bindings. Contact atoms are supplied from the named layer and
    hypothesis, not inferred from each other or from an arbitrary star table.
    """
    if witness not in WITNESSES or palace not in DOU_JUN or layer not in LAYERS:
        raise ValueError("explicit recognized witness, palace and star layer required")
    if coordinate_basis not in {"first_month_seed_hypothesis", "monthly_cursor_hypothesis"}:
        raise ValueError("explicit coordinate basis required")
    if contact_hypothesis not in GEOMETRIES:
        raise ValueError("explicit contact hypothesis required")
    _branch(dou_jun_branch)
    _branch(palace_branch)
    _tri(favorable_contact)
    _tri(adverse_contact)
    line, sid, sline, scope, good, bad = DOU_JUN[palace]
    expected = "monthly_cursor_hypothesis" if scope == "month" else "first_month_seed_hypothesis"
    same = _contact(dou_jun_branch, palace_branch, "same_palace_hypothesis")
    aligned = coordinate_basis == expected
    result = dict(
        palace=palace, source_outcome_scope=scope, coordinate_basis=coordinate_basis,
        scope_arm_compatible=aligned, same_palace_candidate=same,
        favorable_condition_candidate=_and(same, favorable_contact) if aligned else None,
        adverse_condition_candidate=_and(same, adverse_contact) if aligned else None,
        favorable_source_claims=good, adverse_source_claims=bad, layer=layer,
        contact_hypothesis=contact_hypothesis, witness=witness,
        source_url=WITNESSES[witness] if witness=="wikisource_vol2" else SHIDIAN+sid,
        source_line=line if witness=="wikisource_vol2" else sline,
        complete_source_condition_evaluated=False, event_outcome=None, score=None)
    return result
