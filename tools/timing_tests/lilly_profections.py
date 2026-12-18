"""Source-separated Lilly 1647 profection timing coordinates; no outcomes."""
from dataclasses import dataclass
from fractions import Fraction

SIGN = 1800  # arcminutes
CIRCLE = 12 * SIGN
RULERS = ("Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury",
          "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter")
# Printed p.721 endpoint, not a claim that all intermediate entries agree.
TABLE_YEAR_MINUTES = 365 * 1440 + 5 * 60 + 49
# Visually verified p.721 cells only; no interpolation of missing rows.
PRINTED_DEGREE_MINUTES = {0: 0, 1: 12 * 1440 + 4 * 60 + 12,
                          23: 280 * 1440 + 27, 30: TABLE_YEAR_MINUTES}
PRINTED_ARCMINUTE_MINUTES = {0: 0, 23: 4 * 1440 + 16 * 60 + 1}
PRINTED_DAY_MINUTES = 2 * 1440 + 3 * 60 + 54


def _integer(x, low, high):
    if type(x) is not int or not low <= x <= high:
        raise ValueError("integer outside source coordinate domain")
    return x


def _time(x):
    if type(x) not in (int, Fraction):
        raise ValueError("integer or exact Fraction day coordinate required")
    return Fraction(x)


def _year(start, end):
    start, end = _time(start), _time(end)
    if start >= end:
        raise ValueError("solar return boundaries must increase")
    return start, end


def annual_position(natal_arcminutes, completed_years):
    """Shift the natal point by one sign per completed solar year."""
    _integer(natal_arcminutes, 0, CIRCLE - 1)
    if type(completed_years) is not int or completed_years < 0:
        raise ValueError("completed_years must be a nonnegative integer")
    return (natal_arcminutes + SIGN * completed_years) % CIRCLE


def normalized_table_minutes(arcminutes):
    """Reconstruct p.721 scale from its endpoint, rounding the two columns.

    This is NOT a literal table transcription; individual printed entries can
    differ. Python's exact round uses ties-to-even; tie handling is not sourced.
    """
    _integer(arcminutes, 0, SIGN)
    degrees, minutes = divmod(arcminutes, 60)
    return (round(Fraction(TABLE_YEAR_MINUTES * degrees, 30))
            + round(Fraction(TABLE_YEAR_MINUTES * minutes, SIGN)))


def verified_table_minutes(arcminutes):
    """Literal selected p.721 cells; refuse unverified entries."""
    _integer(arcminutes, 0, SIGN)
    degrees, minutes = divmod(arcminutes, 60)
    if degrees not in PRINTED_DEGREE_MINUTES or minutes not in PRINTED_ARCMINUTE_MINUTES:
        raise ValueError("printed table entries not yet verified")
    return PRINTED_DEGREE_MINUTES[degrees] + PRINTED_ARCMINUTE_MINUTES[minutes]


def arc_elapsed(arcminutes, start, end, *, clock):
    """Elapsed days from an explicit annual start, not a civil calendar date."""
    _integer(arcminutes, 0, SIGN)
    start, end = _year(start, end)
    if clock == "actual-return-linear":
        return (end - start) * Fraction(arcminutes, SIGN)
    if clock == "normalized-printed-scale":
        return Fraction(normalized_table_minutes(arcminutes), 1440)
    if clock == "verified-printed-cells":
        return Fraction(verified_table_minutes(arcminutes), 1440)
    if clock == "collated-printed-table":
        from .lilly_printed_profection_calendar import collated_table_minutes
        return Fraction(collated_table_minutes(arcminutes), 1440)
    raise ValueError("explicit supported clock required")


@dataclass(frozen=True)
class Period:
    start: Fraction
    end: Fraction
    sign: int
    lord: str


def annual_lord_periods(natal_asc, completed_years, start, end, *, clock):
    """Half-open periods; signs retained even when both have the same lord."""
    start, end = _year(start, end)
    pos = annual_position(natal_asc, completed_years)
    sign, intra = divmod(pos, SIGN)
    # Validate the explicit mode even when no interior sign boundary exists.
    elapsed = arc_elapsed(SIGN - intra, start, end, clock=clock)
    if intra == 0:
        return (Period(start, end, sign, RULERS[sign]),)
    split = start + elapsed
    if not start < split < end:
        raise ValueError("clock gives split outside actual solar year")
    next_sign = (sign + 1) % 12
    return (Period(start, split, sign, RULERS[sign]),
            Period(split, end, next_sign, RULERS[next_sign]))


def monthly_periods(natal_asc, completed_years, start, end):
    """Explicit p.716 thirteen equal parts, first = annual profection sign."""
    start, end = _year(start, end)
    sign = annual_position(natal_asc, completed_years) // SIGN
    span = (end - start) / 13
    return tuple(Period(start + span * i, start + span * (i + 1),
                        (sign + i) % 12, RULERS[(sign + i) % 12])
                 for i in range(13))


def forward_contact_arc(significator, target):
    """Forward zodiacal contact candidate inside this 30-degree annual arc.

    Requires explicitly resolved target/aspect geometry. No modulo-sign
    substitution, no orbs, no automatic primary-direction or outcome binding.
    The exact 30-degree endpoint belongs to the next half-open year.
    """
    _integer(significator, 0, CIRCLE - 1)
    _integer(target, 0, CIRCLE - 1)
    arc = (target - significator) % CIRCLE
    return arc if arc < SIGN else None
