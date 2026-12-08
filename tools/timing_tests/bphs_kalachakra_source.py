"""Source-bounded BPHS Kalachakra Dasha arithmetic (synthetic research only).

Primary calculation references: BPHS 46.60-95 and the Chapter 64
Antardasha tables. Source and edition qualifications are recorded in
``docs/timing-tests/bphs-kalachakra-source-map-20261207.md``.

This module does not interpret outcomes, score personal events, or claim
predictive validity. It preserves exact rational source-year arithmetic.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
import math
from typing import Union

Number = Union[int, float, Fraction]

SIGNS = ("Ar", "Ta", "Ge", "Cn", "Le", "Vi", "Li", "Sc", "Sg", "Cp", "Aq", "Pi")
SIGN_YEARS = {
    "Ar": 7, "Ta": 16, "Ge": 9, "Cn": 21, "Le": 5, "Vi": 9,
    "Li": 16, "Sc": 7, "Sg": 10, "Cp": 4, "Aq": 4, "Pi": 10,
}
SIGN_LORDS = {
    "Ar": "Mars", "Ta": "Venus", "Ge": "Mercury", "Cn": "Moon",
    "Le": "Sun", "Vi": "Mercury", "Li": "Venus", "Sc": "Mars",
    "Sg": "Jupiter", "Cp": "Saturn", "Aq": "Saturn", "Pi": "Jupiter",
}

# Nakshatra numbers are one-based. S1/S2 are Savya; A1/A2 are Apsavya.
GROUPS = {
    "S1": (1, 3, 7, 9, 13, 15, 19, 21, 25, 27),
    "S2": (2, 8, 14, 20, 26),
    "A1": (4, 10, 16, 22),
    "A2": (5, 6, 11, 12, 17, 18, 23, 24),
}

# Nine ordered sign occurrences per source-defined group/pada row.
ROWS = {
    "S1/1": ("Ar", "Ta", "Ge", "Cn", "Le", "Vi", "Li", "Sc", "Sg"),
    "S1/2": ("Cp", "Aq", "Pi", "Sc", "Li", "Vi", "Cn", "Le", "Ge"),
    "S1/3": ("Ta", "Ar", "Pi", "Aq", "Cp", "Sg", "Ar", "Ta", "Ge"),
    "S1/4": ("Cn", "Le", "Vi", "Li", "Sc", "Sg", "Cp", "Aq", "Pi"),
    "S2/1": ("Sc", "Li", "Vi", "Cn", "Le", "Ge", "Ta", "Ar", "Pi"),
    "S2/2": ("Aq", "Cp", "Sg", "Ar", "Ta", "Ge", "Cn", "Le", "Vi"),
    "S2/3": ("Li", "Sc", "Sg", "Cp", "Aq", "Pi", "Sc", "Li", "Vi"),
    "S2/4": ("Cn", "Le", "Ge", "Ta", "Ar", "Pi", "Aq", "Cp", "Sg"),
    "A1/1": ("Sg", "Cp", "Aq", "Pi", "Ar", "Ta", "Ge", "Le", "Cn"),
    "A1/2": ("Vi", "Li", "Sc", "Pi", "Aq", "Cp", "Sg", "Sc", "Li"),
    "A1/3": ("Vi", "Le", "Cn", "Ge", "Ta", "Ar", "Sg", "Cp", "Aq"),
    "A1/4": ("Pi", "Ar", "Ta", "Ge", "Le", "Cn", "Vi", "Li", "Sc"),
    "A2/1": ("Pi", "Aq", "Cp", "Sg", "Sc", "Li", "Vi", "Le", "Cn"),
    "A2/2": ("Ge", "Ta", "Ar", "Sg", "Cp", "Aq", "Pi", "Ar", "Ta"),
    "A2/3": ("Ge", "Le", "Cn", "Vi", "Li", "Sc", "Pi", "Aq", "Cp"),
    "A2/4": ("Sg", "Sc", "Li", "Vi", "Le", "Cn", "Ge", "Ta", "Ar"),
}

# Exact Savya/Apsavya reversal pairs in the 16-row transcription.
# Both members are retained because orientation and Deha/Jeeva differ.
ROW_REVERSAL_PAIRS = {
    "S1/1": "A2/4", "S1/2": "A2/3", "S1/3": "A2/2", "S1/4": "A2/1",
    "S2/1": "A1/4", "S2/2": "A1/3", "S2/3": "A1/2", "S2/4": "A1/1",
}

# First four Amsa-table cross-checks from the inspected Chapter 64 witness.
# Later Amsa tables remain a source-collation task; this is not a full crosswalk.
CH64_VERIFIED_AMSA_ROWS = {
    "Ar": "S1/1", "Ta": "S1/2", "Ge": "S1/3", "Cn": "S1/4",
}


def _fraction(value: Number, name: str) -> Fraction:
    if type(value) is bool:
        raise ValueError(f"{name} must be numeric, not bool")
    if type(value) is Fraction:
        result = value
    elif type(value) is int:
        result = Fraction(value)
    elif type(value) is float and math.isfinite(value):
        result = Fraction.from_float(value)
    else:
        raise ValueError(f"{name} must be a finite int, float, or Fraction")
    return result


def row_total(row_id: str) -> int:
    try:
        row = ROWS[row_id]
    except (KeyError, TypeError) as exc:
        raise ValueError("unknown Kalachakra row") from exc
    return sum(SIGN_YEARS[sign] for sign in row)


def navamsa_sign_from_nakshatra_pada(nakshatra: int, pada: int) -> str:
    """BPHS 46.87 Nakshatra-count/pada Navamsa calculation.

    This is recorded separately from the 16-row Amsa total. Their relationship
    has a source/example discrepancy documented in the source map.
    """
    if type(nakshatra) is not int or not 1 <= nakshatra <= 27:
        raise ValueError("nakshatra must be an integer from 1 through 27")
    if type(pada) is not int or not 1 <= pada <= 4:
        raise ValueError("pada must be an integer from 1 through 4")
    one_based = ((nakshatra - 1) % 3) * 4 + pada
    return SIGNS[one_based - 1]


def row_for_nakshatra_pada(nakshatra: int, pada: int) -> str:
    if type(nakshatra) is not int or not 1 <= nakshatra <= 27:
        raise ValueError("nakshatra must be an integer from 1 through 27")
    if type(pada) is not int or not 1 <= pada <= 4:
        raise ValueError("pada must be an integer from 1 through 4")
    group = next((name for name, members in GROUPS.items() if nakshatra in members), None)
    if group is None:
        raise ValueError("nakshatra is not assigned to a source group")
    return f"{group}/{pada}"


@dataclass(frozen=True)
class Period:
    """One major- or sub-period occurrence on a full source-year axis."""
    row_id: str
    row_position: int
    wrap_index: int
    sign: str
    lord: str
    full_start: Fraction
    full_end: Fraction
    visible_start: Fraction
    visible_end: Fraction | None

    @property
    def full_years(self) -> Fraction:
        return self.full_end - self.full_start

    @property
    def visible_years(self) -> Fraction | None:
        if self.visible_end is None:
            return None
        return self.visible_end - self.visible_start


@dataclass(frozen=True)
class BirthBalance:
    """Exact longitude-derived birth balance and nine-MD source window."""
    nakshatra: int
    pada: int
    navamsa_sign: str
    group: str
    row_id: str
    row_signs: tuple[str, ...]
    fraction_in_pada: Fraction
    row_total_years: int
    elapsed_row_years: Fraction
    birth_row_position: int
    birth_sign: str
    birth_lord: str
    birth_md_full_years: int
    elapsed_in_birth_md: Fraction
    birth_md_remaining_years: Fraction
    deha: str
    jeeva: str
    periods: tuple[Period, ...]


def _locate(row_id: str, elapsed_row_years: Fraction):
    row = ROWS[row_id]
    total = row_total(row_id)
    if not 0 <= elapsed_row_years < total:
        raise ValueError("elapsed source years must fall within the row")
    cursor = Fraction(0)
    for position, sign in enumerate(row):
        end = cursor + SIGN_YEARS[sign]
        if elapsed_row_years < end:  # explicit half-open engineering convention
            return position, sign, elapsed_row_years - cursor, end - elapsed_row_years
        cursor = end
    raise AssertionError("row balance did not resolve")


def _nine_period_window(row_id: str, start_position: int, elapsed_in_first: Fraction):
    row = ROWS[row_id]
    cursor = -elapsed_in_first
    periods = []
    for offset in range(9):
        position = (start_position + offset) % 9
        wrap_index = (start_position + offset) // 9
        sign = row[position]
        end = cursor + SIGN_YEARS[sign]
        visible_start = max(Fraction(0), cursor)
        visible_end = end if end > 0 else None
        if visible_end is not None and visible_start >= visible_end:
            visible_end = None
        periods.append(Period(
            row_id, position, wrap_index, sign, SIGN_LORDS[sign],
            cursor, end, visible_start, visible_end,
        ))
        cursor = end
    return tuple(periods)


def balance_from_elapsed_years(row_id: str, elapsed_row_years: Number):
    """Resolve a time- or longitude-derived elapsed balance on a known row."""
    elapsed = _fraction(elapsed_row_years, "elapsed_row_years")
    position, sign, within, remaining = _locate(row_id, elapsed)
    group = row_id.split("/", 1)[0]
    row = ROWS[row_id]
    if group.startswith("S"):
        deha, jeeva = row[0], row[-1]
    else:
        deha, jeeva = row[-1], row[0]
    return {
        "row_id": row_id,
        "row_signs": row,
        "row_total_years": row_total(row_id),
        "elapsed_row_years": elapsed,
        "birth_row_position": position,
        "birth_sign": sign,
        "birth_lord": SIGN_LORDS[sign],
        "birth_md_full_years": SIGN_YEARS[sign],
        "elapsed_in_birth_md": within,
        "birth_md_remaining_years": remaining,
        "deha": deha,
        "jeeva": jeeva,
        "periods": _nine_period_window(row_id, position, within),
    }


def longitude_balance(moon_sidereal_longitude: Number) -> BirthBalance:
    """Implement BPHS 46.87/93 from sidereal Moon longitude in [0, 360)."""
    longitude = _fraction(moon_sidereal_longitude, "moon_sidereal_longitude")
    if not 0 <= longitude < 360:
        raise ValueError("sidereal Moon longitude must be in [0, 360)")

    nakshatra_position = longitude * Fraction(3, 40)  # 27 equal spans in 360°
    nakshatra_index = int(nakshatra_position)
    nakshatra = nakshatra_index + 1
    within_nakshatra = longitude - Fraction(nakshatra_index * 40, 3)
    pada_position = within_nakshatra * Fraction(3, 10)
    pada_index = int(pada_position)
    pada = pada_index + 1
    elapsed_kalas = (within_nakshatra - Fraction(pada_index * 10, 3)) * 60
    fraction = elapsed_kalas / 200
    row_id = row_for_nakshatra_pada(nakshatra, pada)
    elapsed = fraction * row_total(row_id)
    located = balance_from_elapsed_years(row_id, elapsed)
    group = row_id.split("/", 1)[0]
    navamsa_sign = navamsa_sign_from_nakshatra_pada(nakshatra, pada)
    return BirthBalance(
        nakshatra, pada, navamsa_sign, group, row_id, located["row_signs"], fraction,
        located["row_total_years"], elapsed, located["birth_row_position"],
        located["birth_sign"], located["birth_lord"], located["birth_md_full_years"],
        located["elapsed_in_birth_md"], located["birth_md_remaining_years"],
        located["deha"], located["jeeva"], located["periods"],
    )


def elapsed_years_fixed_15(row_id: str, elapsed_ghatikas: Number) -> Fraction:
    """BPHS 46.90-91: time fraction using the fixed 15-ghatika divisor."""
    elapsed = _fraction(elapsed_ghatikas, "elapsed_ghatikas")
    return elapsed / 15 * row_total(row_id)


def elapsed_years_actual_quarter(
    row_id: str, elapsed_ghatikas: Number, quarter_ghatikas: Number,
) -> Fraction:
    """BPHS 46.92: time fraction divided by the actual quarter's duration."""
    elapsed = _fraction(elapsed_ghatikas, "elapsed_ghatikas")
    quarter = _fraction(quarter_ghatikas, "quarter_ghatikas")
    if quarter <= 0:
        raise ValueError("quarter_ghatikas must be positive")
    return elapsed / quarter * row_total(row_id)


def antardasha_window(balance: BirthBalance, md: Period) -> tuple[Period, ...]:
    """Rotate the source row from the MD occurrence, partitioning the full MD.

    The first birth MD is built from its pre-birth start and clipped at age zero;
    its Antardashas are never restarted at the birth instant.
    """
    if md.row_id != balance.row_id or md not in balance.periods:
        raise ValueError("MD must be an occurrence in this birth balance")
    row = balance.row_signs
    cursor = md.full_start
    children = []
    for offset in range(9):
        position = (md.row_position + offset) % 9
        wrap_index = (md.row_position + offset) // 9
        sign = row[position]
        duration = Fraction(md.full_years * SIGN_YEARS[sign], balance.row_total_years)
        end = cursor + duration
        visible_start = max(Fraction(0), cursor)
        visible_end = end if end > 0 else None
        if visible_end is not None and visible_start >= visible_end:
            visible_end = None
        children.append(Period(
            md.row_id, position, wrap_index, sign, SIGN_LORDS[sign],
            cursor, end, visible_start, visible_end,
        ))
        cursor = end
    if cursor != md.full_end:
        raise AssertionError("Antardasha partition does not conserve the full MD")
    return tuple(children)


def validate_source_registry() -> None:
    """Check source row coverage, lengths, and weight totals."""
    members = [n for group in GROUPS.values() for n in group]
    if sorted(members) != list(range(1, 28)) or len(members) != len(set(members)):
        raise AssertionError("the four source groups must partition all 27 nakshatras")
    if len(ROWS) != 16:
        raise AssertionError("expected 16 source-defined group/pada rows")
    expected = {"S1": (100, 85, 83, 86), "S2": (100, 85, 83, 86),
                "A1": (86, 83, 85, 100), "A2": (86, 83, 85, 100)}
    for group, totals in expected.items():
        for pada, expected_total in enumerate(totals, 1):
            row = ROWS[f"{group}/{pada}"]
            if len(row) != 9 or any(sign not in SIGN_YEARS for sign in row):
                raise AssertionError(f"invalid row {group}/{pada}")
            if sum(SIGN_YEARS[sign] for sign in row) != expected_total:
                raise AssertionError(f"wrong total for {group}/{pada}")
    for savya, apsavya in ROW_REVERSAL_PAIRS.items():
        if ROWS[apsavya] != tuple(reversed(ROWS[savya])):
            raise AssertionError(f"Savya/Apsavya reversal mismatch: {savya}/{apsavya}")
