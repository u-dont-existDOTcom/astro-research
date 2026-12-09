"""BPHS 46.90–92 astronomical-input bridge; no private inputs.

The source worked example subtracts preceding equal-time quarters of the
Nakshatra duration from Bhayat. A true angular-crossing quarter is an
explicit modern sensitivity, not a second attested textual formula.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction
from functools import lru_cache
import math
from typing import Callable

from bphs_kalachakra_source import (
    BirthBalance, Number, balance_from_elapsed_years, longitude_balance,
    _fraction, elapsed_years_actual_quarter, elapsed_years_fixed_15,
)


@dataclass(frozen=True)
class MoonCrossings:
    birth_jd: Number
    birth_longitude: Number
    nakshatra_start_jd: Number
    nakshatra_end_jd: Number
    pada_start_jd: Number
    pada_end_jd: Number


@dataclass(frozen=True)
class TimeBalanceArm:
    method: str
    input_convention: str
    elapsed_ghatikas: Fraction
    divisor_ghatikas: Fraction
    balance: BirthBalance | None
    reason: str | None


def find_moon_crossings(
    moon_longitude: Callable[[float], float],
    birth_jd: float,
    *,
    step_days: float = 0.25,
    max_days: float = 3.0,
    tolerance_days: float = 1e-8,
) -> MoonCrossings:
    """Find adjacent angular boundaries using a continuous day coordinate.

    Caller supplies the same declared sidereal, geocentric astronomy for
    every evaluation (including ayanamsa at that instant). Require forward
    local lunar motion; never silently extrapolate an unbracketed root.
    Defaults are engineering settings, not source prescriptions.
    """
    if (not all(math.isfinite(x) for x in
                (birth_jd, step_days, max_days, tolerance_days))
            or not 0 < tolerance_days < step_days <= max_days <= 4):
        raise ValueError("invalid search geometry")

    @lru_cache(maxsize=None)
    def longitude(jd: float) -> float:
        value = float(moon_longitude(jd))
        if not math.isfinite(value) or not 0 <= value < 360:
            raise ValueError("provider longitude outside [0, 360)")
        return value

    birth_lon = longitude(birth_jd)
    natal = longitude_balance(birth_lon)
    n0 = Fraction((natal.nakshatra - 1) * 40, 3)
    p0 = n0 + Fraction((natal.pada - 1) * 10, 3)

    def relative(jd: float) -> float:
        return ((longitude(jd) - birth_lon + 180) % 360) - 180

    @lru_cache(maxsize=None)
    def crossing(target: Fraction) -> float:
        delta = float(target - Fraction.from_float(birth_lon))
        if delta == 0:
            return birth_jd
        direction = -1 if delta < 0 else 1
        near, near_value = birth_jd, 0.0
        steps = math.ceil(max_days / step_days)
        for i in range(1, steps + 1):
            far = birth_jd + direction * min(i * step_days, max_days)
            far_value = relative(far)
            if direction * (far_value - near_value) <= 0:
                raise ValueError("non-forward or ambiguous lunar motion")
            if direction * (far_value - delta) >= 0:
                lo, hi = sorted((near, far))
                while hi - lo > tolerance_days:
                    mid = (lo + hi) / 2
                    if mid == lo or mid == hi:
                        break
                    if relative(mid) < delta:
                        lo = mid
                    else:
                        hi = mid
                # Return the boundary on the post-crossing side. At the
                # birth instant the already selected angular row is authoritative.
                return hi
            near, near_value = far, far_value
        raise ValueError("lunar boundary not bracketed within declared search")

    result = MoonCrossings(
        birth_jd, birth_lon, crossing(n0), crossing(n0 + Fraction(40, 3)),
        crossing(p0), crossing(p0 + Fraction(10, 3)),
    )
    _crossing_values(result)
    return result


def _crossing_values(crossings: MoonCrossings):
    b, ns, ne, ps, pe = (
        _fraction(getattr(crossings, k), k) for k in
        ("birth_jd", "nakshatra_start_jd", "nakshatra_end_jd",
         "pada_start_jd", "pada_end_jd")
    )
    if not ns <= ps <= b < pe <= ne:
        raise ValueError("crossings must enclose birth in the angular pada")
    if not ns < ne or not ps < pe:
        raise ValueError("nonpositive crossing duration")
    return b, ns, ne, ps, pe


def time_balance_arms(crossings: MoonCrossings) -> tuple[TimeBalanceArm, ...]:
    """Four explicit arms, two source formulas × two input conventions.

    60 ghatikas = one day. Preserve angular natal row for every arm.
    If equal-time partition or fixed divisor is incompatible with the
    observed angular row, emit an unavailable arm with its reason; never
    clip, modulo, change the row, or silently drop it.
    """
    b, ns, ne, ps, pe = _crossing_values(crossings)
    natal = longitude_balance(crossings.birth_longitude)
    q_equal = (ne - ns) * 60 / 4
    bhayat = (b - ns) * 60
    q_crossing = (pe - ps) * 60
    candidates = (
        ("bhabhog_equal_time_quarters", bhayat - (natal.pada - 1) * q_equal, q_equal),
        ("actual_angular_quarter_crossings", (b - ps) * 60, q_crossing),
    )
    result = []
    for basis, elapsed, quarter in candidates:
        for method, divisor in (
            ("bphs_46_90_91_fixed_15", Fraction(15)),
            ("bphs_46_92_quarter_duration", quarter),
        ):
            reason = None
            balance = None
            if not 0 <= elapsed < quarter:
                reason = "elapsed_outside_selected_quarter"
            elif not 0 <= elapsed < divisor:
                reason = "elapsed_outside_formula_divisor"
            else:
                years = (elapsed_years_fixed_15(natal.row_id, elapsed)
                         if method == "bphs_46_90_91_fixed_15" else
                         elapsed_years_actual_quarter(natal.row_id, elapsed, divisor))
                located = balance_from_elapsed_years(natal.row_id, years)
                balance = replace(natal, fraction_in_pada=elapsed/divisor, **located)
            result.append(TimeBalanceArm(method, basis, elapsed, divisor, balance, reason))
    return tuple(result)
