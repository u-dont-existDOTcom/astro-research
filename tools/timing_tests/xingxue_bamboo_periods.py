"""Seven-planet Bamboo limits in Xingxue Dacheng vol. 7 (not Zi Wei).

Coordinates model final section 起竹羅三限 only, with caller-supplied ordinal
start age and natal planetary branch. Earlier inconsistent passages are
retained as witnesses; no source-family equivalence or outcome is selected.
"""
from __future__ import annotations

from types import MappingProxyType

BRANCHES = tuple("子丑寅卯辰巳午未申酉戌亥")
SOURCE_LOCATORS = {
    "facsimile": {
        "url": "https://commons.wikimedia.org/wiki/File:CADAL06066025_星學大成·卷七~卷八.djvu",
        "sha1": "64d3689ebe66604bc3744b082da48c5c4d402a1a",
        "locator": "vol. 7, fols. 45a–46a (DjVu pp. 91–93); earlier pp. 50–55",
    },
    "wikisource": {
        "url": "https://zh.wikisource.org/w/index.php?title=星學大成_(四庫全書本)/卷07&oldid=626738",
        "locator": "起竹羅三限, final section of vol. 7",
    },
    "shidian": {
        "url": "https://www.shidianguji.com/zh/mid-page/7430936043173740594",
        "locator": "起竹羅三限, final section of vol. 7",
    },
    "sanchen": {
        "url": "https://www.shidianguji.com/zh/book/7461522579262537769/chapter/1lomxj13kcjz7",
        "locator": "vol. 30, 竹羅三限, 起限, 三限用七政行年例",
    },
}

# Values: printed 初起 number, decade reverse displacement, full period years.
ACTOR_NUMBERS = MappingProxyType({
    "Sun": (2, 2, 28),
    "Mars": (2, 2, 28),
    "Moon": (1, 1, 24),
    "Mercury": (1, 1, 24),
    "Jupiter": (3, 3, 30),
    "Venus": (4, 4, 26),
    "Saturn": (5, 5, 26),
})
WORKED_ACTORS = ("Sun", "Jupiter", "Saturn")
WORKED_EXAMPLE = (
    ("Sun", 2, "午"),
    ("Jupiter", 33, "亥"),
    ("Saturn", 65, "丑"),
)
PRINTED_PAUSE_AGES = frozenset({30, 31, 32, 63, 64})

# Genuine disagreement in the same Siku facsimile. This is not a
# generalizable alternative algorithm, and these entries do not override
# the final section's actor table.
EARLIER_ROSTER_WITNESSES = MappingProxyType({
    "opening_table_pp50_51": {
        "寅午戌": (("Sun", "Mercury", "Saturn"), ("Mercury", "Sun", "Saturn")),
        "亥卯未": (("Venus", "Mars", "Moon"), ("Mars", "Venus", "Moon")),
        "申子辰": (("Saturn", "Mercury", "Jupiter"), ("Mercury", "Saturn", "Jupiter")),
        "巳酉丑": (("Venus", "Moon", "Mars"), ("Moon", "Venus", "Mars")),
    },
    "verse_p53": {
        "寅午戌": (("Sun", "Jupiter", "Saturn"), ("Jupiter", "Sun", "Saturn")),
    },
})
EARLIER_SATURN_ANCHORS = MappingProxyType({5: "巳", 15: "卯", 25: "丑", 26: "寅"})


def _age(age: int, name: str) -> None:
    if type(age) is not int or age < 1:
        raise ValueError(f"{name} must be a positive source-ordinal age")


def period_coordinate(*, actor: str, start_age: int, start_branch: str, age: int) -> dict:
    """Model one explicitly anchored period in the final worked section.

    The ten-year governance and entry branches are printed; constancy of
    the intermediate unprinted years is a modeling convention.
    Preserve visibility of the analogy for actors without a complete worked
    example. Neither the first age number nor a period's duration determines
    its next actor's start without an external transition rule.
    """
    if not isinstance(actor, str) or actor not in ACTOR_NUMBERS:
        raise ValueError("actor must be a recognized seven-planet actor")
    if not isinstance(start_branch, str) or start_branch not in BRANCHES:
        raise ValueError("start_branch must be one Chinese earthly branch")
    _age(start_age, "start_age")
    _age(age, "age")

    initial_number, step, duration = ACTOR_NUMBERS[actor]
    offset = age - start_age
    anchor = BRANCHES.index(start_branch)
    branch = None
    phase = "outside_period"
    if 0 <= offset < duration:
        if offset < 20 or actor == "Jupiter":
            branch = BRANCHES[(anchor - (offset // 10) * step) % 12]
            phase = "reverse_decade_block"
        else:
            branch = BRANCHES[(anchor - 2 * step + offset - 20) % 12]
            phase = "third_anchor_then_forward_remainder"
    return {
        "source_family": "seven_planets_xingxue_dacheng_final_bamboo_limits",
        "actor": actor,
        "initial_number": initial_number,
        "reverse_step": step,
        "duration": duration,
        "start_age": start_age,
        "end_age": start_age + duration - 1,
        "start_branch": start_branch,
        "age": age,
        "branch": branch,
        "phase": phase,
        "mechanics_evidence": (
            "worked_actor" if actor in WORKED_ACTORS else "printed_table_plus_analogy"
        ),
        "ziwei_equivalence": None,
        "outcome": None,
    }


def worked_example(age: int) -> dict:
    """Source-local synthetic example; do not extend gaps or final interval."""
    _age(age, "age")
    for actor, start, branch in WORKED_EXAMPLE:
        row = period_coordinate(actor=actor, start_age=start, start_branch=branch, age=age)
        if row["branch"] is not None:
            return row
    return {
        "source_family": "seven_planets_xingxue_dacheng_final_bamboo_limits",
        "actor": None,
        "age": age,
        "branch": None,
        "phase": "printed_pause" if age in PRINTED_PAUSE_AGES else "outside_worked_example",
        "ziwei_equivalence": None,
        "outcome": None,
    }
