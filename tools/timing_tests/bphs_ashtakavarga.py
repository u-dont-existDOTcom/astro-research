"""BPHS Ashtakavarga calculation primitives, with source variants explicit.

This is a generic, invented-input implementation of the natal calculation
layers. It does not calculate ephemerides, transit dates, event predictions,
or personal scores.

Source basis:
- BPHS Ch.66 vv.16-64: Rekha contributor positions for seven planetary BAVs
  and the separate Lagna BAV.
- BPHS Ch.67 vv.1-5: Trikona Shodhana.
- BPHS Ch.68 vv.1-6: Ekadhipatya Shodhana.
- BPHS Ch.69 vv.1-4: Rashi Pinda, Graha Pinda and Yoga Pinda.
- BPHS Ch.70 vv.7-44: domain-specific derived transit indicators.
- BPHS Ch.71 vv.1-4: Ashtakavarga longevity conversion.

House numbers in REKHA_HOUSES are one-based from each contributor's sign.
Sign indexes are zero-based: Aries=0 through Pisces=11.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Literal, Mapping, Sequence

PLANETS = ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn")
SOURCES = PLANETS + ("Ascendant",)

# BPHS Ch.66 Sanskrit-source Parashara Rekha (line) houses, transcribed into
# one-based house numbers. The BAV target rows are seven planets plus the
# separate Lagna Ashtakavarga. The Varahamihira differences are kept below
# as a distinct, same-total source variant.
REKHA_HOUSES: dict[str, dict[str, tuple[int, ...]]] = {
    "Sun": {
        "Sun": (1, 2, 4, 7, 8, 9, 10, 11),
        "Moon": (3, 6, 10, 11),
        "Mars": (1, 2, 4, 7, 8, 9, 10, 11),
        "Mercury": (3, 5, 6, 9, 10, 11, 12),
        "Jupiter": (5, 6, 9, 11),
        "Venus": (6, 7, 12),
        "Saturn": (1, 2, 4, 7, 8, 9, 10, 11),
        "Ascendant": (3, 4, 6, 10, 11, 12),
    },
    "Moon": {
        "Sun": (3, 6, 7, 8, 10, 11),
        "Moon": (1, 3, 6, 7, 9, 10, 11),
        "Mars": (2, 3, 5, 6, 10, 11),
        "Mercury": (1, 3, 4, 5, 7, 8, 10, 11),
        "Jupiter": (1, 2, 4, 7, 8, 10, 11),
        "Venus": (3, 4, 5, 7, 9, 10, 11),
        "Saturn": (3, 5, 6, 11),
        "Ascendant": (3, 6, 10, 11),
    },
    "Mars": {
        "Sun": (3, 5, 6, 10, 11),
        "Moon": (3, 6, 11),
        "Mars": (1, 2, 4, 7, 8, 10, 11),
        "Mercury": (3, 5, 6, 11),
        "Jupiter": (6, 10, 11, 12),
        "Venus": (6, 8, 11, 12),
        "Saturn": (1, 4, 7, 8, 9, 10, 11),
        "Ascendant": (1, 3, 6, 10, 11),
    },
    "Mercury": {
        "Sun": (5, 6, 9, 11, 12),
        "Moon": (2, 4, 6, 8, 10, 11),
        "Mars": (1, 2, 4, 7, 8, 9, 10, 11),
        "Mercury": (1, 3, 5, 6, 9, 10, 11, 12),
        "Jupiter": (6, 8, 11, 12),
        "Venus": (1, 2, 3, 4, 5, 8, 9, 11),
        "Saturn": (1, 2, 4, 7, 8, 9, 10, 11),
        "Ascendant": (1, 2, 4, 6, 8, 10, 11),
    },
    "Jupiter": {
        "Sun": (1, 2, 3, 4, 7, 8, 9, 10, 11),
        "Moon": (2, 5, 7, 9, 11),
        "Mars": (1, 2, 4, 7, 8, 10, 11),
        "Mercury": (1, 2, 4, 5, 6, 9, 10, 11),
        "Jupiter": (1, 2, 3, 4, 7, 8, 10, 11),
        "Venus": (2, 5, 6, 9, 10, 11),
        "Saturn": (3, 5, 6, 12),
        "Ascendant": (1, 2, 4, 5, 6, 7, 9, 10, 11),
    },
    "Venus": {
        "Sun": (8, 11, 12),
        "Moon": (1, 2, 3, 4, 5, 8, 9, 11, 12),
        "Mars": (3, 4, 6, 9, 11, 12),
        "Mercury": (3, 5, 6, 9, 11),
        "Jupiter": (5, 8, 9, 10, 11),
        "Venus": (1, 2, 3, 4, 5, 8, 9, 10, 11),
        "Saturn": (3, 4, 5, 8, 9, 10, 11),
        "Ascendant": (1, 2, 3, 4, 5, 8, 9, 11),
    },
    "Saturn": {
        "Sun": (1, 2, 4, 7, 8, 10, 11),
        "Moon": (3, 6, 11),
        "Mars": (3, 5, 6, 10, 11, 12),
        "Mercury": (6, 8, 9, 10, 11, 12),
        "Jupiter": (5, 6, 11, 12),
        "Venus": (6, 11, 12),
        "Saturn": (3, 5, 6, 11),
        "Ascendant": (1, 3, 4, 6, 10, 11),
    },
    "Ascendant": {
        "Sun": (3, 4, 6, 10, 11, 12),
        "Moon": (3, 6, 10, 11, 12),
        "Mars": (1, 3, 6, 10, 11),
        "Mercury": (1, 2, 4, 6, 8, 10, 11),
        "Jupiter": (1, 2, 4, 5, 6, 7, 9, 10, 11),
        "Venus": (1, 2, 3, 4, 5, 8, 9),
        "Saturn": (1, 3, 4, 6, 10, 11),
        "Ascendant": (3, 6, 10, 11),
    },
}

# The common 337-point seven-planet table includes Jupiter as a Rekha
# contributor in the 1st and 4th of its own BAV. The Santhanam PDF's detailed
# Ch.66 Rekhaprada list omits Jupiter in those two houses, yielding 54 instead
# of 56 Jupiter bindus. Keep both tables as explicit source/implementation arms.
VARAHAMIHIRA_REKHAPRAD_HOUSES = {
    target: dict(contributors) for target, contributors in REKHA_HOUSES.items()
}
VARAHAMIHIRA_REKHAPRAD_HOUSES["Moon"]["Moon"] = (1, 3, 6, 7, 10, 11)
VARAHAMIHIRA_REKHAPRAD_HOUSES["Moon"]["Mars"] = (2, 3, 5, 6, 9, 10, 11)
VARAHAMIHIRA_REKHAPRAD_HOUSES["Moon"]["Jupiter"] = (1, 4, 7, 8, 10, 11, 12)
VARAHAMIHIRA_REKHAPRAD_HOUSES["Venus"]["Mars"] = (3, 5, 6, 9, 11, 12)

# Diagnostic only: reproduces the omission of Jupiter in the 1st and 4th
# houses in the Santhanam English rendering of BPHS 66.53. The Sanskrit
# witness includes Jiva (Jupiter) in both houses, so this is not admitted as
# a separate source-defined method.
SAN_THANAM_ENGLISH_OMISSION_DIAGNOSTIC_HOUSES = {
    target: dict(contributors) for target, contributors in REKHA_HOUSES.items()
}
SAN_THANAM_ENGLISH_OMISSION_DIAGNOSTIC_HOUSES["Jupiter"]["Jupiter"] = (
    2, 3, 7, 8, 10, 11
)
BAV_TABLE_VARIANTS = {
    "parashara_337": REKHA_HOUSES,
    "varahamihira_337": VARAHAMIHIRA_REKHAPRAD_HOUSES,
    "santhanam_english_omission_54_diagnostic":
        SAN_THANAM_ENGLISH_OMISSION_DIAGNOSTIC_HOUSES,
}
EXPECTED_BAV_TOTALS = {
    "Sun": 48, "Moon": 49, "Mars": 39, "Mercury": 54,
    "Jupiter": 56, "Venus": 52, "Saturn": 39, "Ascendant": 49,
}
EXPECTED_BAV_TOTALS_VARAHAMIHIRA = dict(EXPECTED_BAV_TOTALS)
EXPECTED_BAV_TOTALS_SAN_THANAM_ENGLISH_OMISSION = {
    **EXPECTED_BAV_TOTALS,
    "Jupiter": 54,
}
EXPECTED_REKHA_COUNTS_BY_HOUSE = {
    "Sun": (3, 3, 3, 4, 2, 5, 4, 3, 5, 6, 7, 3),
    "Moon": (3, 2, 7, 3, 4, 5, 5, 3, 2, 7, 8, 0),
    "Mars": (3, 1, 4, 2, 2, 6, 2, 3, 1, 5, 8, 2),
    "Mercury": (5, 5, 2, 5, 3, 5, 2, 6, 5, 5, 8, 3),
    "Jupiter": (5, 7, 3, 5, 5, 4, 5, 3, 5, 6, 7, 1),
    "Venus": (3, 3, 6, 5, 6, 2, 0, 6, 7, 3, 8, 3),
    "Saturn": (2, 1, 4, 2, 3, 7, 1, 2, 1, 4, 8, 4),
    "Ascendant": (5, 3, 6, 5, 2, 7, 1, 2, 2, 7, 7, 2),
}
EXPECTED_REKHA_COUNTS_VARAHAMIHIRA = {
    **EXPECTED_REKHA_COUNTS_BY_HOUSE,
    "Moon": (3, 1, 7, 3, 4, 5, 5, 3, 2, 7, 8, 1),
    "Venus": (3, 3, 6, 4, 7, 2, 0, 6, 7, 3, 8, 3),
}
EXPECTED_REKHA_COUNTS_SAN_THANAM_ENGLISH_OMISSION = {
    **EXPECTED_REKHA_COUNTS_BY_HOUSE,
    "Jupiter": (4, 7, 3, 4, 5, 4, 5, 3, 5, 6, 7, 1),
}
TRIKONA_GROUPS = ((0, 4, 8), (1, 5, 9), (2, 6, 10), (3, 7, 11))
EKADHIPATYA_PAIRS = ((0, 7), (1, 6), (2, 5), (8, 11), (9, 10))

RASHI_MULTIPLIERS = {
    "sanskrit_verse": (7, 10, 8, 4, 10, 5, 7, 8, 9, 5, 11, 12),
    "varahamihira_ch9": (7, 10, 8, 4, 10, 5, 7, 8, 9, 5, 11, 12),
    "santhanam_prose": (7, 10, 8, 4, 10, 6, 7, 8, 9, 6, 11, 12),
    "santhanam_table": (7, 10, 8, 4, 10, 6, 7, 8, 9, 5, 11, 12),
}
GRAHA_MULTIPLIERS = {
    "sanskrit_verse": {
        "Sun": 5, "Moon": 5, "Mars": 8, "Mercury": 5,
        "Jupiter": 10, "Venus": 7, "Saturn": 5,
    },
    "varahamihira_ch9": {
        "Sun": 5, "Moon": 5, "Mars": 8, "Mercury": 5,
        "Jupiter": 10, "Venus": 7, "Saturn": 5,
    },
    "santhanam_prose": {
        "Sun": 6, "Moon": 6, "Mars": 3, "Mercury": 6,
        "Jupiter": 10, "Venus": 7, "Saturn": 6,
    },
    "santhanam_table": {
        "Sun": 5, "Moon": 5, "Mars": 8, "Mercury": 5,
        "Jupiter": 10, "Venus": 7, "Saturn": 5,
    },
}

BAVTableVariant = Literal[
    "parashara_337",
    "varahamihira_337",
    "santhanam_english_omission_54_diagnostic",
]
TrikonaVariant = Literal["parashara_ch67", "varahamihira_ch9"]
ShodhanaVariant = Literal[
    "source_verse_68_3_5",
    "common_software",
    "varahamihira_ch9",
]
LongevityTableVariant = Literal["sanskrit_vedicpupil", "santhanam_translation"]
LongevityInputLayer = Literal["raw_bav", "shodhita_bav"]
BAVInputLayer = Literal[
    "raw_bav",
    "trikona_shodhita_bav",
    "fully_shodhita_bav",
    "ashtakavarga_shodhita_unspecified_method",
    "source_unspecified",
]
EVENT_HOUSE_FROM_PLANET = {
    "Sun": 9, "Moon": 4, "Mars": 3, "Mercury": 4,
    "Jupiter": 5, "Venus": 7, "Saturn": 8,
}


@dataclass(frozen=True)
class PindaResult:
    planet: str
    rashi_pinda: int
    graha_pinda: int
    yoga_pinda: int
    multiplier_variant: str


@dataclass(frozen=True)
class TransitTarget:
    # The planet is the BAV source planet, not necessarily the body that transits.
    planet: str
    input_layer: BAVInputLayer
    source_house: int
    target_sign_index: int
    rekha_count: int
    product: int
    nakshatra_remainder: int
    nakshatra_index: int
    rashi_remainder: int
    rashi_index: int
    nakshatra_trine: tuple[int, int, int]
    rashi_trine: tuple[int, int, int]


@dataclass(frozen=True)
class LongevityResult:
    included_targets: tuple[str, ...]
    table_variant: LongevityTableVariant
    input_layer: LongevityInputLayer
    year_days: Decimal
    total_years: Decimal
    half_total_years: Decimal


def _validate_sign(sign: int, label: str) -> None:
    if not isinstance(sign, int) or isinstance(sign, bool) or not 0 <= sign < 12:
        raise ValueError(f"{label} must be an integer sign index in 0..11")


def _validate_row(values: Sequence[int]) -> tuple[int, ...]:
    if len(values) != 12:
        raise ValueError("Ashtakavarga rows must contain exactly 12 sign values")
    row = tuple(values)
    if any(not isinstance(v, int) or isinstance(v, bool) or not 0 <= v <= 8 for v in row):
        raise ValueError("Rekha counts must be integers in 0..8")
    return row


def compute_bav(
    planet_signs: Mapping[str, int],
    ascendant_sign: int,
    table_variant: BAVTableVariant = "parashara_337",
) -> dict[str, tuple[int, ...]]:
    """Compute seven planetary BAVs plus the separate Lagna BAV.

    The default is the BPHS Sanskrit-source Parashara table. The
    Varahamihira contributor variants are a separate 337-point table.
    santhanam_english_omission_54_diagnostic reproduces the missing-Jupiter
    wording in one English rendering only; it is not an admitted source method.
    """
    if table_variant not in BAV_TABLE_VARIANTS:
        raise ValueError(f"unknown BAV table variant: {table_variant}")
    if set(planet_signs) != set(PLANETS):
        missing = sorted(set(PLANETS) - set(planet_signs))
        extra = sorted(set(planet_signs) - set(PLANETS))
        raise ValueError(
            "planet_signs must contain exactly the seven classical planets; "
            f"missing={missing}, extra={extra}"
        )
    for planet in PLANETS:
        _validate_sign(planet_signs[planet], planet)
    _validate_sign(ascendant_sign, "ascendant_sign")

    positions = dict(planet_signs)
    positions["Ascendant"] = ascendant_sign
    result: dict[str, tuple[int, ...]] = {}
    table = BAV_TABLE_VARIANTS[table_variant]
    for target, contributors in table.items():
        row = [0] * 12
        for source, houses in contributors.items():
            source_sign = positions[source]
            for house in houses:
                target_sign = (source_sign + house - 1) % 12
                row[target_sign] += 1
        result[target] = _validate_row(row)
    return result


def compute_sav(bav: Mapping[str, Sequence[int]]) -> tuple[int, ...]:
    """Sum the seven planetary BAVs; Lagna BAV is not part of standard SAV."""
    if any(planet not in bav for planet in PLANETS):
        raise ValueError("bav must contain all seven planetary BAVs")
    rows = [_validate_row(bav[planet]) for planet in PLANETS]
    return tuple(sum(row[i] for row in rows) for i in range(12))


def trikona_shodhana(
    row: Sequence[int],
    variant: TrikonaVariant = "parashara_ch67",
) -> tuple[int, ...]:
    """Apply the explicitly selected Parashara or Varahamihira trine rule.

    BPHS Ch.67 leaves a trine unchanged if any sign has no Rekha.
    Bṛhat Jātaka Ch.9 instead removes the remaining value if two signs
    have no Rekha; a single empty sign still blocks reduction. Both sources
    remove equal triples and otherwise subtract the minimum from each.
    """
    if variant not in {"parashara_ch67", "varahamihira_ch9"}:
        raise ValueError(f"unknown Trikona variant: {variant}")
    out = list(_validate_row(row))
    for a, b, c in TRIKONA_GROUPS:
        values = (out[a], out[b], out[c])
        zero_count = values.count(0)
        if zero_count == 3:
            continue
        if zero_count == 2:
            if variant == "varahamihira_ch9":
                out[a] = out[b] = out[c] = 0
            continue
        if zero_count == 1:
            continue
        if values[0] == values[1] == values[2]:
            out[a] = out[b] = out[c] = 0
        else:
            minimum = min(values)
            out[a] -= minimum
            out[b] -= minimum
            out[c] -= minimum
    return tuple(out)


def ekadhipatya_shodhana(
    row: Sequence[int],
    occupied_signs: set[int],
    variant: ShodhanaVariant = "source_verse_68_3_5",
) -> tuple[int, ...]:
    """BPHS Ch.68 dual-lordship reduction, with common software separate.

    occupied_signs is explicit because lineages differ on which bodies count
    as sign occupants. The source-verse arm subtracts the smaller occupied
    sign count from a larger empty sign. The common software arm sets that
    empty sign equal to the occupied sign instead. For two empty unequal
    signs, the source text gives no reduction: the source-verse arm preserves
    both values, while the common-software arm applies its separate
    both-to-minimum convention.
    """
    out = list(_validate_row(row))
    if variant not in {
        "source_verse_68_3_5", "common_software", "varahamihira_ch9"
    }:
        raise ValueError(f"unknown Ekadhipatya variant: {variant}")
    if any(not isinstance(sign, int) or isinstance(sign, bool) or not 0 <= sign < 12
           for sign in occupied_signs):
        raise ValueError("occupied_signs must contain sign indexes in 0..11")

    for first, second in EKADHIPATYA_PAIRS:
        v1, v2 = out[first], out[second]
        if v1 == 0 or v2 == 0:
            continue
        first_occupied = first in occupied_signs
        second_occupied = second in occupied_signs
        if first_occupied and second_occupied:
            continue
        if not first_occupied and not second_occupied:
            if v1 == v2:
                out[first] = out[second] = 0
            elif variant in {"common_software", "varahamihira_ch9"}:
                minimum = min(v1, v2)
                out[first] = out[second] = minimum
            # The BPHS source-verse arm preserves unequal empty/empty values;
            # Varahamihira Ch.9.3 explicitly sets both to the smaller value.
            continue

        occupied = first if first_occupied else second
        unoccupied = second if first_occupied else first
        occupied_value = out[occupied]
        unoccupied_value = out[unoccupied]
        if occupied_value >= unoccupied_value:
            out[unoccupied] = 0
        elif variant == "source_verse_68_3_5":
            out[unoccupied] = unoccupied_value - occupied_value
        else:
            out[unoccupied] = occupied_value
    return tuple(out)


def compute_sodhita_bav(
    bav: Mapping[str, Sequence[int]],
    occupied_signs: set[int],
    variant: ShodhanaVariant = "source_verse_68_3_5",
    trikona_variant: TrikonaVariant = "parashara_ch67",
) -> dict[str, tuple[int, ...]]:
    """Apply selected Trikona then Ekadhipatya variants to all eight BAVs."""
    if set(bav) != set(REKHA_HOUSES):
        raise ValueError("bav must contain seven planetary BAVs and the separate Ascendant BAV")
    return {
        target: ekadhipatya_shodhana(
            trikona_shodhana(_validate_row(bav[target]), trikona_variant),
            occupied_signs,
            variant,
        )
        for target in REKHA_HOUSES
    }


def compute_pinda(
    planet: str,
    reduced_row: Sequence[int],
    planet_signs: Mapping[str, int],
    multiplier_variant: str = "sanskrit_verse",
) -> PindaResult:
    """Calculate Yoga Pinda from one fully Trikona/Ekadhipatya-shodhita BAV.

    Chapter 69 places Pinda after both reductions. The caller must supply the
    fully shodhita row; raw or merely Trikona-reduced rows are not interchangeable.
    """
    if planet not in PLANETS:
        raise ValueError(f"planet must be one of {PLANETS}")
    if multiplier_variant not in RASHI_MULTIPLIERS:
        raise ValueError(f"unknown multiplier variant: {multiplier_variant}")
    if set(planet_signs) != set(PLANETS):
        raise ValueError("planet_signs must contain exactly the seven classical planets")
    for name, sign in planet_signs.items():
        _validate_sign(sign, name)

    row = _validate_row(reduced_row)
    rashi = RASHI_MULTIPLIERS[multiplier_variant]
    graha = GRAHA_MULTIPLIERS[multiplier_variant]
    rashi_pinda = sum(row[i] * rashi[i] for i in range(12))
    graha_pinda = sum(row[planet_signs[name]] * graha[name] for name in PLANETS)
    return PindaResult(
        planet=planet,
        rashi_pinda=rashi_pinda,
        graha_pinda=graha_pinda,
        yoga_pinda=rashi_pinda + graha_pinda,
        multiplier_variant=multiplier_variant,
    )


def _one_based_remainder(product: int, divisor: int) -> tuple[int, int]:
    remainder = product % divisor
    return remainder, remainder if remainder else divisor


def derive_transit_target(
    planet: str,
    planet_signs: Mapping[str, int],
    house_phala_row: Sequence[int],
    yoga_pinda: int,
    input_layer: BAVInputLayer,
) -> TransitTarget:
    """Calculate a Chapter 70 remainder target from explicit inputs.

    planet identifies the natal BAV source planet. It does not identify the
    body whose transit triggers the event rule; see bphs_ch70_rules.py.
    The source does not state the house-phala input layer consistently, so
    callers must label raw, Trikona-reduced, fully reduced, reduced with
    method unspecified, or unresolved source input rather than silently
    treating every row as fully reduced.
    """
    if planet not in EVENT_HOUSE_FROM_PLANET:
        raise ValueError(f"planet must be one of {PLANETS}")
    if planet not in planet_signs:
        raise ValueError(f"missing natal sign for {planet}")
    _validate_sign(planet_signs[planet], planet)
    if input_layer not in {
        "raw_bav", "trikona_shodhita_bav", "fully_shodhita_bav",
        "ashtakavarga_shodhita_unspecified_method", "source_unspecified",
    }:
        raise ValueError("unknown house-phala input layer")
    if not isinstance(yoga_pinda, int) or isinstance(yoga_pinda, bool) or yoga_pinda < 0:
        raise ValueError("yoga_pinda must be a non-negative integer")

    row = _validate_row(house_phala_row)
    house = EVENT_HOUSE_FROM_PLANET[planet]
    target_sign = (planet_signs[planet] + house - 1) % 12
    rekhas = row[target_sign]
    product = rekhas * yoga_pinda
    nak_remainder, nak_index = _one_based_remainder(product, 27)
    rashi_remainder, rashi_index = _one_based_remainder(product, 12)
    nak_trine = tuple(((nak_index - 1 + offset) % 27) + 1 for offset in (0, 9, 18))
    rashi_trine = tuple(((rashi_index - 1 + offset) % 12) + 1 for offset in (0, 4, 8))
    return TransitTarget(
        planet=planet,
        input_layer=input_layer,
        source_house=house,
        target_sign_index=target_sign,
        rekha_count=rekhas,
        product=product,
        nakshatra_remainder=nak_remainder,
        nakshatra_index=nak_index,
        rashi_remainder=rashi_remainder,
        rashi_index=rashi_index,
        nakshatra_trine=nak_trine,
        rashi_trine=rashi_trine,
    )


def ashtakavarga_lifespan(
    bav: Mapping[str, Sequence[int]],
    table_variant: LongevityTableVariant = "sanskrit_vedicpupil",
    year_days: Decimal | str | int = Decimal("365.2425"),
    include_lagna: bool = False,
    input_layer: LongevityInputLayer = "raw_bav",
) -> LongevityResult:
    """Implement BPHS Ch.71 v.1-4 as an age-level lifespan estimate.

    The Sanskrit wording in v.4 refers to all grahas; Lagna is not named.
    The default therefore sums seven planetary BAVs. include_lagna=True is
    retained only as an explicit sensitivity arm. English witnesses disagree
    on the 1-Rekha and 4-Rekha day values, so their tables remain separate.
    input_layer labels caller-supplied raw or reduced rows; this function does
    not perform Shodhana. This is not an exact death-date predictor.
    """
    required = set(PLANETS) | ({"Ascendant"} if include_lagna else set())
    if not required.issubset(bav):
        raise ValueError(f"bav is missing required targets: {sorted(required - set(bav))}")
    if table_variant not in {"sanskrit_vedicpupil", "santhanam_translation"}:
        raise ValueError(f"unknown longevity table variant: {table_variant}")
    if input_layer not in {"raw_bav", "shodhita_bav"}:
        raise ValueError(f"unknown longevity input layer: {input_layer}")
    year_days_decimal = Decimal(str(year_days))
    if year_days_decimal <= 0:
        raise ValueError("year_days must be positive")

    targets = tuple(PLANETS) + (("Ascendant",) if include_lagna else ())
    day_values = (
        {
            0: Decimal("2"), 1: Decimal("1.5"), 2: Decimal("1"),
            3: Decimal("0.5"), 4: Decimal("7.5"),
        }
        if table_variant == "sanskrit_vedicpupil"
        else {
            0: Decimal("2"), 1: Decimal("1"), 2: Decimal("1"),
            3: Decimal("0.5"), 4: Decimal("7"),
        }
    )
    total_days = Decimal("0")
    total_whole_years = Decimal("0")
    for target in targets:
        row = _validate_row(bav[target])
        for value in row:
            if value <= 4:
                total_days += day_values[value]
            else:
                total_whole_years += Decimal(2 * (value - 4))
    total = total_whole_years + total_days / year_days_decimal
    return LongevityResult(
        included_targets=targets,
        table_variant=table_variant,
        input_layer=input_layer,
        year_days=year_days_decimal,
        total_years=total,
        half_total_years=total / Decimal("2"),
    )
