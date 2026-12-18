"""Source-local Zhu Luo San Xian actor/contact diagnostics.

The Quanshu witnesses name two actors, edited Jielan names three. Expanded
Ju Men and annual-contact clauses are separate hypotheses; no event outcome.
"""
from __future__ import annotations

from itertools import product
from collections.abc import Mapping

from tools.timing_tests.ziwei_natal_core import principal_star_branches

SOURCE_LOCATORS = {
    "quanshu_wikisource": {
        "url": "https://zh.wikisource.org/wiki/紫微斗數全書/卷二",
        "locator": "321-323; Ju Men description 355-356",
        "reverse_reference": "帝皇局",
    },
    "quanshu_shidian": {
        "url": "https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzooy7dkbhh",
        "locator": "172-174; Ju Men description 214",
        "reverse_reference": "帝星局",
    },
    "quanshu_nanyang": {
        "url": "https://www.chenshupaipan.com/books/1/3238.html",
        "locator": "section 23 original l8",
        "reverse_reference": "帝星局",
    },
    "jielan_edited": {
        "url": "https://shixingji.club/public/ziweidoushujielan",
        "locator": "555-561; Ju Men description 877/1040",
        "parallel": "https://tianjihq.com/zh-CN/learn/books/ziwei-jielan/57",
        "parallel_locator": "34-38",
        "reverse_reference": None,
    },
}
GEOMETRIES = {
    "same_only_hypothesis": frozenset({0}),
    "distinct_trine_hypothesis": frozenset({4, 8}),
    "same_trine_hypothesis": frozenset({0, 4, 8}),
    "same_trine_opposition_hypothesis": frozenset({0, 4, 6, 8}),
}
ROSTERS = {
    "quanshu_two": ("Qi Sha", "Po Jun"),
    "jielan_three": ("Qi Sha", "Po Jun", "Tan Lang"),
    "quanshu_two_plus_ju_men": ("Qi Sha", "Po Jun", "Ju Men"),
    "jielan_three_plus_ju_men": ("Qi Sha", "Po Jun", "Tan Lang", "Ju Men"),
}
ACTORS = ("Qi Sha", "Po Jun", "Tan Lang", "Ju Men")
STAR_LAYERS = {"natal", "annual", "major_limit", "minor_limit", "mixed_explicit", "unspecified"}


def _branch(value: int | None, name: str) -> None:
    if value is not None and (type(value) is not int or not 0 <= value < 12):
        raise ValueError(f"{name} must be None or a branch index in 0..11")


def _bool(value: bool | None) -> None:
    if value is not None and type(value) is not bool:
        raise ValueError("condition must be True, False or None")


def _and(*values: bool | None) -> bool | None:
    return False if False in values else None if None in values else True


def _or(*values: bool | None) -> bool | None:
    return True if True in values else None if None in values else False


def _contact(actor: int | None, target: int | None, offsets: frozenset[int]) -> bool | None:
    return None if actor is None or target is None else (actor - target) % 12 in offsets


def _binding(rows: Mapping[str, Mapping[str, bool | None]], roster: tuple[str, ...]) -> dict:
    major = rows["major"]
    minor = rows["minor"]
    a, b = (_and(*(layer[s] for s in roster)) for layer in (major, minor))
    return {
        "major_all": a,
        "minor_all": b,
        "either_limit_all": _or(a, b),
        "both_limits_each_all": _and(a, b),
        "combined_limit_union_all": _and(*(_or(major[s], minor[s]) for s in roster)),
        "major_any_sensitivity": _or(*(major[s] for s in roster)),
        "minor_any_sensitivity": _or(*(minor[s] for s in roster)),
    }


def bamboo_limit_atoms(
    *, star_branches: Mapping[str, int | None],
    star_layer_hypothesis: str,
    major_branch: int | None, minor_branch: int | None,
    geometry: str,
    annual_adverse_major: bool | None = None,
    annual_adverse_minor: bool | None = None,
    additional_adverse_contact: bool | None = None,
) -> dict:
    """Compare all explicit rosters, with no default star layer or geometry.

    Ju Men is a source-local 巨暗 alias hypothesis, not an automatically
    adverse actor or an assertion of strength. Annual adverse contacts are
    supplied atoms and not inferred from any principal-star branch.
    """
    if not isinstance(star_branches, Mapping) or set(star_branches) - set(ACTORS):
        raise ValueError("star_branches must map recognized actors")
    if not isinstance(star_layer_hypothesis, str) or star_layer_hypothesis not in STAR_LAYERS:
        raise ValueError("explicit supported star-layer hypothesis required")
    if not isinstance(geometry, str) or geometry not in GEOMETRIES:
        raise ValueError("explicit recognized contact geometry required")
    for star, branch in star_branches.items():
        _branch(branch, star)
    _branch(major_branch, "major_branch")
    _branch(minor_branch, "minor_branch")
    for value in (annual_adverse_major, annual_adverse_minor, additional_adverse_contact):
        _bool(value)

    offsets = GEOMETRIES[geometry]
    rows = {
        name: {s: _contact(star_branches.get(s), target, offsets) for s in ACTORS}
        for name, target in (("major", major_branch), ("minor", minor_branch))
    }
    bindings = {name: _binding(rows, actors) for name, actors in ROSTERS.items()}
    j = bindings["jielan_three_plus_ju_men"]
    q = bindings["quanshu_two_plus_ju_men"]
    return {
        "source_locators": {k: dict(v) for k, v in SOURCE_LOCATORS.items()},
        "reverse_reference_resolved": None,
        "star_layer_hypothesis": star_layer_hypothesis,
        "contact_geometry_hypothesis": geometry,
        "stars": {s: star_branches.get(s) for s in ACTORS},
        "major_branch": major_branch,
        "minor_branch": minor_branch,
        "major_minor_same_palace_atom": _contact(major_branch, minor_branch, frozenset({0})),
        "major_minor_contact_candidate": _contact(major_branch, minor_branch, offsets),
        "actor_contacts": rows,
        "roster_bindings": bindings,
        "ju_an_alias_candidate": "Ju Men",
        "annual_adverse_contact_atoms": {"major": annual_adverse_major, "minor": annual_adverse_minor},
        "additional_adverse_contact_atom": additional_adverse_contact,
        "quanshu_extended_union_with_additional_adverse_candidate": _and(
            q["combined_limit_union_all"], additional_adverse_contact),
        "jielan_annual_each_limit_candidate": _and(
            j["major_all"], j["minor_all"], annual_adverse_major, annual_adverse_minor),
        "jielan_annual_either_complete_limit_candidate": _or(
            _and(j["major_all"], annual_adverse_major),
            _and(j["minor_all"], annual_adverse_minor)),
        "jielan_annual_union_candidate": _and(
            j["combined_limit_union_all"], _or(annual_adverse_major, annual_adverse_minor)),
        "selected_binding": None,
        "selected_annual_actor_roster": None,
        "outcome": None,
        "score": None,
    }


def symbolic_natal_layout_counts(*, geometry: str) -> dict:
    """Deduplicated kernel coordinate layouts, not chart frequency or data."""
    if not isinstance(geometry, str) or geometry not in GEOMETRIES:
        raise ValueError("explicit recognized contact geometry required")
    # Retained kernel covers 5 bureaus x 30 ordinal lunar days.
    # Deduplicate the four relevant principal-actor layouts, not people.
    layouts = set()
    for bureau, day in product(range(2, 7), range(1, 31)):
        stars = dict(principal_star_branches(bureau, day))
        layouts.add(tuple(stars[s] for s in ACTORS))
    fields = ("either_limit_all", "combined_limit_union_all", "both_limits_each_all")
    counts = {name: dict.fromkeys(fields, 0) for name in ROSTERS}
    offsets = GEOMETRIES[geometry]
    for coords, a, b in product(layouts, range(12), range(12)):
        stars = dict(zip(ACTORS, coords))
        rows = {
            name: {s: _contact(stars[s], t, offsets) for s in ACTORS}
            for name, t in (("major", a), ("minor", b))
        }
        for name, roster in ROSTERS.items():
            result = _binding(rows, roster)
            for field in fields:
                counts[name][field] += int(result[field] is True)
    return {
        "geometry": geometry,
        "kernel_layouts": len(layouts),
        "symbolic_layout_limit_pairs": len(layouts) * 144,
        "counts": counts,
        "empirical": False,
    }
