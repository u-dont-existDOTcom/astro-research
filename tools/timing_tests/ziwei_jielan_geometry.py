"""Coordinate-only relation diagnostics for the Shixingji Jielan edited witness.

The 2025 text is not a 1581 facsimile.  The editor's Lianben Quanji citation
is a competing reported witness, not an independently inspected edition.
No context-specific outcome rule, star layer, or generic contact is inferred.
"""

from __future__ import annotations

BRANCHES = tuple("子丑寅卯辰巳午未申酉戌亥")
EDITED_SOURCE = "shixingji_edited_jielan_text"
OPPOSITIONS = ("子午", "丑未", "寅申", "卯酉", "辰戌", "巳亥")
TRINE_GROUPS = ("寅午戌", "巳酉丑", "申子辰", "亥卯未")
# The absolute groups named at Vol. II l.1089 are distinct alternatives.
# They are not silently rotated around an anchor to interpret 拱 at l.1031.
SIZHENG_GROUP_CANDIDATES = {
    "main_named_group": tuple("寅申巳亥"),
    "reported_other_named_group": tuple("子午卯酉"),
}

PALACE_ELEMENT_GROUPS = {
    "jielan_edited_body": {
        "wood": "寅卯辰", "earth": "巳申", "fire": "午未",
        "metal": "酉戌", "water": "亥子丑",
    },
    "lianben_quanji_reported_variant": {
        "wood": "寅卯", "earth": "辰戌丑未", "fire": "巳午",
        "metal": "申酉", "water": "亥子",
    },
}
# Five explicit primary stars followed by three explicitly named examples
# in the same passage (Vol. II, l.1028; no inferred full star element table).
STAR_ELEMENTS = {
    "武曲": "metal", "贪狼": "wood", "廉贞": "fire", "巨门": "earth",
    "破军": "water", "文昌": "metal", "天机": "wood", "文曲": "water",
}
GENERATES = {"metal": "water", "water": "wood", "wood": "fire",
             "fire": "earth", "earth": "metal"}
CONTROLS = {"metal": "wood", "wood": "earth", "earth": "water",
            "water": "fire", "fire": "metal"}


def _branch(value: str | int) -> str:
    if type(value) is int and 0 <= value < 12:
        return BRANCHES[value]
    if isinstance(value, str) and value in BRANCHES:
        return value
    raise ValueError("branch must be a single earthly branch or integer in 0..11")


def _pair_matches(a: str, b: str, groups: tuple[str, ...]) -> bool:
    return a != b and any(a in group and b in group for group in groups)


def relation_diagnostics(
    anchor_branch: str | int, other_branch: str | int,
    flank_second_branch: str | int | None = None,
) -> dict:
    """Apply literal opposition/trine groups; test, never assume, clamp geometry.

    Preceding/following in Vol. II l.1031 suggests the explicit circular
    adjacent-neighbor hypothesis. Its required star count/placement and
    context remain unbound.  The two absolute 四正 groups have membership
    diagnostics, not a derived pair contact predicate for 拱.
    """
    anchor, other = _branch(anchor_branch), _branch(other_branch)
    second = _branch(flank_second_branch) if flank_second_branch is not None else None
    a = BRANCHES.index(anchor)
    neighbors = (BRANCHES[(a - 1) % 12], BRANCHES[(a + 1) % 12])
    return {
        "source_id": EDITED_SOURCE,
        "source_locator": "Vol. I 164–170; Vol. II 1031, 1087–1089",
        "anchor_branch": anchor,
        "other_branch": other,
        "same_branch": anchor == other,
        "zheng_opposition": _pair_matches(anchor, other, OPPOSITIONS),
        "he_distinct_trine": _pair_matches(anchor, other, TRINE_GROUPS),
        "jia_adjacent_neighbor_candidate": other in neighbors,
        "jia_two_sided_neighbor_candidate": (
            set((other, second)) == set(neighbors) if second is not None else None
        ),
        "adjacent_neighbor_branches": neighbors,
        "sizheng_named_group_membership": {
            name: {"anchor": anchor in group, "other": other in group}
            for name, group in SIZHENG_GROUP_CANDIDATES.items()
        },
        "gong_pair_contact": None,
        "gong_status": "source defines gong as 四正; two named groups, binding unresolved",
        "star_layer": None, "period_role": None,
        "outcome": None, "score": None,
    }


def branch_element_candidates(branch: str | int) -> dict:
    """Both explicitly mapped palace-element witnesses, without selection."""
    b = _branch(branch)
    elements = {
        name: next(element for element, group in groups.items() if b in group)
        for name, groups in PALACE_ELEMENT_GROUPS.items()
    }
    return {
        "branch": b, "element_candidates": elements,
        "agreement": len(set(elements.values())) == 1,
        "selected_element": None,
        "source_id": EDITED_SOURCE,
        "source_locator": "Vol. I 173–177; Vol. II 1026–1028",
        "variant_status": "Lianben Quanji map reported in editor's note; edition not inspected",
    }


def star_palace_element_diagnostic(
    star: str, branch: str | int, *, palace_element_witness: str,
) -> dict:
    """Compare supplied star placement under an explicitly selected source arm.

    A matching Vol II controlling/generating relation is not a brightness,
    mitigation, or outcome score. The variant map is a cross-witness
    sensitivity only; the Vol II prose employs the edited-body map.
    """
    if star not in STAR_ELEMENTS:
        raise ValueError("star is not explicitly assigned an element in this passage")
    if palace_element_witness not in PALACE_ELEMENT_GROUPS:
        raise ValueError("explicit palace-element witness required")
    b = _branch(branch)
    elements = branch_element_candidates(b)["element_candidates"]
    palace_element = elements[palace_element_witness]
    star_element = STAR_ELEMENTS[star]
    return {
        "source_id": EDITED_SOURCE,
        "source_locator": "Vol. I 179–183; Vol. II 1026–1028",
        "star": star, "branch": b,
        "star_element": star_element, "palace_element": palace_element,
        "palace_element_witness": palace_element_witness,
        "palace_controls_star": CONTROLS[palace_element] == star_element,
        "palace_generates_star": GENERATES[palace_element] == star_element,
        "star_controls_palace": CONTROLS[star_element] == palace_element,
        "star_generates_palace": GENERATES[star_element] == palace_element,
        "same_element": star_element == palace_element,
        "source_relation_scope": (
            "edited-body relation clause"
            if palace_element_witness == "jielan_edited_body"
            else "external cross-witness sensitivity; not direct Vol II wording"
        ),
        "brightness": None, "outcome": None, "score": None,
    }


__all__ = ["branch_element_candidates", "relation_diagnostics",
           "star_palace_element_diagnostic"]
