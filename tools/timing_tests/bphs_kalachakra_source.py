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

# Chapter 64's 12 printed Amsa tables (Goud Subhakrishna Vol. II,
# printed pp. 799-823) contain eight distinct Savya nine-sign templates.
# Four templates occur twice; Chapter 64 vv.56-58 says the printed tables
# are Savya and gives separate Apsavya interpretation instructions.
CH64_AMSA_TABLE_ROWS = {
    "Ar": "S1/1", "Ta": "S1/2", "Ge": "S1/3", "Cn": "S1/4",
    "Le": "S2/1", "Vi": "S2/2", "Li": "S2/3", "Sc": "S2/4",
    "Sg": "S1/1", "Cp": "S1/2", "Aq": "S1/3", "Pi": "S1/4",
}
CH64_AMSA_TABLE_PRINTED_PAGE = {
    "Ar": 799, "Ta": 802, "Ge": 804, "Cn": 805,
    "Le": 807, "Vi": 809, "Li": 811, "Sc": 814,
    "Sg": 816, "Cp": 818, "Aq": 820, "Pi": 822,
}

# The Apsavya birth-pada rows in Chapter 46 are exact reversals of the
# corresponding Savya templates. Chapter 64 does not print a second set of
# Apsavya tables; vv.56-58 prescribe separate lord-nature interpretation.
APASAVYA_BASE_SAVYA_ROW = {apsavya: savya for savya, apsavya in ROW_REVERSAL_PAIRS.items()}

# BPHS 46.89's Navamsa-based Purna Ayu is a distinct output from the nine-sign
# Dasha-row total used in 46.90-93 to calculate the balance at birth.
PURNA_AYU_BY_NAVAMSA = {
    "Ar": 100, "Le": 100, "Sg": 100,
    "Ta": 85, "Vi": 85, "Cp": 85,
    "Ge": 83, "Li": 83, "Aq": 83,
    "Cn": 86, "Sc": 86, "Pi": 86,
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


def purna_ayu_from_navamsa_sign(navamsa_sign: str) -> int:
    """BPHS 46.89's age-level Purna Ayu scale for the calculated Navamsa."""
    try:
        return PURNA_AYU_BY_NAVAMSA[navamsa_sign]
    except (KeyError, TypeError) as exc:
        raise ValueError("unknown Navamsa sign") from exc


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
    purna_ayu_years: int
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
    purna_ayu_years = purna_ayu_from_navamsa_sign(navamsa_sign)
    return BirthBalance(
        nakshatra, pada, navamsa_sign, purna_ayu_years, group, row_id, located["row_signs"], fraction,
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
    if set(CH64_AMSA_TABLE_ROWS) != set(SIGNS):
        raise AssertionError("Chapter 64 must contain all twelve Amsa tables")
    if set(CH64_AMSA_TABLE_PRINTED_PAGE) != set(SIGNS):
        raise AssertionError("every Amsa table needs a source page locator")
    if any(row_id not in ROWS or not row_id.startswith("S")
           for row_id in CH64_AMSA_TABLE_ROWS.values()):
        raise AssertionError("Chapter 64's printed tables must map to Savya rows")
    if any(row_total(row_id) != PURNA_AYU_BY_NAVAMSA[sign]
           for sign, row_id in CH64_AMSA_TABLE_ROWS.items()):
        raise AssertionError("Amsa table row totals disagree with 46.89's scale")
    expected_templates = {"S1/1": 2, "S1/2": 2, "S1/3": 2, "S1/4": 2,
                          "S2/1": 1, "S2/2": 1, "S2/3": 1, "S2/4": 1}
    from collections import Counter
    if Counter(CH64_AMSA_TABLE_ROWS.values()) != Counter(expected_templates):
        raise AssertionError("the 12 tables must preserve the eight observed templates")
    if APASAVYA_BASE_SAVYA_ROW != {apsavya: savya for savya, apsavya in ROW_REVERSAL_PAIRS.items()}:
        raise AssertionError("Apsavya base-template map disagrees with the source rows")


# Chapter 46 defines the Savya/Apsavya row orientations. The Apsavya
# outcome instructions are Chapter 64 vv.56–58 (Pramana numbers the same
# 58-verse Antardasha family as Chapter 65 vv.56–58). Do not conflate these
# with Chapter 46 vv.56–58, which are part of the Nakshatra placement rules.
APSAVYA_TRANSLATION_NOTES = (
    {
        "witness": "Goud Subhakrishna, Volume II",
        "locator": "printed p.834 prose note following the Chapter 64 outcome verses",
        "note_type": "TRANSLATOR_EXPLANATORY_PROSE_NOT_A_SANSKRIT_VERSE",
        "source_rule": "For Apsavya Antardasha results, consider the benefic or malefic nature of the relevant Rasi lords.",
        "implementation_status": "NOT_COMPUTED",
        "unresolved_inputs": (
            "The prose note does not define the natural benefic/malefic classification procedure.",
            "The prose note does not specify how the broad sign-lord nature instruction combines with the two Sanskrit v.64.58 friendship exceptions.",
        ),
    },
)

APSAVYA_INTERPRETATION_RULES = (
    {
        "verse": "64.56",
        "pramana_verse": "65.56",
        "rule_id": "apsavya_same_result_framework",
        "source_rule": "The Kalachakra Dasha and Antardasha result framework applies likewise to reverse-sign (Apsavya) cases.",
        "implementation_note": "Use the Apsavya row orientation already defined by Chapter 46. Do not reverse an already-Apsavya row or its Antardasha order a second time.",
    },
    {
        "verse": "64.57",
        "pramana_verse": "65.57",
        "rule_id": "prior_dharma_adharma_explanatory_statement",
        "source_rule": "The text attributes the stated results to prior dharma/adharma and says living beings attain them through their own actions.",
        "operational_status": "EXPLANATORY_NOT_COMPUTABLE",
        "implementation_note": "Do not add this statement as a chart variable, timing trigger, or score modifier.",
    },
    {
        "verse": "64.58",
        "pramana_verse": "65.58",
        "rule_id": "apsavya_friendship_override",
        "source_rule": "An Antardasha of a friend is auspicious even if naturally malefic; an Antardasha of an enemy is inauspicious even if naturally benefic.",
        "translation_interpretation": "Goud's Volume II note explains friend/enemy relation as relative to the lord of the parent Dasha.",
        "unresolved_inputs": (
            "The source passage does not define the friendship taxonomy or its calculation.",
            "The natural benefic/malefic classification is not defined in these verses.",
        ),
    },
)


def apsavya_friendship_override(
    antardasha_lord_nature: str,
    relationship_to_parent_dasha_lord: str,
) -> str:
    """Return only the two direction overrides explicitly stated in BPHS 64.58 (Pramana 65.58).

    This helper does not calculate planetary nature or friendship. Those are
    separate source/parameter inputs. All other combinations remain
    not_specified rather than being silently treated as neutral.
    """
    if antardasha_lord_nature not in {"benefic", "malefic", "unknown"}:
        raise ValueError("antardasha_lord_nature must be benefic, malefic, or unknown")
    if relationship_to_parent_dasha_lord not in {"friend", "enemy", "other", "unknown"}:
        raise ValueError("relationship must be friend, enemy, other, or unknown")
    if antardasha_lord_nature == "malefic" and relationship_to_parent_dasha_lord == "friend":
        return "favourable"
    if antardasha_lord_nature == "benefic" and relationship_to_parent_dasha_lord == "enemy":
        return "unfavourable"
    return "not_specified"
