"""Generic BPHS 3.11, 3.49–58 planetary inputs; not an event scorer.

The directed natural relation is from the first planet toward the second.
Temporary and compound relationships require caller-supplied sign positions.
No assumption is made about which relation, direction, or epoch BPHS 64.58 uses.
Source: https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/
"""
from __future__ import annotations

PLANETS = ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn")
SIGN_LORDS = ("Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury",
              "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter")
MOOLATRIKONA = dict(zip(PLANETS, (4, 1, 0, 5, 8, 6, 10)))
EXALTATION = dict(zip(PLANETS, (0, 1, 9, 5, 3, 11, 6)))
NATURAL_FRIEND_HOUSES = frozenset((1, 2, 4, 5, 8, 9, 12))
TEMPORARY_FRIEND_HOUSES = frozenset((2, 3, 4, 10, 11, 12))


def natural_relation(observer: str, other: str) -> str:
    """BPHS 3.55: lord of friendly houses or exaltation, versus remaining lords."""
    if observer not in PLANETS or other not in PLANETS:
        raise ValueError("expected two classical planets")
    if observer == other:
        return "self"
    base = MOOLATRIKONA[observer]
    friends = {SIGN_LORDS[(base + h - 1) % 12] for h in NATURAL_FRIEND_HOUSES}
    friends.add(SIGN_LORDS[EXALTATION[observer]])
    enemies = {SIGN_LORDS[(base + h - 1) % 12] for h in range(1, 13)
               if h not in NATURAL_FRIEND_HOUSES}
    if other in friends and other in enemies:
        return "neutral"
    return "friend" if other in friends else "enemy"


def temporary_relation(first_sign: int, second_sign: int) -> str:
    """BPHS 3.56: occupied sign offsets; no chart epoch chosen here."""
    if any(type(s) is not int or not 0 <= s < 12 for s in (first_sign, second_sign)):
        raise ValueError("sign positions must be integer indices 0–11")
    return "friend" if (second_sign - first_sign) % 12 + 1 in TEMPORARY_FRIEND_HOUSES else "enemy"


def compound_relation(observer: str, other: str,
                      observer_sign: int, other_sign: int) -> str:
    """BPHS 3.57–58: five grades; retain self distinctly."""
    natural = natural_relation(observer, other)
    temporary = temporary_relation(observer_sign, other_sign)
    if natural == "self":
        if observer_sign != other_sign:
            raise ValueError("one planet cannot occupy two signs at one epoch")
        return "self"
    n = {"friend": 1, "neutral": 0, "enemy": -1}[natural]
    t = {"friend": 1, "enemy": -1}[temporary]
    return {-2: "great_enemy", -1: "enemy", 0: "neutral",
            1: "friend", 2: "great_friend"}[n + t]


def planetary_nature(planet: str, *, moon_phase: str = "unknown",
                     mercury_conjoined_malefic: bool | None = None) -> str:
    """BPHS 3.11; do not choose a phase boundary or conjunction rule silently."""
    if moon_phase not in {"waxing", "waning", "unknown"}:
        raise ValueError("invalid moon phase")
    if mercury_conjoined_malefic is not None and type(mercury_conjoined_malefic) is not bool:
        raise ValueError("conjunction state must be boolean or unknown")
    if planet in {"Sun", "Mars", "Saturn", "Rahu", "Ketu"}:
        return "malefic"
    if planet in {"Jupiter", "Venus"}:
        return "benefic"
    if planet == "Moon":
        return {"waxing": "benefic", "waning": "malefic", "unknown": "unknown"}[moon_phase]
    if planet == "Mercury":
        return ("unknown" if mercury_conjoined_malefic is None else
                "malefic" if mercury_conjoined_malefic else "benefic")
    raise ValueError("unknown planet")
