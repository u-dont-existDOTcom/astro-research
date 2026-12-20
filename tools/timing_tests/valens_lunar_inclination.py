"""Lunar sign pairs in Riley's plain-text Valens V.8, pp. 98–101.

This is a sign lookup, not the latitude of the Moon or a judgment of a day.
Caller supplies the previous conjunction sign, current Moon sign and phase.
"""
from dataclasses import dataclass

from .valens_context import whole_sign_contact


@dataclass(frozen=True)
class LunarGeometry:
    inclination_sign: int
    moon_to_inclination: str
    moon_to_day: str
    inclination_matches_day: bool


def lunar_geometry(*, new_moon: int, moon: int, phase: str, day: int) -> LunarGeometry | None:
    """Signs run 0 (Aries) through 11. Return None for unattested combinations.

    The 11 positions in each row go forward from the sign after conjunction.
    The corresponding inclinations go backward from two signs before it.
    Require independent phase evidence. A sign difference of six, for
    instance, need not mean the instant of full moon has already passed.
    """
    if any(type(x) is not int or not 0 <= x < 12 for x in (new_moon, moon, day)):
        raise ValueError("three integer sign indices from 0 through 11 required")
    if phase not in ("waxing", "waning", "new", "full"):
        raise ValueError("supply waxing, waning, new or full explicitly")
    step = (moon - new_moon) % 12
    if step == 0 or phase != ("waxing" if step <= 5 else "waning"):
        return None
    inclination = (new_moon - 1 - step) % 12
    return LunarGeometry(
        inclination_sign=inclination,
        moon_to_inclination=whole_sign_contact(30 * moon, 30 * inclination),
        moon_to_day=whole_sign_contact(30 * moon, 30 * day),
        inclination_matches_day=(inclination == day),
    )
