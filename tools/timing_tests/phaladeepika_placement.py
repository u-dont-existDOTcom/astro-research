"""Phaladeepika 19.8 and selected Chapter 20 modifiers.

Generic source diagnostics, not a net event score. The supplied signs,
dignities and combustion facts come from an explicitly selected chart
construction; this module neither chooses a chart nor infers an outcome.
"""
from dataclasses import dataclass
from fractions import Fraction


def lunar_strength_tithi(tithi: int) -> str:
    """19.8: medium 1–10, full 11–20, weak 21–30.

    Continuous one-based tithi count beginning with waxing Pratipada.
    This is a lunar-phase classification, not thirds of a Dasha.
    """
    if type(tithi) is not int or not 1 <= tithi <= 30:
        raise ValueError("tithi must be an integer in 1..30")
    return ("medium", "full", "weak")[(tithi - 1) // 10]


def relative_house(parent_sign: int, child_sign: int) -> int:
    """20.29: inclusive sign count from major to subperiod lord."""
    if any(type(x) is not int or not 0 <= x < 12
           for x in (parent_sign, child_sign)):
        raise ValueError("sign indices must be integers in 0..11")
    return (child_sign - parent_sign) % 12 + 1


def relative_placement(parent_sign: int, child_sign: int) -> str:
    return ("adverse" if relative_house(parent_sign, child_sign) in (6, 8, 12)
            else "favourable")


DIGNITIES = ("exaltation", "moolatrikona", "own", "friend", "enemy", "debilitation")
WITNESSES = ("sastri", "kapoor")


@dataclass(frozen=True)
class Magnitude:
    label: str
    exact: Fraction | None


def dignity_magnitude(dignity: str, *, direction: str,
                      combustion: bool | None, witness: str) -> Magnitude:
    """20.30: reverse the ordinal dignity scale for adverse results.

    Combustion follows debilitation. 'Little' and 'almost nil' have no
    assigned numeric value. Unknown combustion yields unresolved rather
    than assuming that the planet is not combust.
    """
    if dignity not in DIGNITIES or witness not in WITNESSES:
        raise ValueError("unsupported dignity or witness")
    if direction not in ("favourable", "adverse"):
        raise ValueError("direction must be explicitly favourable or adverse")
    if combustion is not None and type(combustion) is not bool:
        raise ValueError("combustion must be bool or None")
    if combustion is None and dignity != "debilitation":
        return Magnitude("unresolved_combustion", None)
    effective = "debilitation" if combustion else dignity
    scale = (
        Magnitude("full", Fraction(1)),
        Magnitude("three_quarters", Fraction(3, 4)),
        Magnitude("half", Fraction(1, 2)),
        Magnitude("quarter", Fraction(1, 4)),
        Magnitude("little", None),
        Magnitude("nil" if witness == "sastri" else "almost_nil",
                  Fraction(0) if witness == "sastri" else None),
    )
    i = DIGNITIES.index(effective)
    return scale[i if direction == "favourable" else 5 - i]


def vargottama_flag(rasi_sign: int, navamsa_sign: int, *,
                   combustion: bool | None, debilitation: bool | None) -> str:
    """20.22: retain the explicit mixed-result modifier as a separate flag."""
    relative_house(rasi_sign, navamsa_sign)
    for value in (combustion, debilitation):
        if value is not None and type(value) is not bool:
            raise ValueError("condition must be bool or None")
    if rasi_sign != navamsa_sign:
        return "not_applicable"
    if combustion is True or debilitation is True:
        return "mixed"
    if combustion is False and debilitation is False:
        return "favourable"
    return "unresolved"


def _and(a: bool | None, b: bool | None) -> bool | None:
    return False if False in (a,b) else True if a is True and b is True else None


def _or(a: bool | None, b: bool | None) -> bool | None:
    return True if True in (a,b) else False if a is False and b is False else None


def dusthana_pair_flag(*, parent_owns: bool | None, child_owns: bool | None,
                       parent_occupies: bool | None, child_occupies: bool | None,
                       reading: str) -> str:
    """20.22: alternative bindings for houses 6, 8 and 12.

    The caller supplies membership facts from its frozen house/lord method.
    Kapoor requires a common type of membership; a distributive reading of
    Sastri's wording admits mixed ownership and occupancy.
    """
    for v in (parent_owns,child_owns,parent_occupies,child_occupies):
        if v is not None and type(v) is not bool:
            raise ValueError("membership must be bool or None")
    if reading == "kapoor_common_type":
        result = _or(_and(parent_owns,child_owns),
                     _and(parent_occupies,child_occupies))
    elif reading == "sastri_distributive":
        result = _and(_or(parent_owns,parent_occupies),
                      _or(child_owns,child_occupies))
    else:
        raise ValueError("explicit reading required")
    return "adverse" if result is True else "inactive" if result is False else "unresolved"
