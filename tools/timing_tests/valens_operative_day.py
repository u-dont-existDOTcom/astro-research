"""Valens V.7 daily sign count, independent of any assessment of the day."""
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class DayCount:
    full_years: int
    residual_days: int
    total_quarters: int
    place: int  # 1..12 from the Ascendant
    sign: int   # 0 = Aries


def count_from_residual(full_years: int, residual_days: int, asc_sign: int) -> DayCount:
    """Supply the residual from the chosen calendar. Drop fractional days once."""
    if any(type(v) is not int or v < 0 for v in (full_years, residual_days, asc_sign)):
        raise ValueError("nonnegative integer years, days and sign index required")
    if asc_sign > 11:
        raise ValueError("sign index must be 0..11")
    quarters = 21 * full_years + 4 * residual_days
    place = (quarters // 4 - 1) % 12 + 1
    return DayCount(full_years, residual_days, quarters, place, (asc_sign + place - 1) % 12)


def civil_day(born: date, on: date, asc_sign: int, *, counting: str) -> DayCount:
    """Gregorian anniversary adapter. Both inputs must use the chosen civil dates.

    Leap-day births need a separate calendar policy. Pass their resolved counts
    directly to count_from_residual. Do not silently move the anniversary.
    """
    if type(born) is not date or type(on) is not date or on < born:
        raise ValueError("calendar dates in chronological order required")
    if (born.month, born.day) == (2, 29):
        raise ValueError("resolve leap-day policy explicitly")
    if counting not in ("inclusive", "elapsed"):
        raise ValueError("choose inclusive or elapsed")
    year = on.year - int((on.month, on.day) < (born.month, born.day))
    residual = (on - born.replace(year=year)).days + int(counting == "inclusive")
    return count_from_residual(year - born.year, residual, asc_sign)
